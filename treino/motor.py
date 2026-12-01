"""Peças comuns do treino: progresso, sorteio, montagem do arquivo e conferência."""
import json
import math
import random
import textwrap
from datetime import date, timedelta
from pathlib import Path

from exercicios import EXERCICIOS

AQUI = Path(__file__).parent
HOJE_DIR = AQUI / "hoje"
PROGRESSO = AQUI / "progresso.json"
POR_ID = {e["id"]: e for e in EXERCICIOS}


# ---------- progresso ----------

def carregar() -> dict:
    if PROGRESSO.exists():
        return json.loads(PROGRESSO.read_text(encoding="utf-8"))
    return {"atual": None, "feitos": {}, "dias": []}


def salvar(p: dict):
    PROGRESSO.write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")


def sequencia(dias: list[str]) -> int:
    """Dias seguidos de treino. Sábado e domingo sem treino não quebram a sequência."""
    feitos = {date.fromisoformat(d) for d in dias}
    d = date.today()
    if d not in feitos:
        d -= timedelta(days=1)
    n = 0
    while True:
        if d in feitos:
            n += 1
        elif d.weekday() < 5:
            break
        d -= timedelta(days=1)
        if n == 0 and (date.today() - d).days > 7:
            break
    return n


# ---------- sorteio ----------

def sortear(p: dict, cap: str | None = None) -> dict:
    lista = [e for e in EXERCICIOS if not cap or e["cap"] == cap or e["cap"].startswith(cap + ".")]
    if not lista:
        raise SystemExit(f"não achei exercício do capítulo {cap}. Veja a lista com: python treino/novo.py --lista")
    feitos = p["feitos"]
    # 1º: os que você errou e ainda não acertou; 2º: os nunca feitos; 3º: os feitos há mais tempo
    errados = [e for e in lista if e["id"] in feitos and not feitos[e["id"]].get("ok")]
    novos = [e for e in lista if e["id"] not in feitos]
    if errados and random.random() < 0.4:
        return random.choice(errados)
    if novos:
        return random.choice(novos)
    if errados:
        return random.choice(errados)
    return min(lista, key=lambda e: feitos[e["id"]].get("ok", ""))


# ---------- arquivo do dia ----------

def caminho(ex: dict) -> Path:
    return HOJE_DIR / f"{ex['id']}.py"


def montar(ex: dict) -> Path:
    HOJE_DIR.mkdir(exist_ok=True)
    enunciado = "\n".join(
        "# " + linha if linha else "#"
        for par in textwrap.dedent(ex["enunciado"]).strip().split("\n")
        for linha in (textwrap.wrap(par, 76) or [""])
    )
    texto = (
        f"# Treino {ex['id']} · capítulo {ex['cap']} do guia · {ex['titulo']}\n"
        f"#\n{enunciado}\n#\n"
        f"# Quando terminar, salve e rode no terminal:  python treino/checar.py\n"
        f"# Travou?  python treino/checar.py --dica   ·   Desistiu?  python treino/checar.py --solucao\n\n"
        f"{textwrap.dedent(ex['dados']).strip()}\n\n"
        f"# ---------- seu código daqui para baixo ----------\n\n"
        f"{textwrap.dedent(ex['molde']).strip()}\n"
    )
    arq = caminho(ex)
    if not arq.exists():
        arq.write_text(texto, encoding="utf-8")
    return arq


# ---------- conferência ----------

def rodar(codigo: str, nome: str) -> dict:
    ns = {"__name__": "__treino__"}
    exec(compile(codigo, nome, "exec"), ns)
    return ns


def comparar(seu, certo) -> str | None:
    """None se bate; senão, uma frase curta dizendo o que está diferente."""
    import numpy as np
    import pandas as pd

    if isinstance(certo, (pd.DataFrame, pd.Series)):
        if not isinstance(seu, type(certo)):
            return f"era para ser um {type(certo).__name__}, veio {type(seu).__name__}"
        if isinstance(certo, pd.DataFrame) and sorted(map(str, seu.columns)) != sorted(map(str, certo.columns)):
            return f"colunas diferentes: você tem {list(seu.columns)}, o esperado é {list(certo.columns)}"
        if len(seu) != len(certo):
            return f"tamanho diferente: você tem {len(seu)} linhas, o esperado é {len(certo)}"
        if isinstance(certo, pd.DataFrame):
            seu = seu[certo.columns]
        teste = pd.testing.assert_frame_equal if isinstance(certo, pd.DataFrame) else pd.testing.assert_series_equal
        opcoes = dict(check_dtype=False, check_names=False, check_exact=False, rtol=1e-3, check_index_type=False)
        try:
            teste(seu, certo, **opcoes)
            return None
        except AssertionError:
            pass
        try:  # o índice pode estar diferente sem que a resposta esteja errada
            teste(seu.reset_index(drop=True), certo.reset_index(drop=True), **opcoes)
            return None
        except AssertionError:
            pass
        return "os valores não batem com o esperado"
    if isinstance(certo, (float, np.floating)) and not isinstance(certo, bool):
        try:
            return None if math.isclose(float(seu), float(certo), rel_tol=1e-3, abs_tol=1e-9) else f"deu {seu}, o esperado é {round(float(certo), 4)}"
        except (TypeError, ValueError):
            return f"era para ser um número, veio {type(seu).__name__}"
    if isinstance(certo, (list, tuple)) and isinstance(seu, (list, tuple)) and len(seu) == len(certo):
        for a, b in zip(seu, certo):
            if comparar(a, b):
                return f"deu {list(seu)}, o esperado é {list(certo)}"
        return None
    try:
        igual = bool(seu == certo)
    except Exception:
        igual = False
    return None if igual else f"deu {seu!r}, o esperado é {certo!r}"
