"""Confere o PDF depois de cada build. Roda sozinho no fim do build_pdf.py
ou à mão:  python build/checar_pdf.py

1. Cada link do sumário cai na página do título e perto dele.
2. Cada sigla do dicionário aparece nos capítulos para onde aponta.
3. Sobrou caixa "Ver também"?
4. Tamanho, número de desenhos e fontes inteiras (sinal de PDF pesado).
5. O texto com acento continua copiável.
"""
import re
import sys
from pathlib import Path

import pymupdf
import yaml

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "Guia_de_Estudos_DA.pdf"


def capitulos():
    caps = {}
    for f in (ROOT / "content").glob("s*/*.md"):
        m = re.search(r'^cap:\s*"?([\d.]+)"?', f.read_text(encoding="utf-8"), re.M)
        if m:
            caps[m.group(1)] = f.read_text(encoding="utf-8")
    return caps


def main(toc=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    doc = pymupdf.open(PDF)
    problemas = []

    # 1. links do sumário (páginas antes do primeiro capítulo)
    sys.path.insert(0, str(Path(__file__).parent))
    if toc is None:
        import build_pdf
        _, toc = build_pdf.build_html()
    titulos = [(t.split("  ", 1)[1] if re.match(r"^\d+\.\d+  ", t) else t) for _, t, a in toc
               if not re.match(r"^[fsm]-", a)]
    # índice de tarefas: cada link cai no título certo? (lê a coluna da esquerda, depois a da direita)
    import build_pdf
    alvos, tar, ini = build_pdf.alvos_tarefas(toc), [], 1
    while len(tar) < len(alvos):
        ls = [l for l in doc[ini].get_links() if l.get("kind") == pymupdf.LINK_GOTO]
        tar += sorted(ls, key=lambda l: (l["from"].x0 > doc[ini].rect.width / 2, round(l["from"].y0)))
        ini += 1
    errados = 0
    for l, (titulo, _) in zip(tar, alvos):
        hits = doc[l["page"]].search_for(titulo[:40])
        if not hits or min(abs(h.y0 - l["to"].y) for h in hits) > 90:
            errados += 1
            problemas.append(f"tarefas: '{titulo[:40]}' não está onde o link leva (pág {l['page'] + 1})")
    print(f"tarefas: {len(tar)} links, {errados} fora do lugar")

    links = []
    for pno in range(ini, ini + 10):
        ls = [l for l in doc[pno].get_links() if l.get("kind") == pymupdf.LINK_GOTO]
        links += sorted(ls, key=lambda l: (round(l["from"].y0), l["from"].x0))
        if len(links) >= len(titulos):
            break
    ruins = 0
    pares = list(zip(links, titulos))
    for i, (link, titulo) in enumerate(pares):
        alvo = doc[link["page"]]
        if titulo.startswith("Sprint ") and i + 1 < len(pares):
            # o selo do sprint sai em maiúsculas espaçadas; confere pelo 1º capítulo dele
            if pares[i + 1][0]["page"] != link["page"]:
                ruins += 1
                problemas.append(f"sumário: '{titulo}' não cai na página do 1º capítulo")
            continue
        hits = alvo.search_for(titulo[:40])
        if not hits:
            ruins += 1
            problemas.append(f"sumário: '{titulo[:40]}' não está na pág {link['page'] + 1}")
            continue
        y = link["to"].y if link.get("to") else 0
        if min(abs(h.y0 - y) for h in hits) > 90:
            ruins += 1
            problemas.append(f"sumário: '{titulo[:40]}' na pág {link['page'] + 1}, mas o link para {round(y)} pt e o título está em {[round(h.y0) for h in hits][:3]}")
    print(f"sumário: {len(links)} links, {ruins} fora do lugar")

    # o Chrome encolhe o guia INTEIRO se alguma coisa passar da largura da página
    tam = {}
    for pno in range(10, min(40, len(doc))):
        for b in doc[pno].get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                for sp in ln["spans"]:
                    k = round(sp["size"], 1)
                    tam[k] = tam.get(k, 0) + len(sp["text"])
    if sum(v for k, v in tam.items() if 10.3 <= k <= 10.7) < 3000:
        problemas.append("a letra do texto não está em 10,5 pt: algo passou da largura da página e encolheu tudo")

    # 2. siglas que não aparecem no capítulo citado
    caps = capitulos()
    siglas = yaml.safe_load((ROOT / "data" / "siglas.yaml").read_text(encoding="utf-8"))
    for s in siglas:
        partes = [x.strip() for x in s["sigla"].split(" (")[0].split("/")]
        for c in s.get("caps", []):
            if c in caps and not any(x.lower() in caps[c].lower() for x in partes):
                problemas.append(f"sigla {s['sigla']}: não aparece no {c}")

    # 3. Ver também
    for c, txt in caps.items():
        if "[!ver] Ver também" in txt:
            problemas.append(f"{c}: ainda tem caixa 'Ver também'")

    # 4. peso
    desenhos = sum(len(p.get_drawings()) for p in doc)
    inteiras = sorted({f[3] for p in doc for f in p.get_fonts() if f[3] and "+" not in f[3]})
    print(f"PDF: {PDF.stat().st_size / 1e6:.1f} MB · {len(doc)} pág · {desenhos:,} desenhos".replace(",", "."))
    if desenhos > 50_000:
        problemas.append(f"PDF pesado: {desenhos} desenhos")
    if inteiras:
        problemas.append(f"fontes embutidas inteiras: {inteiras}")

    # 5. acentos copiáveis
    texto = "".join(doc[p].get_text() for p in range(8, 12))
    if not all(ch in texto for ch in "áãçéõ"):
        problemas.append("acentos sumiram do texto copiável")

    for p in problemas:
        print("  !", p)
    print("checagem: tudo certo" if not problemas else f"checagem: {len(problemas)} problema(s)")
    return len(problemas)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
