"""Gera os desenhos SVG de build/desenhos/. Rode: python build/gerar_desenhos.py"""
import random
from pathlib import Path

OUT = Path(__file__).parent / "desenhos"
OUT.mkdir(exist_ok=True)
H = 'font-family="Letra do Caue, Ink Free, Segoe Print, cursive"'
B, R, G, Y, P, K = "#2b59c3", "#e0453a", "#2f9e44", "#f2b705", "#8e44ad", "#1f2430"


def svg(vb, width, body):
    return f'<svg viewBox="{vb}" width="{width}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def t(x, y, s, c=K, size=16, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" {H} fill="{c}">{s}</text>'


files = {}

# 1. índices de string
w = "PARALELO"
s = t(8, 50, "+", G, 15) + t(8, 128, "−", R, 15)
for i, ch in enumerate(w):
    x = 40 + i * 54
    s += f'<rect x="{x}" y="60" width="46" height="46" rx="8" fill="#fff" stroke="{B}" stroke-width="2.5"/>'
    s += t(x + 23, 92, ch, K, 24, "middle") + t(x + 23, 50, i, G, 17, "middle") + t(x + 23, 128, i - len(w), R, 17, "middle")
s += f'<path d="M148 150 q0 14 14 14 h96 q14 0 14 -14" fill="none" stroke="{P}" stroke-width="2.5" stroke-linecap="round"/>'
s += t(210, 186, "word[2:5] → 'RAL'  (o 5 fica de fora)", P, 17, "middle")
files["indices"] = svg("0 0 480 195", 470, s)

# 2. for como esteira
s = f'<path d="M10 120 H290" stroke="{K}" stroke-width="3" stroke-linecap="round"/>'
for cx in (30, 150, 270):
    s += f'<circle cx="{cx}" cy="130" r="8" fill="none" stroke="{K}" stroke-width="2.5"/>'
for i, item in enumerate(["scifi", "drama", "thriller"]):
    x = 20 + i * 86
    s += f'<rect x="{x}" y="70" width="74" height="40" rx="8" fill="#eef4ff" stroke="{B}" stroke-width="2.5"/>' + t(x + 37, 96, item, K, 16, "middle")
s += f'<path d="M296 90 h40" stroke="{R}" stroke-width="3" stroke-linecap="round"/>'
s += f'<path d="M328 80 l10 10 -10 10" fill="none" stroke="{R}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
s += f'<rect x="350" y="52" width="150" height="76" rx="12" fill="#fffbea" stroke="{Y}" stroke-width="3"/>'
s += t(425, 84, "print(value)", K, 17, "middle") + t(425, 110, "um item por volta", G, 14, "middle")
s += t(150, 40, "for value in film_genres:", B, 17, "middle")
s += f'<path d="M425 138 q0 26 -60 26 h-250 q-40 0 -40 -20" fill="none" stroke="{P}" stroke-width="2" stroke-dasharray="5 6"/>'
s += t(250, 160, "acabou a lista? sai do ciclo", P, 14)
files["for-esteira"] = svg("0 0 520 175", 480, s)

# 3. while elevador
def boneco(cx, c):
    return (f'<circle cx="{cx}" cy="120" r="10" fill="none" stroke="{c}" stroke-width="2.5"/>'
            f'<path d="M{cx} 130 v30 M{cx} 140 l-12 10 M{cx} 140 l12 10 M{cx} 160 l-9 20 M{cx} 160 l9 20" '
            f'stroke="{c}" stroke-width="2.5" stroke-linecap="round"/>')
s = f'<rect x="30" y="20" width="130" height="165" rx="6" fill="#f4f6f9" stroke="{K}" stroke-width="3"/>'
s += f'<path d="M95 20 V185" stroke="{K}" stroke-width="2"/>' + boneco(62, B) + boneco(128, G)
s += f'<rect x="190" y="40" width="200" height="22" rx="11" fill="none" stroke="{K}" stroke-width="2.5"/>'
s += f'<rect x="193" y="43" width="150" height="16" rx="8" fill="{Y}"/>' + t(400, 57, "400 kg")
s += t(190, 95, "while total_weight &lt; capacity:", B, 17) + t(210, 122, "mais uma pessoa entra")
s += t(190, 160, "passou de 400? a condição vira False", R) + t(190, 182, "e o ciclo para", R)
files["while-elevador"] = svg("0 0 520 200", 460, s)

# 4. dicionário como etiquetas
s = ""
for i, (k, v) in enumerate([("Coca-Cola", "45.15"), ("Nike", "97.99"), ("Walmart", "130.68")]):
    y = 30 + i * 52
    s += f'<path d="M30 {y} h110 l18 18 -18 18 h-110 z" fill="#fffbea" stroke="{Y}" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<circle cx="142" cy="{y + 18}" r="4" fill="none" stroke="{Y}" stroke-width="2"/>' + t(86, y + 24, k, K, 17, "middle")
    s += f'<path d="M168 {y + 18} h80" stroke="{K}" stroke-width="2" stroke-dasharray="4 5"/>'
    s += f'<rect x="256" y="{y}" width="90" height="36" rx="8" fill="#eef4ff" stroke="{B}" stroke-width="2.5"/>' + t(301, y + 24, v, K, 17, "middle")
s += t(86, 186, "chave", "#b98900", 16, "middle") + t(301, 186, "valor", B, 16, "middle")
s += t(370, 70, "dic['Nike']", R) + t(370, 94, "→ 97.99", R)
s += t(370, 130, "busca pelo nome,", G, 14) + t(370, 150, "não pela posição", G, 14)
files["dicionario"] = svg("0 0 520 195", 470, s)

# 5. anatomia do DataFrame
s = f'<rect x="150" y="40" width="240" height="30" fill="#eef4ff" stroke="{B}" stroke-width="2"/>'
s += t(210, 61, "genre", B, 16, "middle") + t(330, 61, "total play", B, 16, "middle")
for i, (ix, g, tp) in enumerate([("0", "pop", "92.8"), ("1", "jazz", "3.0"), ("2", "rock", "211.9")]):
    y = 70 + i * 30
    s += f'<rect x="100" y="{y}" width="50" height="30" fill="#f0fdf4" stroke="{G}" stroke-width="2"/>' + t(125, y + 21, ix, G, 16, "middle")
    s += f'<rect x="150" y="{y}" width="120" height="30" fill="#fff" stroke="#c3c9d4" stroke-width="1.5"/>'
    s += f'<rect x="270" y="{y}" width="120" height="30" fill="#fff" stroke="#c3c9d4" stroke-width="1.5"/>'
    s += t(210, y + 21, g, K, 16, "middle") + t(330, y + 21, tp, K, 16, "middle")
s += f'<rect x="270" y="70" width="120" height="90" fill="none" stroke="{R}" stroke-width="3" rx="4"/>'
s += t(400, 110, "uma coluna", R) + t(400, 130, "= Series", R)
s += t(125, 30, "índice", G, 16, "middle") + t(270, 25, "nomes das colunas", B, 16, "middle")
s += f'<rect x="96" y="128" width="298" height="34" fill="none" stroke="{P}" stroke-width="2.5" stroke-dasharray="6 5" rx="4"/>'
s += t(96, 188, "uma linha: df.loc[2]", P) + t(290, 188, "df.shape → (3, 2)")
files["dataframe"] = svg("0 0 520 200", 470, s)

# 6. groupby: dividir, aplicar, combinar
def caixa(x, y, linhas, c):
    h = 24 * len(linhas) + 10
    r = f'<rect x="{x}" y="{y}" width="92" height="{h}" rx="8" fill="#fff" stroke="{c}" stroke-width="2.5"/>'
    for j, l in enumerate(linhas):
        r += t(x + 46, y + 26 + 24 * j, l, K, 16, "middle")
    return r
s = t(56, 28, "tabela", B, 16, "middle") + caixa(10, 40, ["2008 · a", "2010 · b", "2008 · c", "2010 · d"], B)
s += caixa(160, 20, ["2008 · a", "2008 · c"], G) + caixa(160, 110, ["2010 · b", "2010 · d"], "#b98900")
s += f'<path d="M106 80 L156 45 M106 100 L156 135" stroke="{K}" stroke-width="2" stroke-linecap="round"/>'
s += t(300, 60, "count → 2") + t(300, 150, "count → 2")
s += f'<path d="M256 55 h40 M256 145 h40" stroke="{K}" stroke-width="2"/>'
s += caixa(410, 70, ["2008 · 2", "2010 · 2"], P)
s += f'<path d="M380 60 L408 80 M380 140 L408 120" stroke="{K}" stroke-width="2" stroke-linecap="round"/>'
s += t(110, 190, "1. dividir", R, 16, "middle") + t(330, 190, "2. aplicar", R, 16, "middle") + t(456, 190, "3. combinar", R, 16, "middle")
files["groupby"] = svg("0 0 520 200", 490, s)

# 7. média x mediana
s = f'<path d="M30 170 H380" stroke="{K}" stroke-width="2"/>'
for i, v in enumerate([30, 30, 30, 30, 30, 90]):
    x, h = 40 + i * 56, v * 1.4
    c, fill = (R, "#fef2f2") if v == 90 else (B, "#eef4ff")
    s += f'<rect x="{x}" y="{170 - h}" width="38" height="{h}" rx="4" fill="{fill}" stroke="{c}" stroke-width="2.5"/>'
    s += t(x + 19, 165 - h, f"{v}k", c, 15, "middle")
s += f'<path d="M30 114 H380" stroke="{G}" stroke-width="2.5" stroke-dasharray="7 5"/>' + t(386, 118, "média 40k", G)
s += f'<path d="M30 128 H380" stroke="{P}" stroke-width="2.5"/>' + t(386, 140, "mediana 30k", P)
s += t(250, 196, "o diretor puxa a média para cima; a mediana nem liga", R, 15, "middle")
files["media-mediana"] = svg("0 0 520 205", 470, s)

# 8. barras x histograma
s = f'<path d="M20 150 H230 M20 150 V20" stroke="{K}" stroke-width="2"/>'
for i, (lab, h) in enumerate([("SP", 100), ("RJ", 60), ("MG", 80)]):
    x = 40 + i * 65
    s += f'<rect x="{x}" y="{150 - h}" width="40" height="{h}" rx="3" fill="#eef4ff" stroke="{B}" stroke-width="2.5"/>' + t(x + 20, 170, lab, K, 15, "middle")
s += t(125, 195, "barras: categorias, com espaço", B, 16, "middle")
s += f'<path d="M290 150 H500 M290 150 V20" stroke="{K}" stroke-width="2"/>'
for i, h in enumerate([15, 40, 85, 110, 75, 35, 12]):
    s += f'<rect x="{300 + i * 28}" y="{150 - h}" width="28" height="{h}" fill="#f0fdf4" stroke="{G}" stroke-width="2"/>'
s += t(395, 170, "altura (faixas)", K, 14, "middle") + t(395, 195, "histograma: faixas grudadas", G, 16, "middle")
files["barras-vs-hist"] = svg("0 0 520 205", 490, s)

# 9. correlação
random.seed(4)
def nuvem(ox, slope, lab, c, val):
    r = f'<rect x="{ox}" y="20" width="150" height="130" rx="8" fill="#fff" stroke="#c3c9d4" stroke-width="1.5"/>'
    for _ in range(22):
        x = random.uniform(12, 138)
        if slope:
            y = 85 - slope * (x - 75) * 0.75 + random.uniform(-14, 14)
        else:
            y = random.uniform(30, 140)
        r += f'<circle cx="{ox + x:.0f}" cy="{max(28, min(142, y)):.0f}" r="4" fill="{c}" fill-opacity=".7"/>'
    return r + t(ox + 75, 172, lab, c, 16, "middle") + t(ox + 75, 194, val, K, 15, "middle")
files["correlacao"] = svg("0 0 520 205", 490, nuvem(10, 1, "positiva", G, "≈ +0.9") + nuvem(185, -1, "negativa", R, "≈ −0.9") + nuvem(360, 0, "nenhuma", B, "≈ 0"))

# 10. loc x iloc
s = t(195, 22, "0", R, 15, "middle") + t(305, 22, "1", R, 15, "middle")
s += t(195, 42, "flower", G, 16, "middle") + t(305, 42, "insect", G, 16, "middle")
for i, lab in enumerate(["state 1", "state 2", "state 3"]):
    y = 50 + i * 34
    s += t(30, y + 22, lab, G) + t(118, y + 22, i, R)
    s += f'<rect x="140" y="{y}" width="110" height="34" fill="#fff" stroke="#c3c9d4" stroke-width="1.5"/>'
    s += f'<rect x="250" y="{y}" width="110" height="34" fill="#fff" stroke="#c3c9d4" stroke-width="1.5"/>'
s += f'<rect x="250" y="118" width="110" height="34" fill="{Y}" fill-opacity=".35" stroke="{Y}" stroke-width="2.5"/>'
s += t(380, 100, '.loc["state 3", "insect"]', G) + t(380, 128, ".iloc[2, 1]", R) + t(380, 156, "mesma célula!", K, 15)
s += t(30, 190, "verde = rótulo (loc)", G, 15) + t(220, 190, "vermelho = posição (iloc)", R, 15)
files["loc-iloc"] = svg("0 0 560 200", 500, s)

# ------------------------------------------------------------ sprints 4 a 8
import math


def curva(x0, x1, base, alt, mu, sd, a=None, b=None):
    """Pontos de uma normal desenhada entre x0 e x1 (px). a..b recorta (para área)."""
    pts = []
    a = x0 if a is None else a
    b = x1 if b is None else b
    for i in range(0, 121):
        x = a + (b - a) * i / 120
        z = (x - mu) / sd
        pts.append((x, base - alt * math.exp(-z * z / 2)))
    return pts


