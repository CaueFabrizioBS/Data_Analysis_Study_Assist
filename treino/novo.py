"""Sorteia um exercício e abre no VS Code.

    python treino/novo.py           sorteia um exercício
    python treino/novo.py 3.3       sorteia um do capítulo 3.3 (ou 3 para o sprint inteiro)
    python treino/novo.py --lista   mostra todos e quais você já acertou
"""
import subprocess
import sys

import motor


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = motor.carregar()
    args = sys.argv[1:]

    if args and args[0] == "--lista":
        for e in motor.EXERCICIOS:
            f = p["feitos"].get(e["id"], {})
            marca = "✔" if f.get("ok") else ("✘" if f else " ")
            print(f" {marca} {e['id']:6} {e['cap']:5} {e['titulo']}")
        acertos = sum(1 for f in p["feitos"].values() if f.get("ok"))
        print(f"\n{acertos} de {len(motor.EXERCICIOS)} acertados · sequência: {motor.sequencia(p['dias'])} dia(s)")
        return

    atual = p.get("atual")
    if atual and atual in motor.POR_ID and not p["feitos"].get(atual, {}).get("ok") and not args:
        ex = motor.POR_ID[atual]
        print(f"Você ainda está no {ex['id']} ({ex['titulo']}). Abrindo de novo.")
        print("Para pular: python treino/novo.py pular")
    else:
        ex = motor.sortear(p, None if not args or args[0] == "pular" else args[0])
        p["atual"] = ex["id"]
        p["feitos"].setdefault(ex["id"], {"tentativas": 0})
        motor.salvar(p)
        print(f"Exercício {ex['id']} · cap {ex['cap']} · {ex['titulo']}")

    arq = motor.montar(ex)
    print(f"Arquivo: {arq}")
    try:
        subprocess.run(["code", str(arq)], shell=(sys.platform == "win32"), check=False)
    except OSError:
        print("Não consegui abrir o VS Code; abra o arquivo acima na mão.")


if __name__ == "__main__":
    main()
