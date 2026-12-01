"""Confere o exercício atual.

    python treino/checar.py             confere
    python treino/checar.py --dica      mostra a dica
    python treino/checar.py --solucao   mostra uma solução (conta como não acertado)
"""
import sys
import textwrap
import traceback
from datetime import date

import motor


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = motor.carregar()
    ex = motor.POR_ID.get(p.get("atual") or "")
    if not ex:
        sys.exit("Nenhum exercício aberto. Comece com: python treino/novo.py")
    reg = p["feitos"].setdefault(ex["id"], {"tentativas": 0})

    if "--dica" in sys.argv:
        print(f"Dica ({ex['id']}): {ex['dica']}\nNo guia: capítulo {ex['cap']}.")
        return
    if "--solucao" in sys.argv:
        print(f"Uma solução para o {ex['id']} (tem outras certas):\n")
        print(textwrap.dedent(ex["solucao"]).strip())
        reg["viu_solucao"] = True
        motor.salvar(p)
        print("\nTente fazer de novo sem olhar amanhã: ele volta no sorteio.")
        return

    arq = motor.caminho(ex)
    if not arq.exists():
        arq = motor.montar(ex)
    reg["tentativas"] = reg.get("tentativas", 0) + 1
    motor.salvar(p)

    try:
        seu = motor.rodar(arq.read_text(encoding="utf-8"), str(arq))
    except Exception:
        print("O seu código deu erro antes de terminar. Leia de baixo para cima (cap 6.1 do guia):\n")
        linhas = traceback.format_exc().splitlines()
        print("\n".join(linhas[-4:]))
        return

    certo = motor.rodar(textwrap.dedent(ex["dados"]) + "\n" + textwrap.dedent(ex["solucao"]), "solucao")
    problemas = []
    for expr in ex["checa"]:
        try:
            a = eval(expr, seu)
        except Exception as e:
            problemas.append(f"{expr}: não consegui avaliar ({type(e).__name__}: {e})")
            continue
        msg = motor.comparar(a, eval(expr, certo))
        if msg:
            problemas.append(f"{expr}: {msg}")

    if problemas:
        print(f"Ainda não ({reg['tentativas']}ª tentativa):")
        for linha in problemas:
            print(f"  · {linha}")
        print("\nQuer uma ajuda?  python treino/checar.py --dica")
        return

    hoje = date.today().isoformat()
    if not reg.get("viu_solucao"):
        reg["ok"] = hoje
    if hoje not in p["dias"]:
        p["dias"].append(hoje)
    p["atual"] = None
    motor.salvar(p)
    acertos = sum(1 for f in p["feitos"].values() if f.get("ok"))
    if reg.get("viu_solucao"):
        print("Funcionou! Como você viu a solução, ele volta no sorteio outro dia.")
    else:
        print(f"Acertou! {ex['id']} feito em {reg['tentativas']} tentativa(s).")
    print(f"Sequência: {motor.sequencia(p['dias'])} dia(s) · {acertos} de {len(motor.EXERCICIOS)} exercícios acertados.")
    print("Mais um?  python treino/novo.py")


if __name__ == "__main__":
    main()
