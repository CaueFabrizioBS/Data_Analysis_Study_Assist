"""Banco de exercícios do treino.

Cada exercício:
  id, cap (capítulo do guia), titulo
  enunciado  o que fazer (vai como comentário no topo do arquivo)
  dados      código que já vem pronto no arquivo (os dados do exercício)
  molde      onde ele começa a escrever (as variáveis que serão conferidas)
  solucao    uma solução certa; o checar roda dados + solucao para saber o esperado
  checa      expressões avaliadas no código dele e na solução; precisam dar igual
  dica       uma frase que empurra sem entregar

Para acrescentar um capítulo novo, é só pôr mais itens na lista.
"""

EXERCICIOS = [
    # ---------------- Sprint 1: Python básico ----------------
    dict(
        id="py01", cap="1.2", titulo="Conta do pedido",
        enunciado="""
            A Ana comprou `qtd` brigadeiros a `preco` reais cada e tem um cupom de
            `desconto` (0.10 = 10%). Calcule o total a pagar e guarde em `total`.
        """,
        dados="""
            preco = 4.5
            qtd = 12
            desconto = 0.10
        """,
        molde="total = None",
        solucao="total = preco * qtd * (1 - desconto)",
        checa=["total"],
        dica="Primeiro o valor cheio (preço vezes quantidade); depois tire a parte do desconto: multiplicar por (1 - desconto) faz isso de uma vez.",
    ),
    dict(
        id="py02", cap="1.3", titulo="Limpando um e-mail",
        enunciado="""
            O cadastro chegou bagunçado: espaços sobrando e letras maiúsculas.
            Deixe o e-mail sem espaços nas pontas e todo em minúsculas, em `email_limpo`.
        """,
        dados='email = "   Ana.Souza@Gmail.COM  "',
        molde="email_limpo = None",
        solucao="email_limpo = email.strip().lower()",
        checa=["email_limpo"],
        dica="Dois métodos de string, um atrás do outro: um tira os espaços das pontas, o outro deixa minúsculo.",
    ),
    dict(
        id="py03", cap="1.3", titulo="Separar e juntar",
        enunciado="""
            Os sabores vieram numa string separada por vírgula. Transforme em lista
            (`sabores`) e depois junte de novo usando " | " como separador, em `vitrine`.
            Resultado esperado: "brigadeiro | beijinho | cajuzinho".
        """,
        dados='texto = "brigadeiro,beijinho,cajuzinho"',
        molde="""
            sabores = None
            vitrine = None
        """,
        solucao="""
            sabores = texto.split(",")
            vitrine = " | ".join(sabores)
        """,
        checa=["sabores", "vitrine"],
        dica="split quebra a string numa lista; join é chamado no separador: \" | \".join(lista).",
    ),
    dict(
        id="py04", cap="1.4", titulo="Top 3 vendas",
        enunciado="""
            Guarde em `top3` as três maiores vendas do dia, da maior para a menor.
            Não altere a lista `vendas` original.
        """,
        dados="vendas = [32, 18, 57, 44, 9, 61, 25]",
        molde="top3 = None",
        solucao="top3 = sorted(vendas, reverse=True)[:3]",
        checa=["top3", "vendas"],
        dica="sorted devolve uma lista nova (sort mexe na original). Depois é só fatiar os 3 primeiros.",
    ),
    dict(
        id="py05", cap="1.5", titulo="Contando com for",
        enunciado="""
            Use um for para contar quantos nomes da lista têm mais de 5 letras.
            Guarde a contagem em `longos`.
        """,
        dados='nomes = ["Ana", "Roberto", "Lia", "Fernanda", "Caio", "Beatriz"]',
        molde="""
            longos = 0
            for nome in nomes:
                pass  # troque o pass pelo seu código
        """,
        solucao="""
            longos = 0
            for nome in nomes:
                if len(nome) > 5:
                    longos += 1
        """,
        checa=["longos"],
        dica="Dentro do for, um if com len(nome) > 5; se for verdade, some 1 no contador.",
    ),
    dict(
        id="py06", cap="1.6", titulo="Aprovado ou não",
        enunciado="""
            Para cada nota, coloque na lista `situacao`: "aprovado" se for 7 ou mais,
            "recuperação" se for 5 ou mais (e menos que 7), e "reprovado" no resto.
        """,
        dados="notas = [8.5, 6.0, 4.9, 7.0, 5.0]",
        molde="situacao = []",
        solucao="""
            situacao = []
            for n in notas:
                if n >= 7:
                    situacao.append("aprovado")
                elif n >= 5:
                    situacao.append("recuperação")
                else:
                    situacao.append("reprovado")
        """,
        checa=["situacao"],
        dica="if / elif / else, testando do maior para o menor: quem passa no primeiro if nem chega no elif.",
    ),
    # ---------------- Sprint 2: dicionários, funções, pandas ----------------
    dict(
        id="py07", cap="2.2", titulo="Contando sabores com dicionário",
        enunciado="""
            Monte um dicionário `contagem` com quantas vezes cada sabor aparece em
            `pedidos`, usando um for e o método get. Ex.: {"brigadeiro": 3, ...}
        """,
        dados='pedidos = ["brigadeiro", "beijinho", "brigadeiro", "cajuzinho", "brigadeiro", "beijinho"]',
        molde="contagem = {}",
        solucao="""
            contagem = {}
            for s in pedidos:
                contagem[s] = contagem.get(s, 0) + 1
        """,
        checa=["contagem"],
        dica="contagem.get(sabor, 0) devolve o valor atual ou 0 se o sabor ainda não existe. Some 1 e guarde de volta.",
    ),
    dict(
        id="py08", cap="2.2", titulo="Maior estoque",
        enunciado="""
            Percorra o dicionário `estoque` com .items() e descubra qual sabor tem
            mais unidades. Guarde o nome em `campeao` e o total de unidades de
            todos os sabores em `total`.
        """,
        dados='estoque = {"brigadeiro": 120, "beijinho": 80, "cajuzinho": 45, "olho de sogra": 130}',
        molde="""
            campeao = None
            total = 0
        """,
        solucao="""
            campeao, maior, total = None, -1, 0
            for sabor, qtd in estoque.items():
                total += qtd
                if qtd > maior:
                    campeao, maior = sabor, qtd
        """,
        checa=["campeao", "total"],
        dica="Guarde o maior valor visto até agora numa variável; a cada item, se qtd for maior, troque o campeão.",
    ),
    dict(
        id="py09", cap="2.3", titulo="Função com valor padrão",
        enunciado="""
            Escreva a função `preco_final(preco, cupom=0)` que devolve (return) o preço
            com o desconto do cupom (0.2 = 20%), arredondado para 2 casas com round.
            Sem cupom, devolve o próprio preço.
        """,
        dados="",
        molde="""
            def preco_final(preco, cupom=0):
                pass
        """,
        solucao="""
            def preco_final(preco, cupom=0):
                return round(preco * (1 - cupom), 2)
        """,
        checa=["preco_final(50)", "preco_final(50, 0.2)", "preco_final(19.9, 0.15)"],
        dica="Lembre do return: só print não devolve nada (a função daria None).",
    ),
    dict(
        id="pd01", cap="2.4", titulo="Primeiros passos no pandas",
        enunciado="""
            Com a tabela `df`, guarde em `media` a média da coluna valor e em
            `n_pedidos` o número de linhas da tabela.
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({
                "cliente": ["Ana", "Bia", "Caio", "Duda", "Edu"],
                "valor": [32.0, 18.5, 57.0, 44.0, 23.5],
            })
        """,
        molde="""
            media = None
            n_pedidos = None
        """,
        solucao="""
            media = df["valor"].mean()
            n_pedidos = len(df)
        """,
        checa=["media", "n_pedidos"],
        dica="df['coluna'] pega a coluna; .mean() faz a média. Para linhas: len(df) ou df.shape[0].",
    ),
    dict(
        id="pd02", cap="2.5", titulo="Arrumando nomes de colunas",
        enunciado="""
            Os nomes das colunas vieram feios. Deixe todos em minúsculas, sem espaços
            nas pontas e com _ no lugar do espaço do meio. Resultado:
            ["cliente", "valor_total", "bairro"]. Altere o próprio `df`.
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({" Cliente": ["Ana"], "VALOR TOTAL": [32.0], "Bairro ": ["Centro"]})
        """,
        molde="# altere df aqui",
        solucao="""
            df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
        """,
        checa=["list(df.columns)"],
        dica="Monte uma lista nova com um for sobre df.columns (strip, lower, replace) e atribua a df.columns. Também dá com rename.",
    ),
    # ---------------- Sprint 3: pré-processamento ----------------
    dict(
        id="pd03", cap="3.1", titulo="Quanto sai de cada sabor",
        enunciado="""
            Guarde em `por_sabor` quantos pedidos cada sabor teve (uma Series,
            do mais pedido para o menos pedido).
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({"sabor": ["brigadeiro", "beijinho", "brigadeiro", "cajuzinho",
                                         "brigadeiro", "beijinho", "olho de sogra"]})
        """,
        molde="por_sabor = None",
        solucao='por_sabor = df["sabor"].value_counts()',
        checa=["por_sabor"],
        dica="Existe um método que conta cada valor de uma coluna e já ordena do maior para o menor.",
    ),
    dict(
        id="pd04", cap="3.2", titulo="Valores ausentes",
        enunciado="""
            1) Guarde em `n_nulos` quantos valores ausentes tem a coluna valor.
            2) Preencha os ausentes da coluna bairro com "desconhecido" (no próprio df).
        """,
        dados="""
            import pandas as pd
            import numpy as np
            df = pd.DataFrame({
                "bairro": ["Centro", None, "Lapa", None, "Centro"],
                "valor": [32.0, np.nan, 18.0, 40.0, np.nan],
            })
        """,
        molde="n_nulos = None",
        solucao="""
            n_nulos = df["valor"].isna().sum()
            df["bairro"] = df["bairro"].fillna("desconhecido")
        """,
        checa=["n_nulos", "df['bairro'].tolist()"],
        dica="isna() marca True onde falta; somar os True conta quantos. Para preencher: fillna, e guarde de volta na coluna.",
    ),
    dict(
        id="pd05", cap="3.2", titulo="Linhas repetidas",
        enunciado="""
            O sistema gravou alguns pedidos duas vezes. Guarde em `n_dup` quantas linhas
            são duplicatas e em `limpo` a tabela sem elas, com o índice refeito (0, 1, 2...).
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({
                "pedido": [101, 102, 102, 103, 104, 104, 104],
                "valor": [32.0, 18.0, 18.0, 57.0, 44.0, 44.0, 44.0],
            })
        """,
        molde="""
            n_dup = None
            limpo = None
        """,
        solucao="""
            n_dup = df.duplicated().sum()
            limpo = df.drop_duplicates().reset_index(drop=True)
        """,
        checa=["n_dup", "limpo", "list(limpo.index)"],
        dica="duplicated() marca as repetidas (a primeira aparição não conta). drop_duplicates() tira; reset_index(drop=True) refaz o índice.",
    ),
    dict(
        id="pd06", cap="3.3", titulo="Filtro com duas condições",
        enunciado="""
            Guarde em `filtro` só os pedidos do bairro Centro com valor de 30 ou mais.
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({
                "bairro": ["Centro", "Lapa", "Centro", "Centro", "Lapa"],
                "valor": [32.0, 45.0, 18.0, 30.0, 12.0],
            })
        """,
        molde="filtro = None",
        solucao='filtro = df[(df["bairro"] == "Centro") & (df["valor"] >= 30)]',
        checa=["filtro"],
        dica="Cada condição entre parênteses, ligadas por & (e). Ou use df.query(\"bairro == 'Centro' and valor >= 30\").",
    ),
    dict(
        id="pd07", cap="3.3", titulo="isin",
        enunciado="""
            Conte quantos pedidos são de brigadeiro OU beijinho, usando isin.
            Guarde em `n`.
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({"sabor": ["brigadeiro", "cajuzinho", "beijinho", "brigadeiro",
                                         "olho de sogra", "beijinho", "cajuzinho"]})
        """,
        molde="n = None",
        solucao='n = df["sabor"].isin(["brigadeiro", "beijinho"]).sum()',
        checa=["n"],
        dica="isin recebe uma lista e devolve True/False para cada linha. Somar os True conta.",
    ),
    dict(
        id="pd08", cap="3.5", titulo="Texto que vira número",
        enunciado="""
            A coluna valor veio como texto no formato "R$ 12,50". Transforme em número
            decimal (12.5) na própria coluna e guarde a soma em `soma`.
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({"valor": ["R$ 12,50", "R$ 8,00", "R$ 31,90", "R$ 4,75"]})
        """,
        molde="soma = None",
        solucao="""
            df["valor"] = (df["valor"].str.replace("R$ ", "", regex=False)
                                      .str.replace(",", ".", regex=False)
                                      .astype(float))
            soma = df["valor"].sum()
        """,
        checa=["df['valor'].tolist()", "soma"],
        dica="Duas trocas com .str.replace (tira o 'R$ ' e troca vírgula por ponto) e depois astype(float) ou pd.to_numeric.",
    ),
    dict(
        id="pd09", cap="3.5", titulo="Datas",
        enunciado="""
            Converta a coluna data para datetime (formato dia/mês/ano) e crie a
            coluna mes com o número do mês.
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({"data": ["05/01/2026", "17/02/2026", "28/02/2026", "03/03/2026"]})
        """,
        molde="# altere df aqui",
        solucao="""
            df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
            df["mes"] = df["data"].dt.month
        """,
        checa=["df['mes'].tolist()", "str(df['data'].dtype).startswith('datetime64')"],
        dica="pd.to_datetime com format='%d/%m/%Y'; depois o acessor .dt tem .month.",
    ),
    dict(
        id="pd10", cap="3.5", titulo="Fuso horário",
        enunciado="""
            Os horários estão em UTC mas vieram sem fuso. Diga que são UTC, converta
            para "America/Sao_Paulo" e guarde em `horas` a lista das horas locais.
        """,
        dados="""
            import pandas as pd
            s = pd.Series(pd.to_datetime(["2026-03-02 13:00", "2026-03-02 02:30", "2026-03-03 23:15"]))
        """,
        molde="horas = None",
        solucao="""
            local = s.dt.tz_localize("UTC").dt.tz_convert("America/Sao_Paulo")
            horas = local.dt.hour.tolist()
        """,
        checa=["horas"],
        dica="tz_localize só carimba o fuso (não muda a hora); tz_convert é que muda. Chamar convert direto numa data sem fuso dá erro.",
    ),
    dict(
        id="pd11", cap="3.6", titulo="Coluna nova com apply",
        enunciado="""
            Crie a coluna ticket (valor ÷ itens) e a coluna faixa usando uma função sua
            com apply: "baixo" se ticket < 5, "médio" se < 10, senão "alto".
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({"valor": [20.0, 90.0, 36.0, 12.0], "itens": [5, 6, 4, 4]})
        """,
        molde="""
            def faixa(t):
                pass
        """,
        solucao="""
            df["ticket"] = df["valor"] / df["itens"]
            def faixa(t):
                if t < 5:
                    return "baixo"
                if t < 10:
                    return "médio"
                return "alto"
            df["faixa"] = df["ticket"].apply(faixa)
        """,
        checa=["df['ticket'].tolist()", "df['faixa'].tolist()"],
        dica="Divisão de colunas é direta (df['a'] / df['b']). Para a faixa: df['ticket'].apply(faixa), sem os parênteses depois de faixa.",
    ),
    dict(
        id="pd12", cap="3.7", titulo="groupby",
        enunciado="""
            Guarde em `vendas` o total de valor por sabor, do maior para o menor
            (uma Series com o sabor no índice).
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({
                "sabor": ["brigadeiro", "beijinho", "brigadeiro", "cajuzinho", "beijinho", "brigadeiro"],
                "valor": [10.0, 8.0, 12.0, 30.0, 9.0, 6.0],
            })
        """,
        molde="vendas = None",
        solucao='vendas = df.groupby("sabor")["valor"].sum().sort_values(ascending=False)',
        checa=["vendas", "list(vendas.index)"],
        dica="groupby('sabor'), escolhe a coluna valor, .sum() e depois sort_values(ascending=False).",
    ),
    dict(
        id="pd13", cap="3.7", titulo="pivot_table",
        enunciado="""
            Monte `tabela`: uma linha por bairro, uma coluna por mês, com a soma de valor.
        """,
        dados="""
            import pandas as pd
            df = pd.DataFrame({
                "bairro": ["Centro", "Lapa", "Centro", "Lapa", "Centro"],
                "mes": [1, 1, 2, 2, 2],
                "valor": [10.0, 20.0, 15.0, 5.0, 25.0],
            })
        """,
        molde="tabela = None",
        solucao='tabela = df.pivot_table(index="bairro", columns="mes", values="valor", aggfunc="sum")',
        checa=["tabela.loc['Centro'].tolist()", "tabela.loc['Lapa'].tolist()"],
        dica="pivot_table(index=..., columns=..., values=..., aggfunc='sum').",
    ),
    dict(
        id="pd14", cap="3.7", titulo="merge",
        enunciado="""
            Junte `pedidos` com `clientes` pela coluna id_cliente, mantendo TODOS os
            pedidos (mesmo de quem não tem cadastro). Guarde em `junto` e conte em
            `sem_cadastro` quantos pedidos ficaram sem nome.
        """,
        dados="""
            import pandas as pd
            pedidos = pd.DataFrame({"pedido": [1, 2, 3, 4, 5], "id_cliente": [10, 11, 10, 12, 13]})
            clientes = pd.DataFrame({"id_cliente": [10, 11, 12], "nome": ["Ana", "Bia", "Caio"]})
        """,
        molde="""
            junto = None
            sem_cadastro = None
        """,
        solucao="""
            junto = pedidos.merge(clientes, on="id_cliente", how="left")
            sem_cadastro = junto["nome"].isna().sum()
        """,
        checa=["len(junto)", "sem_cadastro"],
        dica="how='left' mantém todas as linhas da tabela da esquerda; quem não acha par fica com NaN no nome.",
    ),
    # ---------------- Sprint 4: estatística ----------------
    dict(
        id="st01", cap="4.1", titulo="Média, mediana e dispersão",
        enunciado="""
            Para os tempos de entrega (minutos), calcule `media`, `mediana`,
            `variancia` (np.var, do jeito padrão) e `desvio` (np.std).
        """,
        dados="""
            import numpy as np
            tempos = [32, 25, 41, 28, 90, 30, 35]
        """,
        molde="""
            media = None
            mediana = None
            variancia = None
            desvio = None
        """,
        solucao="""
            media = np.mean(tempos)
            mediana = np.median(tempos)
            variancia = np.var(tempos)
            desvio = np.std(tempos)
        """,
        checa=["media", "mediana", "variancia", "desvio"],
        dica="Tudo existe no numpy: np.mean, np.median, np.var, np.std. Repare como o 90 puxa a média e não a mediana.",
    ),
    dict(
        id="st02", cap="4.2", titulo="Distribuição normal",
        enunciado="""
            O gasto por pedido segue uma normal com média 25 e desvio 5. Guarde em
            `p_menos_30` a chance de um pedido custar menos de 30 e em `p_mais_40`
            a chance de custar mais de 40.
        """,
        dados="from scipy import stats as st",
        molde="""
            p_menos_30 = None
            p_mais_40 = None
        """,
        solucao="""
            dist = st.norm(25, 5)
            p_menos_30 = dist.cdf(30)
            p_mais_40 = 1 - dist.cdf(40)
        """,
        checa=["p_menos_30", "p_mais_40"],
        dica="st.norm(média, desvio).cdf(x) dá a chance de ser MENOR que x. Para maior: 1 menos isso.",
    ),
    dict(
        id="st03", cap="4.3", titulo="Teste t de duas amostras",
        enunciado="""
            As lojas A e B têm o mesmo ticket médio? Rode o teste t para amostras
            independentes, guarde o p-valor em `p_valor` e em `rejeita` se a hipótese
            nula é rejeitada com alpha = 0.05 (True/False).
        """,
        dados="""
            from scipy import stats as st
            loja_a = [32, 28, 35, 30, 41, 29, 33, 38, 27, 31]
            loja_b = [36, 39, 34, 42, 40, 37, 45, 38, 35, 41]
            alpha = 0.05
        """,
        molde="""
            p_valor = None
            rejeita = None
        """,
        solucao="""
            p_valor = st.ttest_ind(loja_a, loja_b).pvalue
            rejeita = bool(p_valor < alpha)
        """,
        checa=["p_valor", "bool(rejeita)"],
        dica="st.ttest_ind(a, b) devolve um resultado com .pvalue. p-valor menor que alpha: rejeita a nula.",
    ),
    # ---------------- Sprint 5 e 6: Python intermediário ----------------
    dict(
        id="py10", cap="5.4", titulo="try / except",
        enunciado="""
            Converta cada item de `brutos` para float. Os que não forem número
            (dá ValueError) devem ser pulados. Guarde os números em `numeros` e
            quantos foram pulados em `pulados`.
        """,
        dados='brutos = ["12.5", "abc", "7", "", "3.25", "dez"]',
        molde="""
            numeros = []
            pulados = 0
        """,
        solucao="""
            numeros, pulados = [], 0
            for b in brutos:
                try:
                    numeros.append(float(b))
                except ValueError:
                    pulados += 1
        """,
        checa=["numeros", "pulados"],
        dica="Dentro do for: try com o float(b); no except ValueError, some 1 em pulados.",
    ),
    dict(
        id="py11", cap="6.2", titulo="Dicionário aninhado",
        enunciado="""
            Cada loja tem um dicionário de vendas por sabor. Monte `total_loja`:
            um dicionário com o total vendido de cada loja. Ex.: {"Centro": 70, ...}
        """,
        dados="""
            vendas = {
                "Centro": {"brigadeiro": 40, "beijinho": 30},
                "Lapa": {"brigadeiro": 25, "cajuzinho": 15, "beijinho": 10},
            }
        """,
        molde="total_loja = {}",
        solucao="""
            total_loja = {}
            for loja, sabores in vendas.items():
                total_loja[loja] = sum(sabores.values())
        """,
        checa=["total_loja"],
        dica="for loja, sabores in vendas.items(): cada `sabores` é outro dicionário; sum(sabores.values()) soma.",
    ),
    # ---------------- Sprint 7: web e SQL ----------------
    dict(
        id="web01", cap="7.1", titulo="JSON",
        enunciado="""
            A API devolveu o texto JSON abaixo. Transforme em objeto Python e guarde em
            `total` a soma do campo valor de todos os pedidos.
        """,
        dados="""
            import json
            resposta = '{"loja": "Centro", "pedidos": [{"id": 1, "valor": 32.5}, {"id": 2, "valor": 18.0}, {"id": 3, "valor": 44.25}]}'
        """,
        molde="total = None",
        solucao="""
            dados = json.loads(resposta)
            total = sum(p["valor"] for p in dados["pedidos"])
        """,
        checa=["total"],
        dica="json.loads transforma o texto em dicionário. Os pedidos são uma lista de dicionários: percorra e some.",
    ),
    dict(
        id="web02", cap="7.1", titulo="Expressão regular",
        enunciado="""
            Tire do texto todos os preços no formato R$ 00,00 com re.findall. Guarde
            em `precos` a lista de strings só com os números (ex.: "12,50").
        """,
        dados="""
            import re
            texto = "Brigadeiro R$ 4,50, caixa com 6 por R$ 25,00 e o bolo inteiro por R$ 89,90."
        """,
        molde="precos = None",
        solucao=r'precos = re.findall(r"R\$ (\d+,\d{2})", texto)',
        checa=["precos"],
        dica=r"O $ é especial em regex, então escape: R\$. Os parênteses marcam a parte que o findall devolve: (\d+,\d{2}).",
    ),
    dict(
        id="sql01", cap="7.2", titulo="SQL: GROUP BY e HAVING",
        enunciado="""
            Escreva em `consulta` um SQL que traga cada sabor e o total vendido (coluna
            total), só dos sabores com total acima de 20, do maior para o menor.
            (Aqui roda no SQLite, mas esse SQL é igual ao do PostgreSQL do curso.)
        """,
        dados="""
            import sqlite3
            import pandas as pd
            con = sqlite3.connect(":memory:")
            pd.DataFrame({
                "sabor": ["brigadeiro", "beijinho", "brigadeiro", "cajuzinho", "beijinho", "brigadeiro"],
                "valor": [10.0, 8.0, 12.0, 30.0, 9.0, 6.0],
            }).to_sql("pedidos", con, index=False)
        """,
        molde='''
            consulta = """
            SELECT ...
            """
            resultado = pd.read_sql(consulta, con)
            print(resultado)
        ''',
        solucao='''
            consulta = """
            SELECT sabor, SUM(valor) AS total
            FROM pedidos
            GROUP BY sabor
            HAVING SUM(valor) > 20
            ORDER BY total DESC
            """
            resultado = pd.read_sql(consulta, con)
        ''',
        checa=["resultado['sabor'].tolist()", "resultado['total'].tolist()"],
        dica="Filtro de linha vai no WHERE; filtro de grupo (depois do SUM) vai no HAVING. ORDER BY total DESC no fim.",
    ),
    dict(
        id="sql02", cap="7.4", titulo="SQL: LEFT JOIN",
        enunciado="""
            Escreva em `consulta` um SQL que traga o nome dos clientes que NUNCA
            fizeram pedido, em ordem alfabética.
        """,
        dados="""
            import sqlite3
            import pandas as pd
            con = sqlite3.connect(":memory:")
            pd.DataFrame({"id": [1, 2, 3, 4], "nome": ["Ana", "Bia", "Caio", "Duda"]}).to_sql("clientes", con, index=False)
            pd.DataFrame({"pedido": [10, 11, 12], "cliente_id": [1, 3, 1]}).to_sql("pedidos", con, index=False)
        """,
        molde='''
            consulta = """
            SELECT ...
            """
            resultado = pd.read_sql(consulta, con)
            print(resultado)
        ''',
        solucao='''
            consulta = """
            SELECT c.nome
            FROM clientes AS c
            LEFT JOIN pedidos AS p ON p.cliente_id = c.id
            WHERE p.pedido IS NULL
            ORDER BY c.nome
            """
            resultado = pd.read_sql(consulta, con)
        ''',
        checa=["resultado['nome'].tolist()"],
        dica="LEFT JOIN mantém todos os clientes; quem não tem pedido fica com NULL nas colunas de pedidos. Filtre isso no WHERE.",
    ),
    # ---------------- Sprint 8: métricas de negócio ----------------
    dict(
        id="bz01", cap="8.1", titulo="Funil",
        enunciado="""
            O log tem uma linha por evento. Guarde em `usuarios` quantos usuários
            ÚNICOS chegaram em cada etapa, na ordem do funil (visita, carrinho, compra),
            e em `conversao` a parcela que passou da etapa anterior para cada uma
            (a primeira fica NaN).
        """,
        dados="""
            import pandas as pd
            log = pd.DataFrame({
                "uid": [1, 1, 1, 2, 2, 3, 4, 4, 4, 4, 5],
                "etapa": ["visita", "carrinho", "compra", "visita", "carrinho", "visita",
                          "visita", "visita", "carrinho", "compra", "visita"],
            })
            ordem = ["visita", "carrinho", "compra"]
        """,
        molde="""
            usuarios = None
            conversao = None
        """,
        solucao="""
            usuarios = log.groupby("etapa")["uid"].nunique().reindex(ordem)
            conversao = usuarios / usuarios.shift()
        """,
        checa=["usuarios.tolist()", "conversao.tolist()[1:]"],
        dica="groupby('etapa')['uid'].nunique() conta pessoas, não eventos. reindex(ordem) põe na ordem do funil; shift() puxa a etapa anterior.",
    ),
    dict(
        id="bz02", cap="8.2", titulo="Coorte de cada cliente",
        enunciado="""
            Crie a coluna coorte com o mês do PRIMEIRO pedido de cada cliente (pode ser
            só o número do mês), em todas as linhas dele. Use groupby + transform.
        """,
        dados="""
            import pandas as pd
            pedidos = pd.DataFrame({
                "cliente": ["Ana", "Bia", "Ana", "Caio", "Bia", "Ana"],
                "data": pd.to_datetime(["2026-01-10", "2026-02-03", "2026-02-15",
                                        "2026-02-20", "2026-03-01", "2026-03-09"]),
            })
            pedidos["mes"] = pedidos["data"].dt.month
        """,
        molde="# crie pedidos['coorte'] aqui",
        solucao='pedidos["coorte"] = pedidos.groupby("cliente")["mes"].transform("min")',
        checa=["pedidos['coorte'].tolist()"],
        dica="transform('min') calcula o mínimo de cada grupo e devolve um valor por LINHA, do tamanho da tabela.",
    ),
    dict(
        id="bz03", cap="8.3", titulo="LTV e CAC",
        enunciado="""
            Uma coorte de 4 clientes custou 200 reais de marketing. A tabela tem a
            receita de cada mês da coorte; a margem é 40%. Calcule `cac` (custo por
            cliente), `ltv` (lucro bruto total ÷ clientes) e `romi` (ltv ÷ cac − 1).
        """,
        dados="""
            import pandas as pd
            receita = pd.Series([180.0, 120.0, 90.0, 60.0])   # mês 0, 1, 2, 3
            clientes = 4
            marketing = 200.0
            margem = 0.4
        """,
        molde="""
            cac = None
            ltv = None
            romi = None
        """,
        solucao="""
            cac = marketing / clientes
            ltv = (receita * margem).sum() / clientes
            romi = ltv / cac - 1
        """,
        checa=["cac", "ltv", "romi"],
        dica="LTV usa lucro bruto (receita × margem), não a receita. ROMI negativo quer dizer que o cliente ainda não pagou o que custou.",
    ),
    dict(
        id="bz04", cap="8.4", titulo="DAU, WAU e sticky factor",
        enunciado="""
            Calcule `dau` (média de usuários únicos por dia), `wau` (média de usuários
            únicos por semana; use .dt.isocalendar().week) e `sticky` (dau ÷ wau).
        """,
        dados="""
            import pandas as pd
            sessoes = pd.DataFrame({
                "uid": [1, 2, 1, 3, 1, 2, 4, 1, 3, 4, 2, 1],
                "data": pd.to_datetime(["2026-03-02", "2026-03-02", "2026-03-03", "2026-03-03",
                                        "2026-03-04", "2026-03-05", "2026-03-05", "2026-03-09",
                                        "2026-03-09", "2026-03-10", "2026-03-11", "2026-03-12"]),
            })
        """,
        molde="""
            dau = None
            wau = None
            sticky = None
        """,
        solucao="""
            sessoes["semana"] = sessoes["data"].dt.isocalendar().week
            dau = sessoes.groupby("data")["uid"].nunique().mean()
            wau = sessoes.groupby("semana")["uid"].nunique().mean()
            sticky = dau / wau
        """,
        checa=["dau", "wau", "sticky"],
        dica="Primeiro conte usuários únicos por período (groupby + nunique), depois tire a média desses números.",
    ),
    # ---------------- Sprint 9: decisões de negócio ----------------
    dict(
        id="bz05", cap="9.2", titulo="Teste A/B no pandas",
        enunciado="""
            Some visitantes e pedidos por grupo (sem a data), em `por_grupo` com a
            coluna group de volta como coluna. Crie nela a coluna conversao (pedidos ÷
            visitantes, arredondada em 4 casas com round, continuando NÚMERO) e guarde
            em `relativa` quanto B converteu a mais que A, em % (razão − 1) × 100,
            usando essa coluna conversao.
        """,
        dados="""
            import pandas as pd
            data = pd.DataFrame({
                "date": ["01/03", "02/03", "01/03", "02/03"],
                "group": ["A", "A", "B", "B"],
                "visitors": [500, 520, 510, 490],
                "orders": [10, 11, 14, 13],
            })
        """,
        molde="""
            por_grupo = None
            relativa = None
        """,
        solucao="""
            por_grupo = (data.drop(["date"], axis=1)
                             .groupby("group", as_index=False)
                             .agg({"visitors": "sum", "orders": "sum"}))
            por_grupo["conversao"] = (por_grupo["orders"] / por_grupo["visitors"]).round(4)
            conv = por_grupo.set_index("group")["conversao"]
            relativa = (conv["B"] / conv["A"] - 1) * 100
        """,
        checa=["por_grupo['conversao'].tolist()", "relativa"],
        dica="drop da data, groupby('group', as_index=False) com agg de soma. Para a relativa, pegue a conversão de B e de A e faça (B / A − 1) × 100.",
    ),
]