def path(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def area(x0, x1, base, alt, mu, sd, a, b, cor, op):
    pts = curva(x0, x1, base, alt, mu, sd, a, b)
    return f'<path d="{path(pts)} L{b:.1f} {base} L{a:.1f} {base} Z" fill="{cor}" fill-opacity="{op}" stroke="none"/>'


# 11. boxplot
s = f'<path d="M30 130 H490" stroke="{K}" stroke-width="2"/>'
for v in range(0, 11):
    x = 40 + v * 44
    s += f'<path d="M{x} 126 v8" stroke="{K}" stroke-width="1.5"/>' + t(x, 150, v * 10, K, 13, "middle")
q1, med, q3 = 40 + 3 * 44, 40 + 4.2 * 44, 40 + 5.5 * 44
lo, hi = 40 + 1 * 44, 40 + 8.6 * 44
s += f'<path d="M{lo} 80 H{q1} M{q3} 80 H{hi} M{lo} 66 v28 M{hi} 66 v28" stroke="{B}" stroke-width="2.5" stroke-linecap="round"/>'
s += f'<rect x="{q1}" y="55" width="{q3 - q1}" height="50" rx="4" fill="#eef4ff" stroke="{B}" stroke-width="2.5"/>'
s += f'<path d="M{med} 55 v50" stroke="{P}" stroke-width="3.5"/>'
s += f'<circle cx="{40 + 9.8 * 44}" cy="80" r="6" fill="none" stroke="{R}" stroke-width="2.5"/>'
s += t(q1, 48, "Q1", B, 16, "middle") + t(med, 48, "mediana", P, 16, "middle") + t(q3, 48, "Q3", B, 16, "middle")
s += t(40 + 9.8 * 44, 66, "outlier", R, 15, "middle")
s += f'<path d="M{q1} 22 H{q3}" stroke="{G}" stroke-width="2"/><path d="M{q1} 16 v12 M{q3} 16 v12" stroke="{G}" stroke-width="2"/>'
s += t((q1 + q3) / 2, 14, "IQR = Q3 − Q1 (50% do meio)", G, 15, "middle")
s += t(250, 178, "bigodes vão até o último ponto dentro de 1,5 × IQR; o que passa disso é outlier", K, 14, "middle")
files["boxplot-quartis"] = svg("0 0 520 190", 490, s)

# 12. sino com 68/95/99,7
mu, sd, base, alt = 260, 62, 150, 120
s = ""
for k, cor, op in [(3, B, .12), (2, B, .22), (1, B, .38)]:
    s += area(20, 500, base, alt, mu, sd, mu - k * sd, mu + k * sd, cor, op)
s += f'<path d="{path(curva(40, 480, base, alt, mu, sd))}" fill="none" stroke="{K}" stroke-width="2.5"/>'
s += f'<path d="M30 {base} H490" stroke="{K}" stroke-width="2"/>'
for k in range(-3, 4):
    x = mu + k * sd
    lab = "μ" if k == 0 else f"{'+' if k > 0 else '−'}{abs(k)}σ"
    s += f'<path d="M{x} {base} v6" stroke="{K}" stroke-width="1.5"/>' + t(x, base + 22, lab, P if k == 0 else K, 15, "middle")
s += t(mu - 0.5 * sd, 120, "34%", "#fff", 15, "middle") + t(mu + 0.5 * sd, 120, "34%", "#fff", 15, "middle")
s += t(mu - 1.5 * sd, 140, "13,5%", B, 13, "middle") + t(mu + 1.5 * sd, 140, "13,5%", B, 13, "middle")
s += t(mu + 2.6 * sd, 118, "2,35%", R, 13, "middle") + t(mu - 2.6 * sd, 118, "2,35%", R, 13, "middle")
s += t(20, 24, "±1σ → 68%", P, 15) + t(20, 44, "±2σ → 95%", B, 15) + t(20, 64, "±3σ → 99,7%", R, 15)
s += t(260, 196, "quase tudo cabe em 3 desvios padrão para cada lado da média", R, 15, "middle")
files["sino-tres-sigmas"] = svg("0 0 520 205", 480, s)

# 13. eventos: interseção, exclusivos, independentes
s = (f'<circle cx="70" cy="80" r="42" fill="{B}" fill-opacity=".15" stroke="{B}" stroke-width="2.5"/>'
     f'<circle cx="120" cy="80" r="42" fill="{R}" fill-opacity=".15" stroke="{R}" stroke-width="2.5"/>'
     f'<path d="M95 46 A42 42 0 0 1 95 114 A42 42 0 0 1 95 46 Z" fill="{P}" fill-opacity=".45"/>')
s += t(50, 84, "A", B, 18, "middle") + t(140, 84, "B", R, 18, "middle")
s += t(95, 150, "interseção A ∩ B", P, 16, "middle") + t(95, 172, "os dois acontecem", K, 14, "middle")
s += (f'<circle cx="230" cy="80" r="36" fill="{B}" fill-opacity=".15" stroke="{B}" stroke-width="2.5"/>'
      f'<circle cx="320" cy="80" r="36" fill="{R}" fill-opacity=".15" stroke="{R}" stroke-width="2.5"/>')
s += t(230, 86, "cara", B, 16, "middle") + t(320, 86, "coroa", R, 16, "middle")
s += t(275, 150, "mutuamente exclusivos", G, 16, "middle") + t(275, 172, "P(A ∩ B) = 0", K, 14, "middle")
s += (f'<circle cx="410" cy="78" r="22" fill="#fffbea" stroke="{Y}" stroke-width="2.5"/>'
      f'<rect x="448" y="58" width="40" height="40" rx="8" fill="#fff" stroke="{B}" stroke-width="2.5"/>'
      f'<circle cx="460" cy="70" r="3" fill="{R}"/><circle cx="476" cy="86" r="3" fill="{R}"/>')
s += t(410, 84, "$", "#b98900", 18, "middle") + t(445, 150, "independentes", B, 16, "middle")
s += t(445, 172, "P(A ∩ B) = P(A) · P(B)", K, 14, "middle")
s += t(260, 22, "moeda e dado: um não muda a chance do outro", K, 13, "start")
files["venn-eventos"] = svg("0 0 520 185", 490, s)

# 14. cdf e ppf
mu, sd, base, alt = 260, 70, 150, 115
xq = mu + 0.9 * sd
s = area(30, 490, base, alt, mu, sd, 40, xq, G, .3) + area(30, 490, base, alt, mu, sd, xq, 480, R, .2)
s += f'<path d="{path(curva(40, 480, base, alt, mu, sd))}" fill="none" stroke="{K}" stroke-width="2.5"/>'
s += f'<path d="M30 {base} H490" stroke="{K}" stroke-width="2"/><path d="M{xq} {base} V30" stroke="{P}" stroke-width="2.5" stroke-dasharray="6 5"/>'
s += t(xq, base + 22, "x", P, 17, "middle")
s += t(200, 120, "cdf(x)", G, 18, "middle") + t(200, 140, "área à esquerda", G, 14, "middle")
s += t(xq + 95, 80, "1 − cdf(x)", R, 16, "middle") + t(xq + 95, 98, "área à direita", R, 14, "middle")
s += f'<path d="M{xq + 60} 104 L{xq + 30} 136" stroke="{R}" stroke-width="1.5"/>'
s += t(20, 24, "cdf: dou o x, recebo a área", G, 15) + t(300, 24, "ppf: dou a área, recebo o x", P, 15)
s += t(260, 196, "o \"1 −\" vai por fora da cdf (área à direita) e por dentro da ppf: ppf(1 − 0,05)", K, 13.5, "middle")
files["cdf-ppf"] = svg("0 0 520 205", 490, s)

# 15. caudas bicaudal x unicaudal
def mini_sino(ox, caudas):
    mu, sd, base, alt = ox + 115, 40, 140, 100
    r = ""
    z = 1.96 if caudas == 2 else 1.645
    if caudas == 2:
        r += area(ox, ox + 230, base, alt, mu, sd, ox + 5, mu - z * sd, R, .55) + area(ox, ox + 230, base, alt, mu, sd, mu + z * sd, ox + 225, R, .55)
        r += t(mu - 2.6 * sd, 118, "2,5%", R, 14, "middle") + t(mu + 2.6 * sd, 118, "2,5%", R, 14, "middle")
    else:
        r += area(ox, ox + 230, base, alt, mu, sd, mu + z * sd, ox + 225, R, .55)
        r += t(mu + 2.5 * sd, 112, "5%", R, 15, "middle")
    r += f'<path d="{path(curva(ox + 5, ox + 225, base, alt, mu, sd))}" fill="none" stroke="{K}" stroke-width="2.5"/>'
    r += f'<path d="M{ox} {base} H{ox + 230}" stroke="{K}" stroke-width="2"/>'
    return r
s = mini_sino(10, 2) + mini_sino(275, 1)
s += t(125, 168, "bicaudal: \"é diferente?\"", B, 16, "middle") + t(390, 168, "unicaudal: \"é maior?\"", B, 16, "middle")
s += t(125, 190, "α = 5% dividido nas duas pontas", K, 14, "middle") + t(390, 190, "α = 5% inteiro numa ponta só", K, 14, "middle")
s += t(260, 22, "vermelho = região onde rejeito H0", R, 15, "middle")
files["caudas-hipotese"] = svg("0 0 520 200", 490, s)

# 16. joins
def join(ox, titulo, esq, dir_, meio):
    a = f'<circle cx="{ox + 55}" cy="80" r="40" fill="{B}" fill-opacity="{.35 if esq else 0}" stroke="{B}" stroke-width="2.5"/>'
    b = f'<circle cx="{ox + 105}" cy="80" r="40" fill="{R}" fill-opacity="{.35 if dir_ else 0}" stroke="{R}" stroke-width="2.5"/>'
    m = f'<path d="M{ox + 80} 48.8 A40 40 0 0 1 {ox + 80} 111.2 A40 40 0 0 1 {ox + 80} 48.8 Z" fill="{P}" fill-opacity="{.55 if meio else 0}"/>'
    return a + b + m + t(ox + 80, 145, titulo, K, 17, "middle") + t(ox + 40, 85, "A", B, 16, "middle") + t(ox + 120, 85, "B", R, 16, "middle")
s = join(5, "INNER JOIN", False, False, True) + join(180, "LEFT JOIN", True, False, True) + join(355, "RIGHT JOIN", False, True, True)
s += t(85, 168, "só o que casa", P, 14, "middle") + t(260, 168, "tudo de A + o que casa", B, 14, "middle") + t(435, 168, "tudo de B + o que casa", R, 14, "middle")
s += t(260, 22, "A = tabela do FROM (esquerda), B = tabela do JOIN (direita)", K, 14, "middle")
s += t(260, 192, "linha de A sem par em B volta com NULL nas colunas de B", G, 14, "middle")
files["joins-venn"] = svg("0 0 520 200", 490, s)

# 17. ordem de execução SQL (escada subindo)
passos = ["FROM", "WHERE", "GROUP BY", "HAVING", "SELECT", "ORDER BY", "LIMIT"]
s = ""
for i, p_ in enumerate(passos):
    x, y = 14 + i * 70, 170 - i * 20
    cor = R if p_ == "SELECT" else B
    s += f'<rect x="{x}" y="{y - 26}" width="66" height="30" rx="7" fill="{"#fef2f2" if p_ == "SELECT" else "#eef4ff"}" stroke="{cor}" stroke-width="2.5"/>'
    s += t(x + 33, y - 6, p_, cor, 12 if len(p_) > 6 else 13.5, "middle") + t(x + 33, y + 18, i + 1, K, 14, "middle")
s += t(20, 28, "a gente escreve SELECT primeiro,", K, 15) + t(20, 48, "mas o banco executa nesta ordem", K, 15)
s += t(330, 196, "por isso o apelido do SELECT não vale no WHERE", R, 14, "middle")
files["ordem-execucao-sql"] = svg("0 0 520 205", 490, s)

# 18. GROUP BY x OVER
def tab(ox, oy, linhas, cols, cores):
    r = ""
    for i, ln in enumerate(linhas):
        for j, v in enumerate(ln):
            r += f'<rect x="{ox + j * 52}" y="{oy + i * 26}" width="52" height="26" fill="{cores[i] if j == 0 else "#fff"}" stroke="#c3c9d4" stroke-width="1.5"/>'
            r += t(ox + j * 52 + 26, oy + i * 26 + 18, v, K, 14, "middle")
    return r
cA, cB = "#eef4ff", "#fff7ed"
s = tab(10, 40, [["A", "10"], ["A", "20"], ["B", "5"], ["B", "15"]], 2, [cA, cA, cB, cB])
s += f'<path d="M120 92 h36" stroke="{K}" stroke-width="2.5"/><path d="M150 86 l8 6 -8 6" fill="none" stroke="{K}" stroke-width="2.5"/>'
s += tab(166, 66, [["A", "30"], ["B", "20"]], 2, [cA, cB])
s += t(140, 22, "GROUP BY: as linhas se juntam", R, 15, "middle") + t(140, 170, "4 linhas viram 2", R, 14, "middle")
s += f'<path d="M282 20 V180" stroke="#c3c9d4" stroke-width="2" stroke-dasharray="5 6"/>'
s += tab(300, 40, [["A", "10", "30"], ["A", "20", "30"], ["B", "5", "20"], ["B", "15", "20"]], 3, [cA, cA, cB, cB])
s += f'<rect x="404" y="40" width="52" height="104" fill="none" stroke="{G}" stroke-width="3" rx="3"/>'
s += t(390, 22, "OVER: as linhas ficam", G, 15, "middle") + t(390, 170, "SUM(...) OVER (PARTITION BY grupo)", G, 13, "middle")
s += t(260, 196, "a janela calcula por grupo e devolve o resultado em cada linha", K, 14, "middle")
files["group-vs-over"] = svg("0 0 520 205", 490, s)

# 19. escada do lucro (descendo)
degraus = [("Receita", "1.000.000", B), ("Lucro bruto", "700.000", G), ("Lucro operacional", "500.000", "#b98900"), ("Lucro líquido", "440.000", P)]
gastos = ["− custo primário", "− custos operacionais", "− impostos e juros"]
s = ""
for i, (nome, v, c) in enumerate(degraus):
    x, y, w = 10 + i * 30, 20 + i * 44, 200 - i * 30
    s += f'<rect x="{x}" y="{y}" width="{w + 60}" height="36" rx="6" fill="#fff" stroke="{c}" stroke-width="2.5"/>'
    s += t(x + 10, y + 24, nome, c, 16) + t(x + w + 52, y + 24, v, K, 15, "end")
    if i < 3:
        s += t(x + w + 80, y + 46, gastos[i], R, 15)
        s += f'<path d="M{x + w + 66} {y + 36} q8 4 0 8" fill="none" stroke="{R}" stroke-width="2"/>'
s += t(260, 218, "cada degrau tira um tipo de gasto; a margem divide sempre pela receita do topo", K, 13.5, "middle")
files["escada-lucro"] = svg("0 0 520 228", 490, s)

# 20. funil
etapas = [("Página principal", 10000), ("Produto", 8000), ("Carrinho", 3000), ("Checkout", 1000), ("Pagou", 100)]
s = ""
for i, (nome, n) in enumerate(etapas):
    w = max(30, 300 * n / 10000)
    x, y = 170 - w / 2, 16 + i * 36
    s += f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="6" fill="#eef4ff" stroke="{B}" stroke-width="2.5"/>'
    s += t(330, y + 20, f"{nome}: {n:,}".replace(",", "."), K, 15)
    if i:
        perc = n / etapas[i - 1][1] * 100
        s += t(505, y + 20, f"{perc:.0f}%", R if perc < 20 else G, 15, "end")
s += t(12, 205, "% = quantos passaram da etapa anterior para esta; o vermelho é onde mais vaza", R, 13.5)
files["funil"] = svg("0 0 520 212", 480, s)

# 21. coortes em escada
meses = ["jan", "fev", "mar", "abr"]
vals = [[100, 40, 30, 25], [None, 120, 45, 33], [None, None, 90, 30], [None, None, None, 110]]
heat = ["#2b0a3d", "#7a1f5c", "#c8354a", "#f29e6d", "#fbe3c8"]
s = ""
for j, m in enumerate(meses):
    s += t(150 + j * 64, 30, m, B, 15, "middle")
for i, m in enumerate(meses):
    s += t(80, 62 + i * 34, f"coorte {m}", P, 14, "end")
    for j in range(4):
        v = vals[i][j]
        x, y = 118 + j * 64, 40 + i * 34
        if v is None:
            s += f'<rect x="{x}" y="{y}" width="64" height="34" fill="#fff" stroke="#e2e6ee" stroke-width="1" stroke-dasharray="3 4"/>'
            continue
        c = heat[0] if v >= 100 else heat[1] if v >= 40 else heat[2] if v >= 30 else heat[3]
        s += f'<rect x="{x}" y="{y}" width="64" height="34" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
        s += t(x + 32, y + 23, v, "#fff" if v >= 30 else K, 15, "middle")
s += t(380, 70, "linha = a vida", P, 15) + t(380, 90, "de uma coorte", P, 15)
s += t(380, 130, "coluna = mês", B, 15) + t(380, 150, "do calendário", B, 15)
s += t(380, 186, "vazio = coorte", K, 14) + t(380, 204, "ainda não existia", K, 14)
files["coorte-escada"] = svg("0 0 520 212", 480, s)

# 22. balança LTV x CAC
s = f'<path d="M200 40 V180 M150 180 H250" stroke="{K}" stroke-width="3" stroke-linecap="round"/>'
s += f'<path d="M80 60 L320 30" stroke="{K}" stroke-width="3" stroke-linecap="round"/><circle cx="200" cy="45" r="5" fill="{K}"/>'
s += f'<path d="M80 60 L50 110 M80 60 L110 110 M320 30 L290 80 M320 30 L350 80" stroke="{K}" stroke-width="1.5"/>'
s += f'<path d="M40 110 H120 q-6 18 -40 18 q-34 0 -40 -18 Z" fill="#f0fdf4" stroke="{G}" stroke-width="2.5"/>'
s += f'<path d="M280 80 H360 q-6 18 -40 18 q-34 0 -40 -18 Z" fill="#fef2f2" stroke="{R}" stroke-width="2.5"/>'
s += t(80, 104, "LTV", G, 18, "middle") + t(320, 74, "CAC", R, 18, "middle")
s += t(80, 150, "o que o cliente", G, 14, "middle") + t(80, 168, "deixa de lucro", G, 14, "middle")
s += t(320, 122, "o que custou", R, 14, "middle") + t(320, 140, "trazer ele", R, 14, "middle")
s += t(390, 40, "LTV / CAC", P, 17) + t(390, 62, "> 1: o cliente", G, 15) + t(390, 80, "se paga", G, 15)
s += t(390, 110, "< 1: cada cliente", R, 15) + t(390, 128, "dá prejuízo", R, 15)
files["ltv-cac-balanca"] = svg("0 0 520 190", 480, s)

# ---------- 23. cena real: cupom do caixa + etiqueta da prateleira (7.4)
def seta(x1, y1, x2, y2, c):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 9 * math.cos(a - 0.45), y2 - 9 * math.sin(a - 0.45))
    p2 = (x2 - 9 * math.cos(a + 0.45), y2 - 9 * math.sin(a + 0.45))
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="5 5"/>'
            f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{x2} {y2} L{p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>')

zig = "".join(f" l8 10 l8 -10" for _ in range(10))
s = f'<path d="M20 20 h160 v170{zig.replace("l8 10 l8 -10", "l-8 10 l-8 -10")} z" fill="#fff" stroke="{K}" stroke-width="2.5" stroke-linejoin="round"/>'
s += t(100, 44, "CUPOM", K, 18, "middle") + t(100, 64, "loja 3", K, 15, "middle")
s += f'<path d="M34 74 h132" stroke="#c3c9d4" stroke-width="1.5" stroke-dasharray="3 4"/>'
s += t(34, 98, "12/03  14:37", B, 16) + t(34, 124, "leite  ......  ?", R, 17) + t(34, 150, "pão  ........  ?", R, 17)
s += t(100, 182, "transactions", K, 13, "middle")
# prateleira com etiqueta
s += f'<path d="M330 150 H500" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'
s += f'<rect x="352" y="86" width="40" height="64" rx="8" fill="#eef4ff" stroke="{B}" stroke-width="2.5"/>' + t(372, 124, "leite", B, 13, "middle")
s += f'<rect x="410" y="104" width="52" height="46" rx="10" fill="#fffbea" stroke="{Y}" stroke-width="2.5"/>' + t(436, 132, "pão", "#b98900", 13, "middle")
s += f'<rect x="340" y="156" width="150" height="38" rx="4" fill="#fffbea" stroke="{Y}" stroke-width="2.5"/>'
s += t(415, 172, "leite  R$ 4,50", K, 14, "middle") + t(415, 188, "loja 3 · coleta 12/03 08:00", K, 11, "middle")
s += t(415, 30, "products_stores", K, 13, "middle") + t(415, 52, "a etiqueta de preço", G, 15, "middle") + t(415, 70, "de cada loja, cada dia", G, 15, "middle")
s += seta(150, 120, 336, 168, P)
s += t(196, 100, "mesmo produto,", P, 14) + t(196, 116, "mesma loja, mesmo DIA", P, 14)
files["cupom-etiqueta"] = svg("0 0 520 205", 490, s)

# ---------- 24. JOIN que duplica (7.4): antes -> depois
def cel(x, y, w, txt, fill="#fff", c=K, stroke="#c3c9d4"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="24" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            + t(x + w / 2, y + 17, txt, c, 13, "middle"))

s = t(10, 18, "transactions", B, 14)
s += cel(10, 26, 60, "compra", "#eef4ff", B) + cel(70, 26, 60, "produto", "#eef4ff", B)
s += cel(10, 50, 60, "1") + cel(70, 50, 60, "leite")
s += cel(10, 74, 60, "2") + cel(70, 74, 60, "pão")
s += t(10, 126, "products_stores", "#b98900", 14)
s += cel(10, 134, 60, "produto", "#fffbea", "#b98900") + cel(70, 134, 60, "preço", "#fffbea", "#b98900") + cel(130, 134, 60, "coleta", "#fffbea", "#b98900")
s += cel(10, 158, 60, "leite") + cel(70, 158, 60, "4,50") + cel(130, 158, 60, "08:00")
s += cel(10, 182, 60, "leite") + cel(70, 182, 60, "4,70") + cel(130, 182, 60, "17:00")
s += cel(10, 206, 60, "pão") + cel(70, 206, 60, "6,00") + cel(130, 206, 60, "08:00")
s += f'<path d="M206 118 h46" stroke="{K}" stroke-width="2.5"/><path d="M246 112 l8 6 -8 6" fill="none" stroke="{K}" stroke-width="2.5"/>'
s += t(229, 104, "JOIN", K, 14, "middle")
s += t(266, 70, "resultado", G, 14)
s += cel(266, 78, 60, "compra", "#f0fdf4", G) + cel(326, 78, 60, "produto", "#f0fdf4", G) + cel(386, 78, 60, "preço", "#f0fdf4", G)
s += cel(266, 102, 60, "1", "#fef2f2", R, R) + cel(326, 102, 60, "leite", "#fef2f2", R, R) + cel(386, 102, 60, "4,50", "#fef2f2", R, R)
s += cel(266, 126, 60, "1", "#fef2f2", R, R) + cel(326, 126, 60, "leite", "#fef2f2", R, R) + cel(386, 126, 60, "4,70", "#fef2f2", R, R)
s += cel(266, 150, 60, "2") + cel(326, 150, 60, "pão") + cel(386, 150, 60, "6,00")
s += t(266, 196, "2 compras viraram 3 linhas:", R, 14) + t(266, 214, "o leite teve 2 coletas no dia.", R, 14)
s += t(266, 232, "Contou antes e depois? 2 ≠ 3.", P, 14)
files["join-duplica"] = svg("0 0 520 240", 480, s)

# ---------- 25. LAG olhando a linha de cima (7.6)
s = cel(20, 30, 70, "mês", "#eef4ff", B) + cel(90, 30, 80, "compras", "#eef4ff", B) + cel(170, 30, 100, "LAG(compras)", "#fffbea", "#b98900") + cel(270, 30, 90, "variação", "#f0fdf4", G)
rows = [("jan", 100, None), ("fev", 120, 100), ("mar", 90, 120)]
for i, (m, c, lag) in enumerate(rows):
    y = 54 + i * 24
    s += cel(20, y, 70, m) + cel(90, y, 80, str(c))
    s += cel(170, y, 100, "NULL" if lag is None else str(lag), "#fff", R if lag is None else K)
    var = "NULL" if lag is None else f"{c - lag:+d}"
    s += cel(270, y, 90, var, "#fff", R if lag is None or c - lag < 0 else G)
    if lag is not None:
        s += f'<path d="M152 {y - 12} C 180 {y - 12}, 186 {y + 8}, 200 {y + 12}" fill="none" stroke="{P}" stroke-width="2" stroke-dasharray="4 4"/>'
        s += f'<path d="M192 {y + 6} l9 6 -10 2" fill="none" stroke="{P}" stroke-width="2"/>'
s += t(380, 60, "LAG = o valor", P, 15) + t(380, 80, "da linha de cima", P, 15)
s += t(380, 116, "variação =", G, 15) + t(380, 136, "compras − LAG", G, 15)
s += t(380, 172, "jan não tem mês", R, 14) + t(380, 190, "anterior: NULL", R, 14)
s += t(20, 150, "ORDER BY mes dentro do OVER diz quem é \"a linha de cima\".", K, 14)
files["lag-janela"] = svg("0 0 520 200", 480, s)

# ---------- 26. requisição como pedido no restaurante (7.1)
s = boneco(40, B).replace('cy="120"', 'cy="80"').replace(" 130 v30", " 90 v30").replace(" 140 l", " 100 l").replace(" 160 l", " 120 l")
s += t(40, 160, "você", B, 14, "middle") + t(40, 178, "(Python)", B, 12, "middle")
s += f'<rect x="380" y="40" width="120" height="100" rx="10" fill="#f4f6f9" stroke="{K}" stroke-width="2.5"/>'
s += f'<path d="M400 70 h80 M400 90 h60 M400 110 h70" stroke="#c3c9d4" stroke-width="3" stroke-linecap="round"/>'
s += t(440, 160, "servidor do site", K, 14, "middle") + t(440, 178, "(a cozinha)", K, 12, "middle")
s += f'<path d="M80 62 H360" stroke="{P}" stroke-width="2.5"/><path d="M352 55 l10 7 -10 7" fill="none" stroke="{P}" stroke-width="2.5"/>'
s += t(220, 52, "requests.get(url) = o pedido", P, 15, "middle")
s += f'<path d="M370 118 H90" stroke="{G}" stroke-width="2.5"/><path d="M98 111 l-10 7 10 7" fill="none" stroke="{G}" stroke-width="2.5"/>'
s += t(230, 108, "resposta: 200 + o HTML (o prato)", G, 15, "middle")
s += t(230, 146, "404 = não tem isso no cardápio", R, 14, "middle") + t(230, 166, "500 = deu problema na cozinha", R, 14, "middle")
files["web-garcom"] = svg("0 0 520 190", 470, s)

# ---------- 27. WHERE e SELECT como peneira (7.2)
livros = [("It", "King", "1138"), ("Carrie", "King", "199"), ("Duna", "Herbert", "896"), ("Coraline", "Gaiman", "162")]
s = t(10, 18, "books", B, 14)
for j, h in enumerate(["name", "author", "pages"]):
    s += cel(10 + j * 64, 26, 64, h, "#eef4ff", B)
for i, row in enumerate(livros):
    keep = int(row[2]) > 700
    for j, v in enumerate(row):
        s += cel(10 + j * 64, 50 + i * 24, 64, v, "#fff", K if keep else "#9aa3b2", "#c3c9d4")
    if not keep:
        s += f'<path d="M14 {62 + i * 24} H198" stroke="{R}" stroke-width="2"/>'
s += f'<path d="M150 156 v0" />' + t(10, 166, "WHERE pages &gt; 700", R, 15) + t(10, 186, "risca as LINHAS que não passam", R, 13)
s += f'<path d="M214 86 h46" stroke="{K}" stroke-width="2.5"/><path d="M254 80 l8 6 -8 6" fill="none" stroke="{K}" stroke-width="2.5"/>'
s += t(282, 42, "SELECT name, author", G, 15)
s += cel(282, 50, 80, "name", "#f0fdf4", G) + cel(362, 50, 80, "author", "#f0fdf4", G)
s += cel(282, 74, 80, "It") + cel(362, 74, 80, "King")
s += cel(282, 98, 80, "Duna") + cel(362, 98, 80, "Herbert")
s += t(282, 146, "e o SELECT escolhe", G, 13) + t(282, 164, "as COLUNAS que aparecem", G, 13)
files["where-peneira"] = svg("0 0 520 195", 470, s)

# ---------- 28. retenção x cancelamento do Minder (8.2)
ativos = [1000, 700, 500, 550]
s = f'<path d="M40 20 V170 H330" fill="none" stroke="{K}" stroke-width="2"/>'
for i, a in enumerate(ativos):
    x = 60 + i * 68; h = a * 0.11
    s += f'<rect x="{x}" y="{170 - h}" width="44" height="{h}" rx="4" fill="#eef4ff" stroke="{B}" stroke-width="2.5"/>'
    s += t(x + 22, 165 - h, f"{a:,}".replace(",", "."), K, 13, "middle") + t(x + 22, 188, f"sem {i}", K, 13, "middle")
    s += t(x + 22, 30, f"{round(a / 10)}%", G, 14, "middle")
    if i:
        ch = (a / ativos[i - 1] - 1) * 100
        s += t(x + 22, 208, f"{ch:+.1f}%".replace(".", ","), R if ch < 0 else G, 13, "middle")
s += t(346, 34, "verde: retenção", G, 14) + t(346, 52, "(÷ semana 0)", G, 12)
s += t(346, 84, "vermelho: cancelamento", R, 14) + t(346, 102, "(÷ semana anterior)", R, 12)
s += t(346, 140, "a sem 3 cresceu:", P, 13) + t(346, 158, "gente voltou", P, 13)
files["retencao-minder"] = svg("0 0 520 216", 470, s)

# ---------- 29. ponto de equilíbrio da bicicleta (8.3)
X = lambda n: 50 + n * 1.6
Yv = lambda v: 170 - (v + 3000) * 0.022
s = f'<path d="M50 20 V180 M50 {Yv(0)} H380" fill="none" stroke="{K}" stroke-width="2"/>'
s += t(386, Yv(0) + 5, "0", K, 13)
s += f'<path d="M{X(0)} {Yv(-3000)} L{X(200)} {Yv(3000)}" stroke="{B}" stroke-width="3"/>'
s += f'<circle cx="{X(100)}" cy="{Yv(0)}" r="6" fill="{Y}" stroke="{K}" stroke-width="1.5"/>'
s += t(X(100) + 12, Yv(0) + 22, "100 bicicletas: zera", "#b98900", 14)
s += f'<circle cx="{X(50)}" cy="{Yv(-1500)}" r="4" fill="{R}"/>' + t(X(50) + 12, Yv(-1500) + 16, "50 vendas: −1.500", R, 13)
s += t(X(200) - 4, Yv(3000) - 10, "200 vendas: +3.000", G, 13, "end")
s += t(X(0) + 6, Yv(-3000) + 18, "0 vendas: −3.000 (os fixos)", R, 12)
s += t(398, 60, "cada bicicleta", B, 14) + t(398, 78, "sobra 30", B, 14)
s += t(398, 110, "lucro =", K, 14) + t(398, 128, "30 × vendas", K, 14) + t(398, 146, "− 3.000", K, 14)
files["equilibrio-bicicleta"] = svg("0 0 520 200", 470, s)

# ---------- 30. semana com 4 pessoas: DAU x WAU (8.4)
dias = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
gente = [("Ana", B, [0, 2, 4]), ("Bia", G, [0, 1]), ("Caio", P, [6]), ("Duda", R, [1, 3, 5])]
s = ""
for j, d in enumerate(dias):
    s += t(110 + j * 44, 22, d, K, 13, "middle")
for i, (n, c, ds) in enumerate(gente):
    y = 44 + i * 26
    s += t(20, y + 5, n, c, 14)
    for j in range(7):
        s += f'<circle cx="{110 + j * 44}" cy="{y}" r="8" fill="{c if j in ds else "none"}" stroke="{c if j in ds else "#e2e6ee"}" stroke-width="1.5"/>'
dau = [sum(j in ds for _, _, ds in gente) for j in range(7)]
for j, v in enumerate(dau):
    s += t(110 + j * 44, 160, v, K, 14, "middle")
s += t(20, 160, "DAU", K, 14)
s += t(20, 188, "9 acessos na semana, mas só 4 pessoas: WAU = 4. DAU médio = 9 ÷ 7 ≈ 1,3", K, 13)
s += t(430, 60, "grude =", P, 14) + t(430, 78, "1,3 ÷ 4", P, 14) + t(430, 96, "≈ 32%", P, 14)
files["dau-wau-semana"] = svg("0 0 520 200", 470, s)

# ---------- 31. mesma média, desvios diferentes (4.1)
s = ""
for k, (nome, c, vals, sd) in enumerate([("pizzaria A", G, [28, 29, 30, 31, 32], "1,4"), ("pizzaria B", R, [10, 20, 30, 40, 50], "14,1")]):
    y = 62 + k * 84
    s += t(10, y + 5, nome, c, 15) + f'<path d="M110 {y} H400" stroke="{K}" stroke-width="2"/>'
    for v in vals:
        x = 110 + (v - 5) * 5.8
        s += f'<circle cx="{x:.1f}" cy="{y}" r="7" fill="{c}" fill-opacity=".55" stroke="{c}" stroke-width="1.5"/>'
        if k or v in (28, 32):
            s += t(round(x, 1), y + 26, v, K, 13, "middle")
    s += t(416, y - 2, "desvio padrão", c, 14) + t(416, y + 18, sd + " min", c, 16)
s += f'<path d="M255 30 V158" stroke="{B}" stroke-width="2" stroke-dasharray="5 5"/>' + t(255, 20, "média das duas: 30 min", B, 15, "middle")
files["desvio-pizzarias"] = svg("0 0 520 185", 480, s)

# ---------- 32. pódio x casquinha (4.2)
def podio(x, y, ordem):
    cs = {"A": B, "B": R, "C": G}
    o = ""
    for dx, h, quem in ((0, 16, ordem[1]), (20, 26, ordem[0]), (40, 9, ordem[2])):
        o += f'<rect x="{x + dx}" y="{y - h}" width="20" height="{h}" fill="#fff" stroke="{K}" stroke-width="1.5"/>'
        o += t(x + dx + 10, y - h - 5, quem, cs[quem], 16, "middle")
    return o
s = t(130, 20, "pódio: a ordem importa", P, 16, "middle")
for i, o in enumerate(["ABC", "ACB", "BAC", "BCA", "CAB", "CBA"]):
    s += podio(14 + (i % 3) * 82, 84 + (i // 3) * 64, o)
s += t(130, 178, "3! = 6 resultados", P, 15, "middle")
s += f'<path d="M275 14 V182" stroke="#c3c9d4" stroke-width="2" stroke-dasharray="4 5"/>'
s += t(398, 20, "casquinha: tanto faz", "#b98900", 16, "middle")
s += f'<path d="M374 108 L398 160 L422 108 z" fill="#fffbea" stroke="{Y}" stroke-width="2.5" stroke-linejoin="round"/>'
for cx, cy, c, q in ((384, 94, B, "A"), (412, 94, R, "B"), (398, 68, G, "C")):
    s += f'<circle cx="{cx}" cy="{cy}" r="16" fill="#fff" stroke="{c}" stroke-width="2.5"/>' + t(cx, cy + 6, q, c, 15, "middle")
s += t(398, 178, "1 combinação", "#b98900", 15, "middle")
files["podio-casquinha"] = svg("0 0 520 190", 480, s)

# ---------- 33. a colher e a panela (4.3)
_r = random.Random(7)
s = f'<path d="M30 66 V140 q0 26 26 26 H194 q26 0 26 -26 V66" fill="#fff7ed" stroke="{K}" stroke-width="3"/>'
s += f'<ellipse cx="125" cy="66" rx="95" ry="17" fill="#ffedd5" stroke="{K}" stroke-width="3"/>'
s += f'<path d="M30 90 h-14 v18 h14 M220 90 h14 v18 h-14" fill="none" stroke="{K}" stroke-width="3"/>'
for i in range(30):
    s += f'<circle cx="{46 + (i % 10) * 17.5 + _r.uniform(-4, 4):.1f}" cy="{100 + (i // 10) * 22 + _r.uniform(-4, 4):.1f}" r="4.5" fill="{[G, R, Y][(i + i // 10) % 3]}"/>'
s += t(125, 190, "população: a panela inteira", K, 15, "middle")
s += f'<path d="M240 70 h56" stroke="{P}" stroke-width="2.5"/><path d="M289 63 l9 7 -9 7" fill="none" stroke="{P}" stroke-width="2.5"/>' + t(268, 56, "sorteia", P, 14, "middle")
s += f'<path d="M388 72 L498 34" stroke="{K}" stroke-width="5" stroke-linecap="round"/><ellipse cx="352" cy="82" rx="40" ry="22" fill="#ffedd5" stroke="{K}" stroke-width="3"/>'
for cx, cy, c in ((332, 78, G), (350, 90, R), (368, 78, Y), (348, 72, G), (372, 90, R), (332, 92, Y)):
    s += f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="{c}"/>'
s += t(385, 132, "amostra: uma colher", K, 15, "middle")
s += t(385, 160, "mesma mistura da panela", G, 14, "middle") + t(385, 178, "= representativa", G, 14, "middle")
files["sopa-amostra"] = svg("0 0 520 200", 480, s)

# ---------- 34. TCL com sorteio de verdade (4.3)
_r = random.Random(4)
pop = [_r.expovariate(1 / 10) for _ in range(20000)]
medias = [sum(_r.choices(pop, k=40)) / 40 for _ in range(4000)]
def barras(x0, larg, dados, lo, hi, n, c, fundo):
    cont = [0] * n
    for v in dados:
        i = int((v - lo) / (hi - lo) * n)
        if 0 <= i < n:
            cont[i] += 1
    w, o = larg / n, ""
    for i, q in enumerate(cont):
        h = q / max(cont) * 100
        o += f'<rect x="{x0 + i * w:.1f}" y="{150 - h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fundo}" stroke="{c}" stroke-width="1.5"/>'
    return o + f'<path d="M{x0 - 4} 150 h{larg + 8}" stroke="{K}" stroke-width="2"/>'
s = barras(20, 170, pop, 0, 50, 14, B, "#eef4ff") + barras(336, 170, medias, 4, 16, 17, G, "#f0fdf4")
s += t(105, 24, "os dados: tortos", B, 16, "middle") + t(421, 24, "as médias: um sino", G, 16, "middle")
s += f'<path d="M204 100 h114" stroke="{P}" stroke-width="2.5"/><path d="M310 93 l9 7 -9 7" fill="none" stroke="{P}" stroke-width="2.5"/>'
s += t(261, 66, "sorteia 40,", P, 14, "middle") + t(261, 84, "tira a média", P, 14, "middle") + t(261, 124, "repete muitas", P, 14, "middle") + t(261, 142, "vezes", P, 14, "middle")
mx1, mx2 = 20 + 10 / 50 * 170, 336 + (10 - 4) / 12 * 170
for mx in (mx1, mx2):
    s += f'<path d="M{mx:.1f} 36 V156" stroke="{R}" stroke-width="2" stroke-dasharray="5 4"/>' + t(round(mx, 1), 172, "média 10", R, 14, "middle")
files["tcl-medias"] = svg("0 0 520 182", 490, s)

# ---------- 35. 18 caras em 20 (4.3)
from math import comb
s = f'<path d="M28 150 H492" stroke="{K}" stroke-width="2"/>'
for k in range(21):
    p = comb(20, k) / 2 ** 20
    x, ext = 34 + k * 22, k <= 2 or k >= 18
    h = max(p * 620, 2)
    s += f'<rect x="{x}" y="{150 - h:.1f}" width="17" height="{h:.1f}" fill="{R if ext else "#eef4ff"}" stroke="{R if ext else B}" stroke-width="1.5"/>'
    if k % 2 == 0:
        s += t(x + 8, 168, k, R if ext else K, 13, "middle")
s += t(262, 188, "número de caras em 20 jogadas", K, 14, "middle") + t(262, 26, "moeda honesta: perto de 10", B, 15, "middle")
s += f'<path d="M438 104 V138 M432 130 l6 9 6 -9" fill="none" stroke="{R}" stroke-width="2.5"/>'
s += t(438, 78, "deu 18 caras", R, 15, "middle") + t(438, 96, "quase impossível", R, 14, "middle")
s += t(76, 112, "a outra ponta", R, 14, "middle") + t(76, 130, "também conta", R, 14, "middle")
files["moeda-valor-p"] = svg("0 0 520 198", 490, s)

def flecha(x1, y, x2, c=K):
    return f'<path d="M{x1} {y} H{x2} M{x2 - 8} {y - 6} l8 6 -8 6" fill="none" stroke="{c}" stroke-width="2.5" stroke-linecap="round"/>'

# ---------- 36. antecipada x defasada (9.1)
nuvem_d = "q-24 0 -24 -20 q0 -18 20 -20 q6 -22 30 -20 q22 2 26 20 q24 0 24 20 q0 20 -24 20 z"
s = f'<path d="M66 92 {nuvem_d}" fill="#dfe4ee" stroke="{K}" stroke-width="2.5"/>'
s += t(92, 124, "nuvem escura", B, 16, "middle") + t(92, 146, "ANTECIPADA", B, 15, "middle") + t(92, 166, "dá tempo de agir", G, 14, "middle")
s += flecha(158, 74, 194)
s += f'<path d="M236 72 {nuvem_d}" fill="#dfe4ee" stroke="{K}" stroke-width="2"/>'
for i in range(6):
    s += f'<path d="M{226 + i * 14} 80 l-5 16" stroke="{B}" stroke-width="2.5" stroke-linecap="round"/>'
s += t(262, 124, "chuva", K, 16, "middle") + t(262, 146, "o resultado", K, 14, "middle")
s += flecha(326, 74, 362)
s += f'<path d="M376 86 H504" stroke="{K}" stroke-width="2.5"/><ellipse cx="420" cy="88" rx="32" ry="7" fill="#cfe0ff" stroke="{B}" stroke-width="2"/><ellipse cx="476" cy="90" rx="18" ry="5" fill="#cfe0ff" stroke="{B}" stroke-width="2"/>'
s += t(440, 124, "chão molhado", R, 16, "middle") + t(440, 146, "DEFASADA", R, 15, "middle") + t(440, 166, "só conta o que já foi", R, 14, "middle")
files["chuva-antecipada"] = svg("0 0 520 178", 480, s)

# ---------- 37. receita em pedaços (9.1)
s = ""
for i, (a, b, c, f) in enumerate([("2.000", "visitantes", B, "#eef4ff"), ("3%", "compram", P, "#f7f0fb"), ("R$ 50", "cada pedido", "#b98900", "#fffbea"), ("R$ 3.000", "receita", G, "#f0fdf4")]):
    x = 10 + i * 132
    s += f'<rect x="{x}" y="30" width="100" height="62" rx="10" fill="{f}" stroke="{c}" stroke-width="2.5"/>' + t(x + 50, 58, a, c, 20, "middle") + t(x + 50, 80, b, K, 14, "middle")
    if i < 3:
        s += t(x + 116, 68, "×" if i < 2 else "=", K, 22, "middle")
s += f'<path d="M14 100 q0 12 12 12 h198 q12 0 12 -12" fill="none" stroke="{P}" stroke-width="2"/>' + t(125, 134, "2.000 × 3% = 60 pedidos", P, 15, "middle")
s += t(394, 134, "60 × 50 = 3.000", G, 15, "middle")
files["receita-brigadeiro"] = svg("0 0 520 146", 480, s)

# ---------- 38. sorteio do teste A/B (9.2)
def gente_mini(x, y, c):
    return f'<circle cx="{x}" cy="{y}" r="6" fill="none" stroke="{c}" stroke-width="2"/><path d="M{x} {y + 6} v12 M{x - 7} {y + 11} h14 M{x} {y + 18} l-6 9 M{x} {y + 18} l6 9" stroke="{c}" stroke-width="2" stroke-linecap="round"/>'
s = "".join(gente_mini(24 + (i % 3) * 26, 62 + (i // 3) * 42, [B, R, R, B, R, B][i]) for i in range(6))
s += t(50, 166, "visitantes", K, 14, "middle") + flecha(100, 100, 132)
s += f'<circle cx="164" cy="100" r="24" fill="#fffbea" stroke="{Y}" stroke-width="3"/>' + t(164, 106, "A/B", "#b98900", 16, "middle") + t(164, 146, "sorteio", "#b98900", 15, "middle")
for y, c, g, rot, w, f in ((54, B, "A", "botão atual", 46, "#eef4ff"), (138, R, "B", "botão novo", 66, "#fef2f2")):
    s += f'<path d="M188 {92 if g == "A" else 108} L226 {y}" stroke="{c}" stroke-width="2.5"/>'
    s += f'<rect x="230" y="{y - 32}" width="178" height="66" rx="10" fill="{f}" stroke="{c}" stroke-width="2.5"/>' + t(242, y + 7, g, c, 22)
    s += "".join(gente_mini(276 + i * 20, y - 12, c) for i in range(3))
    s += f'<rect x="{364 - w / 2}" y="{y - 14}" width="{w}" height="18" rx="6" fill="{c}"/>' + t(364, y + 24, rot, c, 13, "middle")
s += f'<path d="M424 22 q12 0 12 14 v46 q0 14 10 14 q-10 0 -10 14 v46 q0 14 -12 14" fill="none" stroke="{P}" stroke-width="2.5"/>'
s += t(454, 82, "a Páscoa", P, 14) + t(454, 100, "pega os", P, 14) + t(454, 118, "dois igual", P, 14)
files["ab-sorteio"] = svg("0 0 525 182", 480, s)

# ---------- 39. diferença absoluta x relativa (9.2)
s = ""
for ox, tit, a, b, la, lb, ab, rel in ((20, "preço do brigadeiro", 5, 6, "R$ 5", "R$ 6", "+ R$ 1", "+ 20%"), (280, "conversão", 1.05, 1.25, "1,05%", "1,25%", "+ 0,20 p.p.", "+ 19%")):
    e = 90 / b
    s += t(ox + 110, 20, tit, K, 16, "middle") + f'<path d="M{ox} 150 H{ox + 126}" stroke="{K}" stroke-width="2.5"/>'
    s += f'<rect x="{ox + 10}" y="{150 - a * e:.1f}" width="44" height="{a * e:.1f}" fill="#eef4ff" stroke="{B}" stroke-width="2.5"/>'
    s += f'<rect x="{ox + 70}" y="{150 - a * e:.1f}" width="44" height="{a * e:.1f}" fill="#f0fdf4" stroke="{G}" stroke-width="2.5"/>'
    s += f'<rect x="{ox + 70}" y="60" width="44" height="{(b - a) * e:.1f}" fill="{G}" stroke="{G}" stroke-width="2.5"/>'
    s += t(ox + 32, 168, la, B, 15, "middle") + t(ox + 92, 168, lb, G, 15, "middle")
    s += t(ox + 128, 64, "absoluta", P, 13) + t(ox + 128, 82, ab, P, 16) + t(ox + 128, 114, "relativa", R, 13) + t(ox + 128, 132, rel, R, 16)
files["pp-relativo"] = svg("0 0 520 178", 480, s)

M = 'font-family="Cascadia Mono, Consolas, monospace" xml:space="preserve"'
def mono(x, y, s, c=K, size=13):
    return f'<text x="{x}" y="{y}" font-size="{size}" {M} fill="{c}">{s}</text>'

# ---------- 40. forma e biscoitos (5.4)
def biscoito(cx, cy, e, cor, fundo, trac=""):
    d = (f"M{cx - 9 * e} {cy - 14 * e} A{14 * e} {14 * e} 0 1 1 {cx + 9 * e} {cy - 14 * e} L{cx + 34 * e} {cy - 12 * e} q{9 * e} {8 * e} 0 {16 * e} "
         f"L{cx + 14 * e} {cy + 5 * e} L{cx + 24 * e} {cy + 36 * e} q{-9 * e} {10 * e} {-17 * e} 2 L{cx} {cy + 20 * e} L{cx - 7 * e} {cy + 38 * e} "
         f"q{-9 * e} {8 * e} {-17 * e} {-2 * e} L{cx - 14 * e} {cy + 5 * e} L{cx - 34 * e} {cy + 4 * e} q{-9 * e} {-8 * e} 0 {-16 * e} z")
    return f'<path d="{d}" fill="{fundo}" stroke="{cor}" stroke-width="3" stroke-linejoin="round" {trac}/>'
def rosto(cx, cy):
    return (f'<circle cx="{cx - 5}" cy="{cy - 26}" r="2" fill="{K}"/><circle cx="{cx + 5}" cy="{cy - 26}" r="2" fill="{K}"/>'
            f'<path d="M{cx - 5} {cy - 19} q5 5 10 0" fill="none" stroke="{K}" stroke-width="1.8"/><circle cx="{cx}" cy="{cy - 4}" r="2" fill="{R}"/><circle cx="{cx}" cy="{cy + 7}" r="2" fill="{R}"/>')
s = biscoito(80, 78, 1.25, B, "#fff", 'stroke-dasharray="7 5"') + t(80, 150, "class Knight", B, 16, "middle") + t(80, 170, "a forma", B, 14, "middle")
s += flecha(140, 78, 188, K)
for cx, nome, vida in ((246, "Arthur", "110"), (392, "Lancelot", "100")):
    s += biscoito(cx, 78, 1.1, "#b5651d", "#fdebd3") + rosto(cx, 78)
    s += t(cx, 150, f"name = {nome}", "#b5651d", 15, "middle") + t(cx, 170, f"health = {vida}", G, 15, "middle")
s += t(319, 22, "os biscoitos: cada objeto tem os seus dados", K, 14, "middle")
files["forma-biscoito"] = svg("0 0 520 182", 480, s)

# ---------- 41. caminhos do try (5.4)
def caixinha(x, y, w, a, b, c, f):
    return f'<rect x="{x}" y="{y}" width="{w}" height="48" rx="10" fill="{f}" stroke="{c}" stroke-width="2.5"/>' + t(x + w / 2, y + 21, a, c, 17, "middle") + t(x + w / 2, y + 39, b, K, 13, "middle")
s = caixinha(10, 66, 104, "try", "tenta abrir", B, "#eef4ff")
s += caixinha(196, 14, 130, "else", "só se deu certo", G, "#f0fdf4") + caixinha(196, 118, 130, "except", "só se deu erro", R, "#fef2f2")
s += caixinha(406, 66, 106, "finally", "sempre roda", P, "#f7f0fb")
for y1, y2, c in ((80, 38, G), (100, 142, R)):
    s += f'<path d="M116 {y1} C150 {y1} 152 {y2} 186 {y2} M179 {y2 - 6} l8 6 -8 6" fill="none" stroke="{c}" stroke-width="2.5" stroke-linecap="round"/>'
    s += f'<path d="M328 {y2} C364 {y2} 364 {y1} 396 {y1} M389 {y1 - 6} l8 6 -8 6" fill="none" stroke="{c}" stroke-width="2.5" stroke-linecap="round"/>'
s += t(128, 42, "deu certo", G, 14, "middle") + t(128, 148, "deu erro", R, 14, "middle")
files["try-caminhos"] = svg("0 0 520 176", 480, s)

# ---------- 42. json ida e volta (5.4)
s = f'<rect x="10" y="46" width="176" height="64" rx="10" fill="#fffbea" stroke="{Y}" stroke-width="2.5"/>' + mono(24, 84, "'{\"base\": \"USD\"}'", K, 14) + t(98, 30, "texto JSON", "#b98900", 16, "middle") + t(98, 132, "viaja pela internet", K, 14, "middle")
s += f'<rect x="336" y="46" width="176" height="64" rx="10" fill="#eef4ff" stroke="{B}" stroke-width="2.5"/>' + mono(362, 84, "{'base': 'USD'}", K, 14) + t(424, 30, "dicionário Python", B, 16, "middle") + t(424, 132, "dá para usar ['base']", K, 14, "middle")
s += flecha(198, 62, 324, G) + t(261, 52, "json.loads", G, 16, "middle")
s += f'<path d="M324 94 H198 M206 88 l-8 6 8 6" fill="none" stroke="{P}" stroke-width="2.5" stroke-linecap="round"/>' + t(261, 116, "json.dumps", P, 16, "middle")
files["json-ida-volta"] = svg("0 0 520 144", 480, s)

# ---------- 43. ler o traceback de baixo para cima (6.1)
s = f'<rect x="10" y="10" width="330" height="152" rx="10" fill="#fff" stroke="{K}" stroke-width="2.5"/>'
for y, txt, c in ((34, "KeyError   Traceback (most recent call last)", "#9aa3b2"), (56, "Cell In[3], line 2", "#9aa3b2"), (80, "      1 precos = {'leite': 4.5}", K), (102, "----&gt; 2 precos['pão']", B), (144, "KeyError: 'pão'", R)):
    s += mono(22, y, txt, c, 11.5 if y < 60 else 13)
s += f'<rect x="16" y="128" width="128" height="24" rx="6" fill="none" stroke="{R}" stroke-width="2"/>'
for y, c, n, a, b in ((140, R, "1", "comece aqui: o tipo", "do erro e o detalhe"), (98, B, "2", "depois a setinha:", "a linha do seu código")):
    x0 = 150 if n == "1" else 196
    s += f'<path d="M356 {y} H{x0} M{x0 + 8} {y - 6} l-8 6 8 6" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>'
    s += f'<circle cx="368" cy="{y}" r="11" fill="{c}"/>' + t(368, y + 5, n, "#fff", 15, "middle") + t(386, y - 2, a, c, 13) + t(386, y + 14, b, c, 13)
s += f'<path d="M368 64 V36 M362 44 l6 -9 6 9" fill="none" stroke="{G}" stroke-width="2.5" stroke-linecap="round"/>' + t(386, 46, "de baixo para cima", G, 14)
files["traceback-leitura"] = svg("0 0 520 172", 490, s)

# ---------- 44. lista de dicionários vira tabela (6.2)
s = ""
for y, c, f, n, a in ((14, B, "#eef4ff", "The Shawshank R.", "1994"), (88, G, "#f0fdf4", "The Godfather", "1972")):
    s += f'<rect x="10" y="{y}" width="196" height="62" rx="10" fill="{f}" stroke="{c}" stroke-width="2.5"/>'
    s += t(22, y + 25, "movie_name:", P, 14) + t(106, y + 25, n, K, 13) + t(22, y + 47, "year:", P, 14) + t(106, y + 47, a, K, 14)
s += flecha(218, 82, 290) + t(254, 68, "pd.DataFrame", K, 13, "middle")
s += cel(302, 46, 140, "movie_name", "#f7f0fb", P) + cel(442, 46, 64, "year", "#f7f0fb", P)
s += cel(302, 70, 140, "The Shawshank R.", "#eef4ff") + cel(442, 70, 64, "1994", "#eef4ff")
s += cel(302, 94, 140, "The Godfather", "#f0fdf4") + cel(442, 94, 64, "1972", "#f0fdf4")
s += t(404, 36, "chave = coluna", P, 14, "middle") + t(404, 140, "dicionário = linha", K, 14, "middle")
files["dicts-tabela"] = svg("0 0 520 160", 480, s)

# ---------- 45. o caminho do analista (1.1)
def ret(x, y, w, h, c=K, f="#fff", rx=4, sw=2.5, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{c}" stroke-width="{sw}" {extra}/>'
def traco(d, c=K, w=2.5, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
s = ""
for a, x, y in ((-16, 22, 58), (12, 50, 50), (-4, 36, 66)):
    s += f'<g transform="rotate({a} {x + 20} {y + 28})">' + ret(x, y, 42, 56, Y, "#fffbea") + traco(f"M{x + 8} {y + 14} h26 M{x + 8} {y + 25} h18 M{x + 8} {y + 36} h26", K, 1.8) + "</g>"
s += t(58, 152, "notas bagunçadas", K, 14, "middle") + flecha(112, 92, 146)
for r in range(4):
    for c in range(3):
        s += ret(158 + c * 26, 58 + r * 17, 26, 17, B, "#dce7ff" if r == 0 else "#fff", 0, 1.8)
s += t(197, 152, "tabela limpa", B, 14, "middle") + flecha(248, 92, 282)
s += traco("M296 52 V126 H384", K)
for i, (h, c) in enumerate(((26, "#cfd6e2"), (32, "#cfd6e2"), (64, G), (38, "#cfd6e2"))):
    s += f'<rect x="{304 + i * 20}" y="{125 - h}" width="14" height="{h}" fill="{c}"/>'
s += t(351, 54, "sáb", G, 13, "middle") + t(340, 152, "análise", G, 14, "middle") + flecha(396, 92, 428)
s += f'<circle cx="466" cy="82" r="13" fill="#fff" stroke="{P}" stroke-width="2.5"/><circle cx="461" cy="80" r="1.8" fill="{K}"/><circle cx="471" cy="80" r="1.8" fill="{K}"/>' + traco("M461 87 q5 4 10 0", K, 1.8)
s += traco("M446 128 v-12 q0 -18 20 -18 q20 0 20 18 v12", P)
s += ret(402, 8, 116, 44, P, "#f7f0fb", 12, 2) + traco("M460 53 l4 9", P, 2) + t(460, 27, "mais gente", K, 14, "middle") + t(460, 44, "no sábado!", K, 14, "middle")
s += t(466, 152, "decisão", P, 14, "middle")
files["caminho-analista"] = svg("0 0 524 162", 490, s)

# ---------- 46. módulo com ovos (1.2)
def ovo(cx, cy, c="#b5651d", f="#fdebd3"):
    return f'<path d="M{cx} {cy - 13} C{cx + 8} {cy - 13} {cx + 11} {cy} {cx + 10} {cy + 4} A10 9 0 0 1 {cx - 10} {cy + 4} C{cx - 11} {cy} {cx - 8} {cy - 13} {cx} {cy - 13} z" fill="{f}" stroke="{c}" stroke-width="2"/>'
s = ""
for i in range(4):
    x = 10 + i * 92
    s += "".join(ovo(x + 15 + j * 26, 46) for j in range(3))
    s += f'<path d="M{x} 46 h82 l-5 24 h-72 z" fill="#dfe5ee" stroke="{K}" stroke-width="2.5" stroke-linejoin="round"/>' + t(x + 41, 64, i + 1, K, 14, "middle")
s += ovo(418, 54, R, "#ffe3e0") + ovo(448, 54, R, "#ffe3e0")
s += traco("M10 84 q0 10 12 10 h328 q12 0 12 -10", B) + t(186, 118, "14 // 3 = 4 caixas cheias", B, 17, "middle")
s += traco("M402 84 q0 10 12 10 h38 q12 0 12 -10", R) + t(433, 118, "14 % 3 = 2 sobram", R, 17, "middle")
files["modulo-ovos"] = svg("0 0 520 130", 480, s)

# ---------- 47. fatia com tesoura (1.3)
def tesoura(cx, y, c):
    return (traco(f"M{cx - 7} {y} L{cx + 4} {y + 25} M{cx + 7} {y} L{cx - 4} {y + 25}", c, 2.5)
            + f'<circle cx="{cx - 10}" cy="{y - 6}" r="6" fill="none" stroke="{c}" stroke-width="2.5"/><circle cx="{cx + 10}" cy="{y - 6}" r="6" fill="none" stroke="{c}" stroke-width="2.5"/>')
s = ""
pos = lambda i: 14 + i * 40 + (14 if i >= 4 else 0) + (14 if i >= 9 else 0)
for i, ch in enumerate("São Paulo, B"):
    dentro = 4 <= i < 9
    s += ret(pos(i), 56, 36, 40, G if dentro else "#b8c0cd", "#f0fdf4" if dentro else "#fff", 7)
    s += t(pos(i) + 18, 84, ch, K if dentro else "#9aa3b2", 22, "middle") + t(pos(i) + 18, 116, i, G if dentro else "#9aa3b2", 15, "middle")
for i in (4, 9):
    s += tesoura(pos(i) - 9, 18, R) + traco(f"M{pos(i) - 9} 50 V102", R, 2, 'stroke-dasharray="4 5"')
s += traco(f"M{pos(4)} 126 q0 10 12 10 h{pos(8) + 36 - pos(4) - 24} q12 0 12 -10", G) + t((pos(4) + pos(8) + 36) / 2, 158, "city[4:9] → 'Paulo'", G, 18, "middle")
files["fatia-tesoura"] = svg("0 0 524 168", 480, s)

# ---------- 48. append x extend na geladeira (1.4)
def geladeira(x, c):
    return ret(x, 34, 120, 142, K, "#f4f8ff", 10, 3) + traco(f"M{x + 6} 80 h108 M{x + 6} 126 h108", "#9aa3b2", 2)
def comida(x, y, nome, c=B, f="#eef4ff"):
    return ret(x, y, 74, 26, c, f, 7, 2) + t(x + 37, y + 18, nome, K, 14, "middle")
def sacola(x, y):
    return (f'<path d="M{x} {y} h92 l-5 36 h-82 z" fill="#fdebd3" stroke="#b5651d" stroke-width="2.5" stroke-linejoin="round"/>' + traco(f"M{x + 30} {y} q16 -14 32 0", "#b5651d")
            + t(x + 46, y + 23, "pão, ovo", K, 14, "middle"))
s = geladeira(64, R) + comida(87, 49, "leite") + sacola(78, 88)
s += t(124, 22, "append(['pão', 'ovo'])", R, 17, "middle") + t(124, 200, "len = 2", R, 17, "middle") + t(124, 220, "['leite', ['pão', 'ovo']]", K, 14, "middle")
s += geladeira(334, G) + comida(357, 49, "leite") + comida(357, 95, "pão", G, "#f0fdf4") + comida(357, 141, "ovo", G, "#f0fdf4")
s += t(394, 22, "extend(['pão', 'ovo'])", G, 17, "middle") + t(394, 200, "len = 3", G, 17, "middle") + t(394, 220, "['leite', 'pão', 'ovo']", K, 14, "middle")
files["append-extend"] = svg("0 0 520 230", 450, s)

# ---------- 49. sort x sorted na estante (1.4)
def estante(x, y, ordem, apagada=False):
    cor = {1: (B, "#dce7ff"), 2: (G, "#d9f5e0"), 3: (Y, "#fff3c4")}
    o = ""
    for i, n in enumerate(ordem):
        h = 20 + n * 10
        c, f = cor[n]
        o += ret(x + 10 + i * 28, y - h, 24, h, c, f, 3, 2) + t(x + 22 + i * 28, y - 8, n, K, 15, "middle")
    return o + traco(f"M{x} {y + 2} h104", "#b5651d", 5)
s = t(50, 62, "years.sort()", R, 17, "middle") + estante(116, 76, (3, 1, 2)) + flecha(232, 52, 268, R) + estante(280, 76, (1, 2, 3))
s += t(398, 48, "a mesma estante,", R, 14) + t(398, 66, "agora arrumada", R, 14)
s += traco("M10 100 H510", "#cfd6e2", 1.5, 'stroke-dasharray="4 6"')
s += t(50, 162, "sorted(years)", G, 17, "middle") + estante(116, 176, (3, 1, 2)) + t(250, 162, "+", G, 28, "middle") + estante(280, 176, (1, 2, 3))
s += t(398, 148, "a original fica igual", G, 14) + t(398, 166, "e nasce outra", G, 14)
files["sort-sorted"] = svg("0 0 526 188", 490, s)

# ---------- 50. if / elif / else como estrada (1.6)
s = f'<path d="M0 124 H512" stroke="#dfe5ee" stroke-width="34"/>'
for x, cor in ((120, "#eceff4"), (262, "#bfe8c9"), (404, "#eceff4")):
    s += f'<path d="M{x - 30} 124 Q{x + 14} 124 {x + 20} 72" fill="none" stroke="{cor}" stroke-width="26"/>'
s += traco("M6 124 H512", "#fff", 2.5, 'stroke-dasharray="12 10"')
for x, n, p, r, c in ((120, "if", "chuva?", "guarda-chuva", "#8b94a3"), (262, "elif", "sol?", "chapéu", G), (404, "elif", "neve?", "gorro", "#8b94a3")):
    s += t(x + 22, 64, r, c, 15, "middle") + ret(x - 46, 152, 80, 40, c, "#fff", 8) + traco(f"M{x - 6} 151 v-8", c) + t(x - 6, 168, n, c, 14, "middle") + t(x - 6, 185, p, K, 14, "middle")
s += t(506, 168, "else:", "#8b94a3", 14, "end") + t(506, 185, "nada", K, 14, "end")
s += traco("M62 124 H232 Q272 122 281 84 M273 91 l9 -9 6 11", G, 3)
s += f'<path d="M14 128 v-10 q0 -3 4 -3 l5 -10 h20 l6 10 q8 0 8 5 v8 z" fill="{B}" stroke="{K}" stroke-width="2" stroke-linejoin="round"/><circle cx="25" cy="129" r="5" fill="#fff" stroke="{K}" stroke-width="2"/><circle cx="46" cy="129" r="5" fill="#fff" stroke="{K}" stroke-width="2"/>'
s += t(4, 92, "weather = 'sol'", B, 15) + t(282, 24, "item = 'chapéu'", G, 17, "middle") + traco("M282 30 v16", G, 2)
files["if-estrada"] = svg("0 0 514 200", 480, s)

# ---------- 51. gavetas por área (2.2)
s = t(84, 20, "clientes", K, 15, "middle")
for i, (n, v, c, f) in enumerate((("Jack", "150000", G, "#f0fdf4"), ("Nina", "250000", B, "#eef4ff"), ("Alex", "193000", G, "#f0fdf4"), ("Dana", "310000", B, "#eef4ff"))):
    y = 30 + i * 42
    s += ret(10, y, 150, 34, c, f, 8, 2) + f'<circle cx="28" cy="{y + 13}" r="5" fill="none" stroke="{c}" stroke-width="2"/>' + traco(f"M19 {y + 28} q0 -9 9 -9 q9 0 9 9", c, 2)
    s += t(46, y + 22, n, K, 15) + t(152, y + 22, v, K, 15, "end")
    alvo = 72 if c == G else 152
    s += traco(f"M168 {y + 17} C214 {y + 17} 212 {alvo} 252 {alvo} M245 {alvo - 6} l8 6 -8 6", c, 2.2)
s += ret(264, 24, 246, 176, K, "#f4f6f9", 8, 3)
for y, n, v, c, f in ((34, "Healthcare", "[150000, 193000]", G, "#f0fdf4"), (116, "Telecom", "[250000, 310000]", B, "#eef4ff")):
    s += ret(274, y, 226, 74, c, f, 6, 2.5) + ret(337, y + 8, 100, 24, Y, "#fffbea", 4, 2) + t(387, y + 25, n, K, 15, "middle")
    s += t(387, y + 52, v, c, 17, "middle") + traco(f"M371 {y + 64} h32", K, 3)
s += t(387, 220, "chave = etiqueta, valor = lista", K, 14, "middle")
files["gavetas-area"] = svg("0 0 520 230", 480, s)

# ---------- 52. função como liquidificador (2.3)
s = ret(14, 40, 132, 34, B, "#eef4ff", 8, 2) + t(80, 62, "price = 20", K, 15, "middle") + ret(14, 92, 132, 34, P, "#f7f0fb", 8, 2) + t(80, 114, "quantity = 20", K, 15, "middle")
s += t(80, 26, "parâmetros", B, 15, "middle")
s += traco("M152 57 C200 50 262 -10 274 36 M267 29 l7 8 6 -9", B) + traco("M152 109 C196 104 206 8 246 36 M236 35 l10 2 -1 -10", P)
s += f'<path d="M222 42 h78 l-10 84 h-58 z" fill="#f4f8ff" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' + f'<path d="M226 74 q17 -9 35 0 t35 0 l-6 50 h-58 z" fill="#ffd9b0"/>' + traco("M297 58 q28 0 22 28 q-4 22 -28 22", K, 3)
s += traco("M252 104 l18 -10 M252 94 l18 10", K, 2.5)
s += f'<path d="M230 128 h62 l10 42 h-82 z" fill="#dfe5ee" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="261" cy="150" r="8" fill="{G}" stroke="{K}" stroke-width="2"/>'
s += t(261, 192, "calculate_total_price", K, 15, "middle") + flecha(330, 130, 388, G) + t(358, 116, "return", G, 16, "middle")
s += f'<path d="M404 84 h64 l-8 86 h-48 z" fill="#fff" stroke="{G}" stroke-width="3" stroke-linejoin="round"/><path d="M408 104 h56 l-6 63 h-44 z" fill="#ffd9b0"/>' + traco("M440 82 l12 -32 h14", R, 3)
s += t(436, 142, "360.0", K, 18, "middle") + t(436, 192, "resultado", G, 15, "middle")
files["funcao-liquidificador"] = svg("0 0 510 202", 470, s)

# ---------- 53. print x return (2.3)
def bolo(cx, y):
    return (ret(cx - 32, y - 34, 64, 34, "#b5651d", "#fdebd3", 5, 2.5) + f'<path d="M{cx - 32} {y - 28} q0 -10 8 -10 h48 q8 0 8 10 q-8 10 -16 0 q-8 10 -16 0 q-8 10 -16 0 q-8 10 -16 0 z" fill="#ffd0dc" stroke="{R}" stroke-width="2"/>'
            + f'<circle cx="{cx}" cy="{y - 43}" r="5" fill="{R}"/>' + t(cx, y - 6, "5", K, 17, "middle"))
def pessoa(cx, y, c, braco):
    return (f'<circle cx="{cx}" cy="{y}" r="12" fill="#fff" stroke="{c}" stroke-width="2.5"/><circle cx="{cx - 4}" cy="{y - 1}" r="1.7" fill="{K}"/><circle cx="{cx + 4}" cy="{y - 1}" r="1.7" fill="{K}"/>'
            + traco(f"M{cx} {y + 12} v36 M{cx} {y + 48} l-11 24 M{cx} {y + 48} l11 24 " + braco, c))
s = t(118, 22, "print", R, 20, "middle") + ret(20, 42, 110, 92, K, "#f4f8ff", 6, 3) + bolo(75, 122) + traco("M34 60 l14 -10 M34 74 l28 -20", "#b9c6dd", 2) + traco("M12 136 h126", K, 4)
s += pessoa(182, 76, R, "M182 98 l-14 14 M182 98 l14 14") + traco("M178 84 q4 -4 8 0", K, 1.8) + t(118, 172, "olha, mas não leva", K, 15, "middle") + t(118, 194, "x = None", R, 17, "middle")
s += traco("M258 16 V196", "#cfd6e2", 1.5, 'stroke-dasharray="4 6"')
s += t(390, 22, "return", G, 20, "middle") + pessoa(340, 76, G, "M340 100 l34 8 M340 106 l34 14") + traco("M336 81 q4 4 8 0", K, 1.8) + bolo(410, 116) + traco("M372 118 h76", K, 4)
s += t(390, 172, "leva para casa e usa", K, 15, "middle") + t(390, 194, "y = 5", G, 17, "middle")
files["print-return"] = svg("0 0 510 204", 450, s)

# ---------- 54. máscara True/False (2.4)
linhas = (("0", "pop", "200"), ("1", "rock", "15"), ("2", "pop", "100"), ("3", "jazz", "240"), ("4", "pop", "30"))
s = t(92, 20, "df", K, 16, "middle") + t(247, 20, "é pop?", P, 16, "middle") + t(430, 20, "df[df['genre'] == 'pop']", G, 15, "middle")
for x0 in (10, 346):
    s += cel(x0, 30, 26, "", "#eceff4") + cel(x0 + 26, 30, 64, "genre", "#eceff4") + cel(x0 + 90, 30, 78, "total play", "#eceff4")
k = 0
for i, (a, b, c) in enumerate(linhas):
    y, sim = 54 + i * 24, b == "pop"
    f = "#f0fdf4" if sim else "#fff"
    s += cel(10, y, 26, a, f) + cel(36, y, 64, b, f) + cel(100, y, 78, c, f)
    s += cel(214, y, 66, "True" if sim else "False", "#d9f5e0" if sim else "#ffe3e0", G if sim else R)
    if sim:
        yy = 54 + k * 24
        s += cel(346, yy, 26, a, "#f0fdf4") + cel(372, yy, 64, b, "#f0fdf4") + cel(436, yy, 78, c, "#f0fdf4")
        s += traco(f"M284 {y + 12} C314 {y + 12} 312 {yy + 12} 340 {yy + 12}", G, 2.2)
        k += 1
    else:
        s += traco(f"M288 {y + 7} l10 10 M298 {y + 7} l-10 10", R, 2.2)
s += flecha(184, 114, 208, P) + t(430, 152, "ficaram 3 das 5 linhas", K, 14, "middle")
files["mascara-filtro"] = svg("0 0 520 182", 490, s)

# ---------- 55. fillna x dropna (2.5)
def tabcasos(x, y, dados, cor="#eceff4"):
    o = cel(x, y, 70, "país", cor) + cel(x + 70, y, 62, "casos", cor)
    for i, (a, b, f, c) in enumerate(dados):
        o += cel(x, y + 24 + i * 24, 70, a, "#fff") + cel(x + 70, y + 24 + i * 24, 62, b, f, c)
    return o
s = tabcasos(14, 56, (("França", "10", "#fff", K), ("Brasil", "NaN", "#ffe3e0", R), ("China", "20", "#fff", K)))
s += traco("M156 92 C200 88 200 50 246 48 M238 42 l9 6 -8 7", B) + traco("M156 116 C200 120 200 160 246 162 M239 155 l8 7 -9 6", R)
s += t(160, 50, "fillna(0)", B, 17) + t(160, 172, "dropna()", R, 17)
s += tabcasos(262, 4, (("França", "10", "#fff", K), ("Brasil", "0", "#dce7ff", B), ("China", "20", "#fff", K)))
s += tabcasos(262, 124, (("França", "10", "#fff", K), ("China", "20", "#fff", K)))
s += t(410, 48, "3 linhas", B, 15) + t(410, 68, "média 10", K, 15) + t(410, 154, "2 linhas", R, 15) + t(410, 174, "média 15", K, 15)
files["fillna-dropna"] = svg("0 0 500 202", 440, s)

# ---------- 56. três crachás do Federer (2.5)
def cracha(x, y, nome, n, c, f, w=132):
    return (traco(f"M{x + w / 2 - 16} {y - 14} L{x + w / 2} {y + 4} L{x + w / 2 + 16} {y - 14}", "#9aa3b2", 2.5) + ret(x, y, w, 76, c, f, 9, 2.5)
            + f'<circle cx="{x + w / 2}" cy="{y + 20}" r="9" fill="#fff" stroke="{c}" stroke-width="2"/>' + traco(f"M{x + w / 2 - 16} {y + 42} q0 -12 16 -12 q16 0 16 12", c, 2)
            + t(x + w / 2, y + 58, nome, K, 15, "middle") + t(x + w / 2, y + 95, n, c, 15, "middle"))
s = cracha(8, 22, "Roger Federer", "5 títulos", G, "#f0fdf4", 108) + cracha(122, 22, "Roger Federerr", "2 títulos", R, "#fef2f2", 108) + cracha(236, 22, "Roger Fedrer", "1 título", R, "#fef2f2", 108)
s += flecha(350, 60, 400, K) + t(375, 48, "replace", K, 14, "middle") + cracha(408, 22, "Roger Federer", "8 títulos", G, "#f0fdf4", 108)
s += t(176, 142, "nunique() = 3", R, 16, "middle") + t(462, 142, "nunique() = 1", G, 16, "middle")
files["crachas-federer"] = svg("0 0 524 152", 490, s)

# ---------- 57. separador errado e certo (3.1)
s = t(100, 18, "read_csv(arquivo)", R, 15, "middle") + t(390, 18, "read_csv(arquivo, sep='|')", G, 15, "middle")
s += cel(10, 28, 180, "pais|nome|mw", "#ffe3e0")
for i, (a, b, c) in enumerate((("Brasil", "Itaipu", "14000"), ("Canadá", "Bruce", "6384"), ("França", "Cattenom", "5448"))):
    y = 52 + i * 24
    s += cel(10, y, 180, f"{a}|{b}|{c}")
    s += cel(280, y, 70, a) + cel(350, y, 84, b) + cel(434, y, 66, c)
for x, w, n in ((280, 70, "pais"), (350, 84, "nome"), (434, 66, "mw")):
    s += cel(x, 28, w, n, "#d9f5e0")
s += flecha(206, 76, 264, K) + t(100, 146, "1 coluna: não dá para usar", R, 15, "middle") + t(390, 146, "3 colunas", G, 15, "middle")
files["sep-coluna"] = svg("0 0 510 156", 480, s)

# ---------- 58. MCAR, MAR, MNAR (3.2)
s = ""
idades = ("16", "17", "30", "45")
for k, (nome, pt, c, doses) in enumerate((
        ("MCAR", "sem padrão nenhum", B, ("0", "", "2", "")),
        ("MAR", "só os menores de 18", "#b98900", ("", "", "2", "9")),
        ("MNAR", "só quem bebe muito", R, ("0", "9!", "2", "12!")))):
    x = 14 + k * 172
    s += ret(x, 28, 148, 150, K, "#fff", 8, 2.5) + t(x + 74, 20, nome, c, 18, "middle")
    s += cel(x + 14, 42, 54, "idade", "#eceff4") + cel(x + 68, 42, 66, "doses", "#eceff4")
    for i, (a, d) in enumerate(zip(idades, doses)):
        falta = d == "" or d.endswith("!")
        s += cel(x + 14, 66 + i * 24, 54, a, "#fff3c4" if k == 1 and i < 2 else "#fff") + cel(x + 68, 66 + i * 24, 66, ("? (" + d[:-1] + ")" if d.endswith("!") else "?") if falta else d, "#ffe3e0" if falta else "#fff", R if falta else K)
    s += t(x + 74, 200, pt, c, 14, "middle")
s += t(512, 220, "entre parênteses, o valor que não foi contado", "#6b7585", 13, "end")
files["tipos-ausente"] = svg("0 0 520 226", 490, s)

# ---------- 59. porteiro do where (3.3)
s = t(60, 22, "publisher", K, 15, "middle") + t(436, 22, "depois", K, 15, "middle")
for i, (a, ok) in enumerate((("Nintendo", True), ("Max Five", False), ("Sega", True))):
    y = 34 + i * 46
    c = G if ok else R
    s += ret(10, y, 100, 32, c, "#f0fdf4" if ok else "#fef2f2", 7, 2) + t(60, y + 21, a, K, 15, "middle")
    s += traco(f"M114 {y + 16} H168", c, 2)
    s += traco(f"M300 {y + 16} H380 M372 {y + 10} l8 6 -8 6", c, 2.2) + t(338, y + 9, "True: fica" if ok else "False: troca", c, 13, "middle")
    s += ret(386, y, 100, 32, c, "#f0fdf4" if ok else "#fef2f2", 7, 2) + t(436, y + 21, a if ok else "other", K, 15, "middle")
s += ret(172, 34, 126, 124, P, "#f7f0fb", 10, 2.5)
s += f'<path d="M222 52 h26 v-9 h-26 z M216 54 h38" fill="{K}" stroke="{K}" stroke-width="3"/><circle cx="235" cy="66" r="12" fill="#fff" stroke="{K}" stroke-width="2.5"/><circle cx="231" cy="65" r="1.7" fill="{K}"/><circle cx="239" cy="65" r="1.7" fill="{K}"/>' + traco("M231 71 h8", K, 1.8)
s += f'<path d="M208 116 q0 -36 27 -36 q27 0 27 36 z" fill="{K}"/>' + f'<path d="M235 84 l-4 5 4 14 4 -14 z" fill="{R}"/>'
s += t(235, 134, "NÃO está na", P, 14, "middle") + t(235, 150, "lista de raras?", P, 14, "middle")
files["where-porteiro"] = svg("0 0 496 172", 460, s)

# ---------- 60. eixo cortado (3.4)
s = ""
for x, base, titulo, c, nota in ((60, 0, "eixo começa no 0", G, "quase iguais"), (320, 90, "eixo começa no 90", R, "parece o dobro!")):
    s += traco(f"M{x} 34 V150 H{x + 150}", K) + t(x + 75, 22, titulo, c, 16, "middle")
    s += t(x - 8, 154, base, K, 14, "end") + t(x - 8, 55, "100", K, 14, "end")
    for i, (n, v) in enumerate((("A", 95), ("B", 100))):
        h = (v - base) / (100 - base) * 100
        s += f'<rect x="{x + 22 + i * 62}" y="{149 - h:.1f}" width="44" height="{h:.1f}" fill="{B if i == 0 else Y}"/>' + t(x + 44 + i * 62, 168, n, K, 15, "middle") + t(x + 44 + i * 62, 143 - h, v, K, 14, "middle")
    s += t(x + 75, 190, nota, c, 15, "middle")
files["eixo-cortado"] = svg("0 0 500 200", 440, s)

# ---------- 61. sorvete, afogamento e calor (3.4)
s = f'<circle cx="250" cy="46" r="24" fill="#fff3c4" stroke="{Y}" stroke-width="3"/>'
import math as _m
for k in range(10):
    a = k * _m.pi / 5
    s += traco(f"M{250 + 31 * _m.cos(a):.0f} {46 + 31 * _m.sin(a):.0f} L{250 + 40 * _m.cos(a):.0f} {46 + 40 * _m.sin(a):.0f}", Y, 3)
s += t(250, 51, "calor", "#b98900", 15, "middle")
s += traco("M204 62 C160 72 130 84 112 106 M112 95 l-1 12 12 -2", "#b98900", 3) + traco("M296 62 C340 72 370 84 388 106 M377 105 l12 2 -1 -12", "#b98900", 3)
s += f'<path d="M74 142 h36 l-18 40 z" fill="#fdebd3" stroke="#b5651d" stroke-width="2.5" stroke-linejoin="round"/><path d="M72 142 q-4 -24 20 -24 q24 0 20 24 z" fill="#ffd0dc" stroke="{R}" stroke-width="2.5"/>'
s += t(92, 204, "mais sorvete", K, 15, "middle")
s += traco("M352 164 q12 -10 24 0 t24 0 t24 0 M352 178 q12 -10 24 0 t24 0 t24 0", B, 3) + f'<circle cx="388" cy="136" r="10" fill="#fff" stroke="{K}" stroke-width="2.5"/>' + traco("M380 156 l-14 -22 M396 156 l14 -22", K) + f'<circle cx="388" cy="140" r="2.5" fill="{K}"/>'
s += t(388, 204, "mais afogamentos", K, 15, "middle")
s += traco("M136 152 H338 M330 146 l8 6 -8 6", "#b8c0cd", 2.5, 'stroke-dasharray="7 6"') + traco("M226 138 l26 28 M252 138 l-26 28", R, 4) + t(239, 186, "não é causa", R, 15, "middle")
files["sorvete-afogamento"] = svg("0 0 500 214", 430, s)

# ---------- 62. fuso: localize x convert (3.5)
def relogio(cx, cy, h, m, c, f="#fff"):
    ah, am = _m.radians((h + m / 60) * 30 - 90), _m.radians(m * 6 - 90)
    o = f'<circle cx="{cx}" cy="{cy}" r="32" fill="{f}" stroke="{K}" stroke-width="3"/>'
    for k in range(12):
        a = k * _m.pi / 6
        o += f'<circle cx="{cx + 26 * _m.cos(a):.1f}" cy="{cy + 26 * _m.sin(a):.1f}" r="1.4" fill="{K}"/>'
    return o + traco(f"M{cx} {cy} L{cx + 14 * _m.cos(ah):.1f} {cy + 14 * _m.sin(ah):.1f}", c, 4) + traco(f"M{cx} {cy} L{cx + 22 * _m.cos(am):.1f} {cy + 22 * _m.sin(am):.1f}", K, 2.5)
def etiqueta(cx, y, txt, c):
    return ret(cx - 38, y, 76, 22, c, "#fffbea", 5, 2) + t(cx, y + 16, txt, K, 13, "middle")
s = relogio(54, 46, 4, 31, B) + t(54, 98, "04:31", K, 17, "middle") + t(54, 118, "sem fuso", "#8b94a3", 14, "middle")
s += flecha(98, 46, 204, B) + t(151, 34, "tz_localize", B, 15, "middle") + t(151, 66, "cola a etiqueta", K, 13, "middle")
s += relogio(252, 46, 4, 31, B, "#eef4ff") + t(252, 98, "04:31", K, 17, "middle") + etiqueta(252, 104, "UTC", B)
s += flecha(296, 46, 402, G) + t(349, 34, "tz_convert", G, 15, "middle") + t(349, 66, "gira os ponteiros", K, 13, "middle")
s += relogio(450, 46, 2, 31, G, "#f0fdf4") + t(450, 98, "02:31", K, 17, "middle") + etiqueta(450, 104, "São Paulo", G)
files["fuso-relogio"] = svg("0 0 504 134", 470, s)

# ---------- 63. apply linha a linha com carimbo (3.6)
s = cel(10, 40, 62, "ano", "#eceff4") + cel(72, 40, 62, "total", "#eceff4") + cel(370, 40, 120, "game_category", "#d9f5e0")
for i, (a, v, r, c) in enumerate((("1989", "0.6", "retro", P), ("1985", "40.2", "classic", B), ("2015", "0.4", "recent", G))):
    y = 64 + i * 32
    s += ret(10, y + 2, 124, 26, c, "#fff", 4, 2) + t(41, y + 20, a, K, 15, "middle") + t(103, y + 20, v, K, 15, "middle")
    s += traco(f"M138 {y + 15} H178 M171 {y + 9} l8 6 -8 6", c, 2.2) + traco(f"M318 {y + 15} H364 M356 {y + 9} l8 6 -8 6", c, 2.2)
    s += ret(384, y + 3, 92, 24, c, "#fff", 4, 2.5, f'transform="rotate(-3 430 {y + 15})"') + t(430, y + 20, r, c, 16, "middle")
s += ret(184, 42, 130, 118, K, "#f4f6f9", 10, 2.5)
s += f'<path d="M238 58 q11 -12 22 0 q2 10 -4 22 h-14 q-6 -12 -4 -22 z" fill="#fdebd3" stroke="#b5651d" stroke-width="2.5"/>' + ret(224, 80, 50, 14, "#b5651d", "#fdebd3", 3, 2.5) + traco("M226 100 h46", R, 4)
s += t(249, 124, "era_sales_group", K, 14, "middle") + t(249, 144, "lê ano e total", "#8b94a3", 13, "middle")
s += t(72, 28, "uma linha por vez", K, 14, "middle") + t(430, 28, "coluna nova", G, 14, "middle")
files["apply-carimbo"] = svg("0 0 500 172", 470, s)

# ---------- 64. concat x merge (3.7)
def tab2(x, y, a, b, linhas, wa, wb, f):
    o = cel(x, y, wa, a, "#eceff4") + cel(x + wa, y, wb, b, "#eceff4")
    for i, (p, q) in enumerate(linhas):
        o += cel(x, y + 24 * (i + 1), wa, p, f) + cel(x + wa, y + 24 * (i + 1), wb, q, f)
    return o
s = t(112, 18, "concat: empilha", B, 17, "middle")
s += tab2(6, 32, "nome", "nota", (("Ana", "8"), ("Bia", "6")), 46, 42, "#eef4ff") + tab2(6, 128, "nome", "nota", (("Caio", "9"), ("Davi", "7")), 46, 42, "#fff3c4")
s += flecha(102, 114, 128, B) + tab2(138, 56, "nome", "nota", (("Ana", "8"), ("Bia", "6")), 46, 42, "#eef4ff") + cel(138, 128, 46, "Caio", "#fff3c4") + cel(184, 128, 42, "9", "#fff3c4") + cel(138, 152, 46, "Davi", "#fff3c4") + cel(184, 152, 42, "7", "#fff3c4")
s += traco("M245 10 V200", "#cfd6e2", 1.5, 'stroke-dasharray="4 6"')
s += t(388, 18, "merge: casa pela chave", G, 17, "middle")
s += tab2(264, 32, "nome", "nota", (("Ana", "8"), ("Bia", "6")), 52, 44, "#eef4ff") + tab2(408, 32, "nome", "turma", (("Bia", "B"), ("Ana", "A")), 52, 50, "#fff3c4")
s += traco("M362 68 C384 68 384 92 406 92", G, 2.5) + traco("M362 92 C384 92 384 68 406 68", G, 2.5) + traco("M388 112 V126 M382 119 l6 8 6 -8", G)
s += cel(315, 134, 52, "nome", "#d9f5e0") + cel(367, 134, 44, "nota", "#eceff4") + cel(411, 134, 50, "turma", "#eceff4")
for i, (a, b, c) in enumerate((("Ana", "8", "A"), ("Bia", "6", "B"))):
    s += cel(315, 158 + i * 24, 52, a, "#f0fdf4") + cel(367, 158 + i * 24, 44, b, "#eef4ff") + cel(411, 158 + i * 24, 50, c, "#fff3c4")
files["concat-merge"] = svg("0 0 516 212", 450, s)

# ---------- 65. pastas como árvore (5.1)
def pasta(x, y, nome, c=Y, f="#fffbea", w=96):
    return f'<path d="M{x} {y + 6} q0 -6 6 -6 h22 l7 7 h{w - 41} q6 0 6 6 v21 q0 6 -6 6 h-{w - 12} q-6 0 -6 -6 z" fill="{f}" stroke="{c}" stroke-width="2.5" stroke-linejoin="round"/>' + t(x + w / 2, y + 28, nome, K, 15, "middle")
s = traco("M250 48 V66 M122 84 V66 H378 V84 M378 124 V142 M320 160 V142 H436 V160", "#9aa3b2", 2.2)
s += pasta(202, 8, "home (~)") + pasta(74, 84, "fotos") + pasta(330, 84, "projeto", G, "#d9f5e0") + pasta(272, 160, "dados") + pasta(388, 160, "graficos")
s += f'<path d="M440 92 q0 -9 9 -9 q9 0 9 9 q0 7 -9 16 q-9 -9 -9 -16 z" fill="{R}"/><circle cx="449" cy="92" r="3.2" fill="#fff"/>' + t(464, 98, "você está aqui", R, 14)
s += traco("M346 80 C340 58 326 40 306 32 M316 30 l-11 1 6 10", B) + t(348, 50, "cd ..", B, 17)
s += traco("M332 110 C292 116 284 134 290 152 M283 144 l8 9 6 -11", P) + t(212, 140, "cd dados", P, 17)
files["arvore-pastas"] = svg("0 0 560 210", 480, s)

# ---------- 66. > e >> (5.1)
def folha(x, y, linhas, c=K):
    o = ret(x, y, 112, 92, c, "#fff", 5, 2.5) + "".join(f'<circle cx="{x + 9}" cy="{y + 16 + k * 20}" r="2.5" fill="none" stroke="#9aa3b2" stroke-width="1.5"/>' for k in range(4))
    for k, (a, cor) in enumerate(linhas):
        o += traco(f"M{x + 18} {y + 27 + k * 22} h84", "#dfe5ee", 1.5) + t(x + 22, y + 23 + k * 22, a, cor, 15)
    return o
s = ""
for x, op, c, nota, depois in ((0, "&gt;", R, "apaga e escreve", (("fim", R),)), (268, "&gt;&gt;", G, "escreve embaixo", (("leite 5", K), ("pão 8", K), ("fim", G)))):
    s += t(x + 126, 18, f'echo "fim" {op} vendas.txt', c, 17, "middle")
    s += folha(x + 4, 30, (("leite 5", K), ("pão 8", K))) + flecha(x + 120, 76, x + 136, c) + folha(x + 142, 30, depois, c)
    s += t(x + 198, 142, nota, c, 15, "middle") + t(x + 60, 142, "antes", "#8b94a3", 14, "middle")
files["seta-arquivo"] = svg("0 0 526 152", 490, s)

# ---------- 67. pipe como linha de montagem (5.1)
s = traco("M6 118 H514", K, 3) + "".join(f'<circle cx="{x}" cy="127" r="7" fill="none" stroke="{K}" stroke-width="2.2"/>' for x in range(24, 514, 59))
for x, nome, oq, c, n in ((56, "cat texto.txt", "solta tudo", B, 6), (224, 'grep "python"', "só com python", P, 4), (392, "head -3", "só as 3 primeiras", G, 3)):
    s += ret(x - 42, 34, 104, 56, c, "#f4f8ff", 10, 2.5) + t(x + 10, 58, nome, c, 15, "middle") + t(x + 10, 78, oq, K, 13, "middle")
    s += traco(f"M{x - 4} 92 v8 h28 v-8", c, 2.5)
    for k in range(n):
        s += f'<rect x="{x + 70}" y="{112 - k * 8}" width="38" height="5" rx="2" fill="{c}"/>'
    s += t(x + 89, 160, f"{n} linhas", c, 14, "middle")
for x in (149, 317):
    s += t(x, 30, "|", R, 24, "middle")
files["pipe-montagem"] = svg("0 0 520 170", 480, s)

# ---------- 68. caixas de ferramentas (5.2)
def caixaf(x, nome, c, f, libs):
    o = traco(f"M{x + 70} 46 v-12 q0 -8 8 -8 h54 q8 0 8 8 v12", K, 4) + ret(x, 46, 210, 92, c, f, 10, 3) + traco(f"M{x} 72 h210", c, 2.5) + ret(x + 95, 39, 20, 13, K, "#fff", 3, 2)
    o += t(x + 12, 64, nome, c, 15) + t(x + 198, 64, ".venv", "#6b7585", 14, "end")
    for k, (l, v, nova) in enumerate(libs):
        o += ret(x + 10 + k * 98, 88, 92, 40, R if nova else c, "#fff", 6, 2) + t(x + 56 + k * 98, 105, l, K, 14, "middle") + t(x + 56 + k * 98, 122, v, R if nova else K, 14, "middle")
    return o
s = caixaf(10, "projeto_vendas", B, "#eef4ff", (("pandas", "1.5", 0), ("streamlit", "1.12", 0))) + caixaf(290, "projeto_coortes", G, "#f0fdf4", (("pandas", "3.0 (novo)", 1), ("seaborn", "0.13", 0)))
s += t(115, 160, "continua funcionando", B, 15, "middle") + t(395, 160, "atualizou só aqui", R, 15, "middle")
files["caixas-venv"] = svg("0 0 510 170", 470, s)

for name, content in files.items():
    (OUT / f"{name}.svg").write_text(content, encoding="utf-8")
print(", ".join(sorted(files)))
