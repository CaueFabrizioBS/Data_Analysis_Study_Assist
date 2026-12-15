"""Roda os dois lados de cada quadro ```lado e confere se dão o mesmo resultado.
Uso: python build/testar_lado.py   (SQL roda no sqlite; dados pequenos, inventados)"""
import contextlib, io, math, os, re, sqlite3, sys, tempfile
from pathlib import Path

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
N = np.nan


def dados():
    df = pd.DataFrame({
        "platform": ["3DS", "DS", "GB", "GBA", "PSP", "Wii", "Wii", "NES", "SNES", None],
        "genre": ["pop", "Sports", "rock", "pop", "Sports", "Sports", "pop", N, "rock", "pop"],
        "total play": [200, 10, 300, N, 180, 181, 5, 500, N, 90.0],
        "na_sales": [1, 2, 3, N, 5, 6, 7, 8, 9, 1.0], "eu_sales": [2, 2, 1, 4, 5, 1, 7, 0, 9, 1.0],
        "jp_sales": [0, 1, 3, 4, 5, 6, 2, 8, 9, 1.0], "valor": [5, 1, 9, 3, 12, 7, 8, 2, 4, 6],
        "InvoiceDate": pd.date_range("2009-06-01", periods=10, freq="200D")})
    orders = pd.DataFrame({"customer_id": [1, 2, 1, 3, 2], "order_date": pd.to_datetime(
        ["2011-03-01", "2011-01-05", "2011-02-01", "2011-04-01", "2011-06-01"])})
    ad = pd.DataFrame({"device_type": ["desktop", "mobile", "desktop", "mobile", "desktop"], "time": [10, N, 20, 4, N]})
    celestial = pd.DataFrame([[1, 2, 3]], columns=["Celestial bodies ", "MIN", " Max Dist"])
    tennis = pd.DataFrame({"name": ["Roger Federer", "Roger Federerr", "Roger Fedrer", "Rafael Nadal"]})
    return dict(pd=pd, np=np, df=df, tennis=tennis, orders=orders, analytics_data=ad, celestial=celestial, name="Maggie", age=23,
                film_genres=['scifi', 'drama', 'thriller', 'comedy', 'action'],
                movies_duration=[142, 175], financial_info={'American Express': 93.23, 'Boeing': 178.44, 'Nike': 97.99},
                comb=math.comb, factorial=math.factorial)


def py(codigo, extra):
    g = {**dados(), **extra}
    linhas = codigo.rstrip().split("\n")
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        for corte in range(len(linhas)):          # a última expressão é o resultado
            try:
                expr = compile("\n".join(linhas[corte:]), "x", "eval")
                exec("\n".join(linhas[:corte]), g)
                g["_r"] = eval(expr, g)
                break
            except SyntaxError:
                continue
        else:
            exec(codigo, g)
    if "_r" in g and g["_r"] is not None:
        return g["_r"]
    alvo = re.findall(r"^(total|texto)\b", codigo, flags=re.M)
    if alvo or "texto" in g:
        return g.get("texto", g.get("total"))
    return [saida.getvalue(), g["df"], g["orders"], g["analytics_data"], g["celestial"], g["tennis"]]


def sql(q):
    con = sqlite3.connect(":memory:")
    pd.DataFrame({"name": list("abcdef"), "author": ["Stephen King", "X", "X", "Y", "Stephen King", "Z"],
                  "genre": ["Humor", "Fantasy", "Drama", "Humor", None, "Drama"],
                  "publisher_id": [1, None, 3, None, 5, 6]}).to_sql("books", con, index=False)
    return sorted(con.execute(q).fetchall())


def igual(a, b):
    if isinstance(a, list) and len(a) == 6:
        return all(igual(x, y) for x, y in zip(a, b))
    if isinstance(a, pd.DataFrame):      # ordem das colunas não conta (unstack no pandas novo)
        return a.sort_index(axis=1).equals(b.sort_index(axis=1))
    if isinstance(a, pd.Series):
        return a.equals(b) or (a.index.equals(b.index) and a.tolist() == b.tolist())
    if isinstance(a, float):
        return math.isclose(a, b)
    return a == b


def main():
    ruins, total = 0, 0
    with tempfile.TemporaryDirectory() as tmp:
        raiz = Path(__file__).parent.parent / "content"
        blocos = [(f.stem, *m.groups()) for f in sorted(raiz.glob("s*/*.md"))
                  for m in re.finditer(r"```lado \w+\n(.*?)\n(.*?)\n===", f.read_text(encoding="utf-8"), flags=re.S)]
        volta = os.getcwd()
        os.chdir(tmp)
        Path("my_file.txt").write_text("oi\n")
        for cap, titulo, cod in blocos:
            a, b = cod.split("\n---\n")
            total += 1
            try:
                if a.startswith("SELECT"):
                    ok = igual(sql(a), sql(b))
                else:
                    extra = [{"year": y} for y in (1989, 1990, 1999, 2000)] if "year <=" in a else [
                        {"genre": g} for g in ("drama", "crime", "terror", "pop")] if "genre in [" in a else [{}]
                    ok = all(igual(py(a, e), py(b, e)) for e in extra)
            except Exception as e:
                ok = f"erro: {e!r}"
            ruins += ok is not True
            print("ok  " if ok is True else f"RUIM {ok}", cap, "·", titulo)
        os.chdir(volta)
    print(f"{total} quadros, {ruins} com problema")
    return ruins


if __name__ == "__main__":
    sys.exit(bool(main()))
