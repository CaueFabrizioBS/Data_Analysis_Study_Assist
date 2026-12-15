# Guia de Estudos DA (texto dos capítulos)


# ===== 1.1-profissao-e-jupyter =====

---
sprint: 1
sprint_title: Fundamentos de Python
cap: "1.1"
title: A profissão e o Jupyter Notebook
fontes: ["11 Conheça sua nova profissão"]
---

## O que faz um analista de dados :lupa:

O analista pega dados brutos e transforma em algo que outra pessoa entende e usa para decidir. Num projeto, o caminho costuma ser este:

1. **Coletar e entender os requisitos do cliente.** Quem é o cliente e o que ele espera receber.
2. **Coletar dados relevantes.** Achar as fontes e padronizar tudo para dar para analisar junto.
3. **Analisar.** Aplicar os métodos que respondem à pergunta do cliente.

```desenho caminho-analista
Da pilha de notas fiscais até a decisão: o dono da loja não quer a planilha, quer saber em que dia reforçar a equipe.
```

```fluxo
Coleta de requisitos → Combinação de dados → Preparação dos dados → Análise
```

## Jupyter Notebook :notebook:

É um documento interativo onde código, texto e gráficos ficam juntos. É a ferramenta padrão para explorar um conjunto de dados e apresentar os insights.

| Célula de código | Célula de markdown |
|---|---|
| Executa Python (`2 + 2` mostra `4`) | Formata texto (`# Meu primeiro projeto` vira título) |

> [!def] Os dois modos de uma célula
> - **Modo comando** (barra azul ao lado): você mexe na célula como um todo. Copia, apaga, move, executa.
> - **Modo edição** (barra verde): você está escrevendo dentro da célula.
>
> `Esc` leva ao modo comando e `Enter` volta para a edição. As cores são do Jupyter clássico; no JupyterLab e no VS Code elas mudam.

Cada célula executada ganha um número na ordem em que rodou: `In [1]`, `In [2]`... Se o número pular ou estiver fora de ordem, você rodou células em outra sequência, e isso pode mudar o resultado.

> [!teste] Teste rápido
> 1. O dono de uma loja pede "um relatório de vendas". Qual é o primeiro passo?
>
> 2. Suas células mostram `In [3]`, `In [1]`, `In [2]`, de cima para baixo. O que aconteceu?
>
> *Respostas: 1) Entender o pedido: o que ele quer decidir com o relatório? Só depois vem a busca dos dados. 2) A célula de cima rodou por último. Para conferir se tudo funciona na ordem, reinicie e rode todas (Restart & Run All).*


# ===== 1.2-variaveis-tipos-aritmetica =====

---
sprint: 1
sprint_title: Fundamentos de Python
cap: "1.2"
title: Variáveis, tipos de dados e operações aritméticas
fontes: ["12 Variáveis, tipos de dados e Operações Aritméticas"]
---

## Variáveis :caixa:

Uma variável é um nome que guarda um valor. Em vez de digitar `3.14159265358979` toda hora, você guarda em `pi` e usa o nome. Menos chance de erro de digitação e código mais limpo.

```python
pi = 3.14159265358979
print(pi + 1)        # 4.14159265358979
```

O valor pode mudar (por isso "variável"), e uma variável pode receber o valor de outra:

```python
person = 'Maxwell'
person = 'Max'       # sobrescreve
print(person)        # Max

first_variable = 'Max'
second_variable = first_variable
print(second_variable)   # Max
```

> [!regra] Regras para nomes
> - Começa com letra ou `_` (nunca com número).
> - Só letras, números e `_`. Sem espaço, sem hífen.
> - Python diferencia maiúscula de minúscula: `pd`, `Pd` e `_pd` são três variáveis diferentes.

## print() é uma função

O que vai dentro dos parênteses é o **argumento**. Texto vai entre aspas (simples ou duplas), número não. Para imprimir várias coisas de uma vez, separe por vírgula: o `print` coloca um espaço entre elas.

```python
emperor = 'Romulus Augustulus'
reign_start = 475
print(emperor, reign_start)    # Romulus Augustulus 475
```

## Tipos de dados

| Tipo | Nome no Python | Exemplos |
|---|---|---|
| Inteiro | `int` | `11`, `1107` |
| Ponto flutuante (decimal) | `float` | `3.14`, `0.539` |
| Texto | `str` | `'python'`, `"best"` |
| Booleano | `bool` | `True`, `False` |

O mesmo operador `+` faz coisas diferentes conforme o tipo:

```python
print('Chinese' + 'English')   # ChineseEnglish  (concatena)
print(0.017 + 0.539)           # 0.556
print(1107 + 1121)             # 2228
print(True + False)            # 1   (True vale 1, False vale 0)
```

> [!erro] Misturar texto com número dá erro
> `'Chinês é falado por ' + 1107` gera `TypeError: can only concatenate str (not "int") to str`.
> Saídas: `print('Chinês é falado por', 1107)` com vírgula, ou converter: `'... ' + str(1107)`.

## Conversão de tipos

- `int(x)` transforma em inteiro (corta as casas decimais, não arredonda).
- `float(x)` transforma em decimal.
- `str(x)` transforma em texto. Útil para CEP, telefone, códigos que não são para fazer conta.
- `type(x)` mostra o tipo atual.

```python
en_sites = int(10000000 * 0.539)   # 5390000  <class 'int'>

ch_total_speakers = '1107'            # é texto
ch_total_speakers = int(ch_total_speakers) + 10   # 1117. Como texto, essa soma daria erro

zipcode = str(90210)                  # <class 'str'>
float('Olá, mundo!')                  # ValueError: só converte texto que parece número
```

> [!erro] Erro comum: trocar int() e float()
> O nome da função diz **para onde** o valor vai: `int()` converte para inteiro e `float()` converte para decimal. `int(3.9)` dá `3`; `float(3)` dá `3.0`.

## Operações aritméticas

| Operação | Símbolo | Exemplo |
|---|---|---|
| Soma / subtração | `+` `-` | `5 - 2 = 3` |
| Multiplicação | `*` | `5 * 2 = 10` |
| Divisão | `/` | `5 / 2 = 2.5` |
| Divisão inteira | `//` | `5 // 2 = 2`, `11.8 // 3 = 3.0` |
| Módulo (resto da divisão) | `%` | `14 % 3 = 2` |
| Potência | `**` | `3 ** 2 = 9` |

> [!regra] Ordem das operações: PEMDAS
> **P**arênteses → **E**xpoentes (`**`) → **M**ultiplicação e **D**ivisão (incluindo `//` e `%`) → **A**dição e **S**ubtração.
> Operações do mesmo nível vão da esquerda para a direita.

> [!erro] Erro comum: achar que % é potência
> O E de PEMDAS é de **expoentes**, e em Python o expoente é `**`. O `%` é o módulo (o resto) e fica no nível da multiplicação e da divisão.

```desenho modulo-ovos
14 ovos em caixas de 3: o // conta as caixas cheias (4) e o % conta os ovos que sobraram (2).
```

> [!dica] Lendo o módulo
> `14 % 3`: o maior múltiplo de 3 que cabe em 14 é 12 (3 × 4). Sobra 14 − 12 = **2**.
> `7 % 4`: cabe 4 uma vez, sobra **3**. `10 % 2` sobra **0** (divisão exata, é assim que se testa se um número é par).

## Porcentagem e "parcela" :moeda:

Porcentagem é `parte / todo * 100`. Leia o enunciado com calma:

- "Qual a **parcela** de falantes nativos no total?" → divisão: `64.8 / 67.8 = 0.956` (95,6% são nativos).
- "Do total, quantos **não** são nativos?" → subtração: `67.8 - 64.8 = 3.0` milhões.

## Mensagens de erro :alerta:

| Erro | Causa típica |
|---|---|
| `SyntaxError` | Sintaxe errada, como parêntese ou aspa sem fechar: `print('Oi'` |
| `ZeroDivisionError` | Divisão por zero: `777 / 0` |
| `TypeError` | Operação com tipo errado: `'um dois' + 5` |
| `NameError` | Usou uma variável que ainda não foi criada |
| `ValueError` | Tipo certo, valor impossível: `float('Olá')` |

## try / except

Faz o código seguir em frente quando algo dá erro, em vez de parar tudo.

```python
try:
    print(777 / 0)                  # tenta isso
except ZeroDivisionError:
    print('Não é possível dividir por zero!')   # se der ESSE erro, faz isso
print('Seguimos adiante!')
```

> [!erro] Erro comum: except sem dizer qual erro
> Escreva o nome do erro que você espera. Um `except:` sozinho pega **qualquer** erro, até um nome de variável digitado errado, e mostra a mensagem de divisão por zero. Você procura o problema no lugar errado.

> [!teste] Teste rápido
> 1. Você tem 50 fotos e cada página do álbum leva 8. Quantas páginas enchem, e quantas fotos sobram?
>
> 2. O que `'10' + '5'` mostra? E `int('10') + int('5')`?
>
> *Respostas: 1) `50 // 8` dá 6 páginas cheias e `50 % 8` dá 2 fotos sobrando. 2) `'105'`, porque texto com texto só gruda. Convertendo antes, dá `15`.*


# ===== 1.3-strings =====

---
sprint: 1
sprint_title: Fundamentos de Python
cap: "1.3"
title: Strings
fontes: ["13 Strings"]
---

## Criando strings :aspas:

String é texto entre aspas. Se o texto tem aspa simples dentro, envolva com aspas duplas: `"quero um copo d'água"`.

## Caracteres de escape

A barra invertida `\` dá um significado especial ao caractere seguinte:

| Escape | Faz o quê |
|---|---|
| `\'` ou `\"` | Aspa literal, sem fechar a string: `'copo d\'água'` |
| `\n` | Quebra de linha |
| `\t` | Tabulação |

```python
print("O filme favorito do Pedro é:\t\to último que ele assistiu\n:D")
```

Para texto de várias linhas, use três aspas: `'''...'''` ou `"""..."""`.

## len()

Conta os caracteres de uma string: letras, espaços, pontuação e escapes (`\n` conta como 1). As aspas que delimitam a string não contam.

## Índices

Cada caractere tem uma posição, começando do **0**. De trás para frente, começa do **-1**.

```desenho indices
cada caractere tem um número, do 0 para a frente e do -1 para trás
```

```text
 P  A  R  A  L  E  L  O     A  O     C  H  Ã  O
 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
-16                                        ... -1
```

- `word[9]` → `'A'`
- `word[-12]` → `'L'`
- O último caractere é `word[-1]` ou `word[len(word) - 1]`. O primeiro é `word[0]` ou `word[-len(word)]`.

> [!erro] Erro comum: contar a partir do 1
> `word[6]` é a **7ª** letra. Para pegar a 6ª, use `word[5]`: a posição é sempre um número a menos.

## Fatias (slices)

`texto[início:fim]` pega do índice `início` até o `fim`, **sem incluir o fim**.

```desenho fatia-tesoura
A tesoura corta antes do 4 e antes do 9. Por isso a vírgula, que está na posição 9, fica de fora.
```

```python
city = 'São Paulo, Brasil'
print(city[4:9])     # Paulo  (índices 4, 5, 6, 7, 8)
print(city[-6:50])   # Brasil (fim maior que o tamanho só vai até o final)
print(city[:3])      # São    (início vazio = do começo)
```

## Strings formatadas

**f-string**: um `f` antes das aspas e as variáveis entre chaves.

```python
name, age, height = 'Maggie', 23, 157
print(f'{name} tem {age} anos e {height} cm de altura')
```

```lado prefira
f-string :: somar pedaços com +
print(f'{name} tem {age} anos')
---
print(name + ' tem ' + str(age) + ' anos')
===
**Por quê:** a f-string converte o número sozinha. No `+`, esquecer o `str()` ou um espaço quebra a frase.
```

**.format()**: chaves vazias preenchidas na ordem, ou chaves com nome:

```python
'{} tem {} anos'.format(name, age)
'{n} tem {a} anos'.format(a=age, n=name)   # pelo nome, a ordem não importa
```

## Métodos de string

| Método | Faz o quê | Exemplo |
|---|---|---|
| `.upper()` / `.lower()` | Tudo maiúsculo / minúsculo | `'Han Solo'.lower()` → `'han solo'` |
| `.replace(a, b)` | Troca todo trecho `a` por `b`, mesmo no meio de palavra | `'óelo'.replace('óelo', 'óleo')` |
| `.strip()` | Tira espaços das pontas | `'  data  '.strip()` → `'data'` |
| `.split(sep)` | Quebra a string em lista (padrão: espaço) | `'a#b'.split('#')` → `['a', 'b']` |
| `sep.join(lista)` | Junta a lista numa string | `' '.join(['Meu', 'filme'])` → `'Meu filme'` |

> [!dica] Métodos não alteram a string original
> `message.upper()` devolve uma string nova. Para guardar, atribua: `message = message.upper()`.

> [!teste] Teste rápido
> 1. Em `'2024-03-15'`, qual fatia pega o mês?
>
> 2. Depois de `nome = ' Ana '` e `nome.strip()`, quanto vale `len(nome)`?
>
> *Respostas: 1) `[5:7]`, que traz `'03'`: as posições 5 e 6. 2) Continua 5. O `strip` devolveu uma string nova que ninguém guardou. O certo é `nome = nome.strip()`, e aí dá 3.*


# ===== 1.4-listas =====

---
sprint: 1
sprint_title: Fundamentos de Python
cap: "1.4"
title: Listas
fontes: ["14 Listas"]
---

## O básico :lista:

Lista é uma coleção ordenada entre colchetes. Pode misturar tipos e até ter listas dentro.

```python
favorite_films = ['The Graduate', 'Reservoir Dogs', 'Fear and Loathing in Las Vegas']
len(favorite_films)    # 3  (conta itens, não caracteres)

my_list = ['<3', 77, 3.89, True, False, ['sub', 'list', 0.2]]
len(my_list)           # 6  (a sublista conta como 1 item)
```

## Índices e fatias

Funcionam igual às strings, só que cada posição é um item.

```python
movie_info = ['Fight Club', 1999, ['thriller', 'drama', 'crime'], 139, 8.644]
movie_info[1:4]    # [1999, ['thriller', 'drama', 'crime'], 139]  (fatia de lista é lista)
```

## Modificando listas

| Método | Faz o quê |
|---|---|
| `.append(x)` | Coloca **um** item no fim |
| `.extend([x, y])` | Coloca **vários** itens no fim |
| `.insert(i, x)` | Coloca um item na posição `i` |
| `.pop()` | Remove e devolve o último item |
| `.pop(i)` | Remove e devolve o item da posição `i` |

```python
movies = ['Matrix', 'Matrix 2', 'Matrix 3']
popped_value = movies.pop(1)
print(popped_value)   # Matrix 2
print(movies)         # ['Matrix', 'Matrix 3']
```

```desenho append-extend
append guarda a sacola fechada: a lista fica com 2 itens. extend tira as compras da sacola: a lista fica com 3.
```

> [!erro] append com lista cria sublista
> `lista.append(['a', 'b'])` adiciona **uma** sublista. Para adicionar `'a'` e `'b'` como itens soltos, use `extend`.

```lado prefira
extend :: vários append
movies = ['Matrix']
movies.extend(['Matrix 2', 'Matrix 3'])
print(movies)
---
movies = ['Matrix']
movies.append('Matrix 2')
movies.append('Matrix 3')
print(movies)
===
**Por quê:** uma linha só, e os itens novos podem vir de uma lista pronta. Para colocar **um** item, o `append` é o certo.
```

## Ordenando

| | `lista.sort()` | `sorted(lista)` |
|---|---|---|
| O que é | Método | Função |
| Altera a original? | Sim | Não, devolve uma lista nova |
| Retorno | `None` | A lista ordenada |

```desenho sort-sorted
sort arruma a própria estante. sorted deixa a estante como está e monta outra, já arrumada.
```

Os dois aceitam `reverse=True` para ordem decrescente.

> [!erro] Armadilha clássica
> `nova = years.sort()` deixa `nova` valendo `None`. Use `nova = sorted(years)`.

> [!dica] E numa tabela do pandas?
> Lá o método se chama **`sort_values`**: `df.sort_values('year')` ordena a tabela pela coluna `year`. Ele age como o `sorted`: devolve uma tabela nova e não mexe na original. Os detalhes estão no [3.1](#c3-1).

Strings são ordenadas pela tabela de caracteres: espaço e a maior parte da pontuação, depois números, depois maiúsculas (A→Z), depois minúsculas (a→z). Por isso `'banana'` vem depois de `'Zebra'`.

## Listas aninhadas (tabelas) :buraco:

Uma lista de listas funciona como tabela: cada sublista é uma linha. Esta tabela volta nos próximos capítulos:

```python
#    coluna 0                      coluna 1        coluna 2
movies_info = [
    ['The Shawshank Redemption',   'USA',          1994],    # linha 0
    ['The Return of the King',     'New Zealand',  2003],    # linha 1
    ['The Godfather',              'USA',          1972],    # linha 2
    ['Good Will Hunting',          'USA',          1997],    # linha 3
]
```

```python
movies_info[0]       # primeira linha: ['The Shawshank Redemption', 'USA', 1994]
movies_info[0][2]    # linha 0, coluna 2  → 1994
movies_info[-1][0]   # última linha, coluna 0 → 'Good Will Hunting'
```

> [!regra] Primeiro a linha, depois a coluna
> `tabela[linha][coluna]`

## Atribuição composta

Atalhos para atualizar uma variável usando o próprio valor dela:

| Atalho | Equivale a |
|---|---|
| `x += 5` | `x = x + 5` |
| `x -= 5` | `x = x - 5` |
| `x *= 5` | `x = x * 5` |
| `x /= 5` | `x = x / 5` |

## sum, max, min

```python
movies_duration = [142, 175, 152, 195, 201, 154, 178, 139, 133, 126]
sum(movies_duration)   # 1595
max(movies_duration)   # 201
min(movies_duration)   # 126
```

> [!teste] Teste rápido
> 1. Em `movies_info`, como pegar o país do segundo filme?
>
> 2. `notas = [7, 9]` e depois `notas.append([8, 10])`. Quanto vale `len(notas)`?
>
> *Respostas: 1) `movies_info[1][1]`: linha 1, coluna 1, que dá `'New Zealand'`. 2) 3. O `append` colocou a lista inteira como um item só; com `extend` daria 4.*


# ===== 1.5-ciclos =====

---
sprint: 1
sprint_title: Fundamentos de Python
cap: "1.5"
title: Ciclos (for e while)
fontes: ["15 Ciclos"]
---

## for :ciclo:

Repete um bloco de código para cada item de uma lista (ou caractere de uma string). Em vez de cinco `print(film_genres[0])`, `print(film_genres[1])`..., você escreve:

```python
film_genres = ['scifi', 'drama', 'thriller', 'comedy', 'action']
for value in film_genres:
    print(value)
```

```desenho for-esteira
o for pega um item de cada vez, como uma esteira
```

```text
for  element  in  your_list:
     ↑ variável do ciclo  ↑ o que vamos percorrer
    print(element)   ← indentação de 4 espaços: o que roda a cada volta
```

- O nome da variável do ciclo é livre.
- Não esqueça os dois pontos `:` no fim da linha do `for`.
- Tudo que está indentado embaixo roda a cada item.
- Numa string, o `for` passa por cada caractere, um por vez.

```python
for n in [42, 51, 12]:
    print(n + 5)             # 47, 56, 17

for item in ['calça', 'rua']:
    print(item + ' azul')    # calça azul, rua azul
```

```lado prefira
direto no item :: pelo índice
for value in film_genres:
    print(value)
---
for i in range(len(film_genres)):
    print(film_genres[i])
===
**Por quê:** sem índice, não tem como errar a posição. O `range(len(...))` gera os números 0, 1, 2, 3, 4; use só quando você precisa saber a **posição** do item.
```

Quando já existe uma função pronta para a conta, o `for` é trabalho a mais:

```lado prefira
sum() :: somar dentro do for
precos = [10, 20, 30]
total = sum(precos)      # 60
---
precos = [10, 20, 30]
total = 0
for p in precos:
    total += p           # 60
===
**Por quê:** uma linha, e não dá para esquecer de zerar o `total`. Vale também para `max()`, `min()` e `len()`. Use o `for` quando a conta tem uma regra sua, como somar só alguns.
```

## for em tabela (lista aninhada)

Cada volta do ciclo recebe uma **linha** inteira da tabela de filmes do [1.4](#c1-4) (título, país, ano). Escolha a coluna pelo índice:

```python
for row in movies_info:
    print(row[0])      # só os títulos
# The Shawshank Redemption
# The Return of the King
# The Godfather
# Good Will Hunting
```

> [!erro] Erro comum: inverter linha e coluna
> Em `tabela[linha][coluna]`, a **linha** vem primeiro. Dentro do `for` a linha já está na mão (`row`), então só falta dizer a coluna: `row[0]`.

## while :relogio:

Repete **enquanto** uma condição for verdadeira. Usado quando você não sabe quantas voltas vão ser.

```desenho while-elevador
o elevador aceita gente enquanto não lota
```

```python
from random import randint      # função que sorteia inteiros

capacity = 400
total_weight = 0
num_people = 0

while total_weight < capacity:
    person_weight = randint(30, 120)
    total_weight += person_weight
    num_people += 1
    print(f'Uma pessoa entra. Carga do elevador: {total_weight}')

print(f'Elevador lotado. {num_people} pessoas já estão no elevador')
```

A condição é checada **antes** de cada volta. Quando `total_weight` chega a 400 ou passa, o ciclo para e o código segue para a linha de baixo.

## for × while

| | `for` | `while` |
|---|---|---|
| Para quando | Acabam os itens | A condição vira `False` |
| Use quando | Tem uma coleção para percorrer | Depende de algo que muda dentro do ciclo |
| Risco | Baixo | Ciclo infinito |

> [!erro] Ciclo infinito
> Acontece quando a condição do `while` nunca vira `False`.
> ```python
> sales = 1000
> while sales > 100:
>     sales += 1      # sales só cresce, nunca fica ≤ 100
> ```
> Sempre confira: alguma coisa dentro do ciclo leva a condição a ficar falsa?

> [!teste] Teste rápido
> 1. O elevador está com 390 kg (limite 400) e a próxima pessoa pesa 80. Ela entra?
>
> 2. Você quer somar as vendas de uma lista com 30 valores. `for`, `while` ou nenhum dos dois?
>
> *Respostas: 1) Entra, e a carga vai a 470. O `while` só confere antes da volta, e 390 ainda é menor que 400. 2) Nenhum: `sum(vendas)` resolve.*


# ===== 1.6-condicionais =====

---
sprint: 1
sprint_title: Fundamentos de Python
cap: "1.6"
title: Instruções condicionais
fontes: ["16 Instruções condicionais"]
---

## Expressões lógicas

Uma expressão lógica dá `True` ou `False`. É ela que decide qual caminho o código segue: SE isso for verdade, ENTÃO faça aquilo.

**Operadores de comparação:** `==` igual, `!=` diferente, `>`, `<`, `>=`, `<=`.

**Operadores lógicos:**

| Operador | Verdadeiro quando | Exemplo |
|---|---|---|
| `and` | As duas condições são verdadeiras | `5 > 2 and 3 < 5` → `True` |
| `or` | Pelo menos uma é verdadeira | `5 > 2 or 3 > 5` → `True` |
| `not` | Inverte o resultado | `not (5 > 2)` → `False` |

> [!erro] = não é ==
> `=` guarda um valor numa variável. `==` pergunta se dois valores são iguais.

## Funções predicado (strings)

Devolvem `True` ou `False`:

- `.islower()`: todas as letras são minúsculas.
- `.isdigit()`: só tem dígitos.
- `.isalpha()`: só tem letras. Espaço ou pontuação já dão `False`.

## if / elif / else :bifurca:

```python
weather = 'sol'

if weather == 'chuva':
    item = 'guarda-chuva'
elif weather == 'sol':
    item = 'chapéu'
elif weather == 'neve':
    item = 'gorro e cachecol'
else:
    item = 'nada'
```

```desenho if-estrada
O carro entra na primeira saída que serve. O else é o fim da estrada, para quem não entrou em nenhuma.
```

- `if` testa a primeira condição.
- `elif` ("senão, se") só é testado se tudo acima deu `False`. Pode ter quantos quiser.
- `else` pega todo o resto. Não leva condição.
- Assim que um bloco é verdadeiro, os de baixo são ignorados.

## in: procurar um pedaço

```python
quote = 'O progresso é impossível sem mudança...'
if 'ogres' in quote:
    print('Onde há progresso, há ogres!')
```

`in` também funciona com listas, e evita repetir a mesma comparação:

```lado prefira
in com lista :: vários == com or
if genre in ['drama', 'crime', 'terror']:
    print('filme pesado')
---
if (genre == 'drama' or genre == 'crime'
        or genre == 'terror'):
    print('filme pesado')
===
**Por quê:** para incluir mais um gênero, basta um item na lista. É a mesma ideia do `isin()` do pandas.
```

> [!erro] Erro comum: or pela metade
> `if genre == 'drama' or 'crime':` é **sempre** verdadeiro. O Python lê duas perguntas: "genre é drama?" e "'crime' é verdadeiro?". Um texto que não está vazio conta como `True`.

## if dentro de for

Classificar cada item de uma lista:

```python
years = [1994, 2003, 1972]
for year in years:
    if 1990 <= year <= 1999:
        print('anos 90')
    elif 2000 <= year <= 2009:
        print('anos 2000')
    else:
        print('Ano não definido')
# anos 90, anos 2000, Ano não definido
```

```lado prefira
comparação encadeada :: com and
if 1990 <= year <= 1999:
    print('anos 90')
---
if year >= 1990 and year <= 1999:
    print('anos 90')
===
**Por quê:** lê como na matemática ("o ano está entre 1990 e 1999") e você escreve `year` uma vez só. No pandas isso não funciona: lá é `&` ou `.between()`.
```

**Corrigir um valor numa tabela:**

```python
movies = [["Schindler's List", 1939], ['Pulp Fiction', 1994]]
for movie in movies:
    if movie[0] == "Schindler's List":   # achou a linha
        movie[1] = 1993                  # corrige outra coluna da mesma linha
print(movies)    # [["Schindler's List", 1993], ['Pulp Fiction', 1994]]
```

**Filtrar uma tabela:** crie uma lista vazia antes do ciclo (a `movies_info` é a tabela do [1.4](#c1-4)).

```python
movies_filtered = []
for movie in movies_info:
    if movie[2] > 1990 and movie[1] == 'USA':
        movies_filtered.append(movie)
# [['The Shawshank Redemption', 'USA', 1994], ['Good Will Hunting', 'USA', 1997]]
```

> [!teste] Teste rápido
> 1. `nota = 9`. O código testa `if nota >= 5: 'passou'` e depois `elif nota >= 9: 'excelente'`. O que sai?
>
> 2. Por que a lista vazia do filtro fica **antes** do `for`?
>
> *Respostas: 1) Sai 'passou': a primeira condição já serve, e o resto é ignorado. Ponha a condição mais exigente primeiro. 2) Dentro do `for` ela seria zerada a cada volta, e no fim sobraria no máximo um filme.*


# ===== 2.2-dicionarios =====

---
sprint: 2
sprint_title: Python para dados e pandas
cap: "2.2"
title: Dicionários
fontes: ["22 Dicionários"]
---

## O que é :chave:

Dicionário guarda pares **chave: valor**. Parece uma lista, só que em vez de buscar pela posição (`lista[0]`), você busca pelo nome (`dic['SU2222']`).

```desenho dicionario
busca pelo nome da chave, não pela posição
```

```python
schedule = {
    'SU2222': '12.06.18 12:30',
    'SU1111': '12.06.18 14:05',
    'SU0777': '12.06.18 17:00',
}
```

- Criado com chaves `{}`.
- Dois pontos separam a chave do valor; vírgula separa os pares.
- O valor pode ser de qualquer tipo (até lista ou outro dicionário). A chave precisa ser imutável: string, número, tupla.
- `len(dic)` conta quantos pares existem.

## Lendo valores

```python
financial_info = {'Coca-Cola': 45.15, 'Nike': 97.99, 'Walmart': 130.68}

financial_info['Coca-Cola']          # 45.15
financial_info['Pepsi']              # KeyError: a chave não existe
financial_info.get('Pepsi')          # None, sem erro
financial_info.get('Pepsi', -1)      # -1  (valor padrão escolhido por você)
```

```lado prefira
.get() com valor padrão :: testar com if
price = financial_info.get('Pepsi', 0)
print(price)
---
if 'Pepsi' in financial_info:
    price = financial_info['Pepsi']
else:
    price = 0
print(price)
===
**Por quê:** o `.get()` procura e já traz o plano B na mesma linha. Se a falta da chave for um **erro** que você precisa perceber, use `financial_info['Pepsi']` e deixe o `KeyError` avisar.
```

## Adicionando, atualizando e removendo

```python
financial_info['Walt Disney'] = 119.34   # cria (ou sobrescreve) a chave

if 'Walt Disney' not in financial_info:  # ou: financial_info.get('Walt Disney') is None
    financial_info['Walt Disney'] = 119.34
else:
    financial_info['Walt Disney'] += 3.2

del financial_info['Nike']                       # apaga
walmart_price = financial_info.pop('Walmart')    # apaga e devolve o valor
```

> [!erro] Erro comum: colchetes no get
> `get` é um método, então leva **parênteses**: `.get('Walt Disney')`. Colchetes são só para buscar direto: `financial_info['Walt Disney']`. Misturar os dois (`.get[...]`) dá `TypeError`.

## Agrupar valores por chave

Caso clássico: percorrer uma lista de clientes e juntar as rendas por área. Cada chave guarda uma **lista** de valores.

```desenho gavetas-area
Cada área é uma gaveta com etiqueta. Chegou um cliente de área nova? Abra uma gaveta. A gaveta já existe? Guarde a renda junto das outras.
```

```python
clients = [
    [32456, 'Jack Wilson', 32, 150000, 'Healthcare'],
    [34591, 'Nina Brown', 45, 250000, 'Telecom'],
    [35120, 'Alex Smith', 38, 193000, 'Healthcare'],
    [36004, 'Dana White', 51, 310000, 'Telecom'],
]

incomes_per_field = {}                 # 1. dicionário vazio
for client in clients:                 # 2. uma linha por vez
    field = client[-1]                 # 3. última coluna: a área
    income = client[-2]                #    penúltima: a renda
    if incomes_per_field.get(field) is None:
        incomes_per_field[field] = [income]       # 4. área nova: cria a lista
    else:
        incomes_per_field[field].append(income)   # 5. área já existe: entra na lista
```

Resultado: `{'Healthcare': [150000, 193000], 'Telecom': [250000, 310000]}`

> [!dica] Pense no dia a dia
> "Quais as frutas favoritas da Maria e do João?" Cada pessoa é uma chave, as frutas são uma lista:
> `{'Maria': ['banana', 'maçã', 'uva'], 'João': ['pera', 'kiwi', 'melão']}`

> [!teste] Teste rápido
> 1. `estoque = {'leite': 3}`. O que dão `estoque['pão']` e `estoque.get('pão', 0)`?
>
> 2. No agrupamento, o que aconteceria sem o `if`, usando só `incomes_per_field[field] = [income]`?
>
> *Respostas: 1) O primeiro dá `KeyError` e o código para; o segundo dá 0. 2) Cada cliente apagaria o anterior da mesma área, e sobraria só a última renda de cada gaveta.*


# ===== 2.3-funcoes =====

---
sprint: 2
sprint_title: Python para dados e pandas
cap: "2.3"
title: Funções
fontes: ["23 Funções"]
---

## Sintaxe

Variável guarda um valor. Função guarda uma **lógica**: você escreve uma vez e reaproveita com valores diferentes.

```python
def omelet(eggs_number):                      # def + nome + (parâmetros) + :
    result = 'A omelete está pronta! Ovos usados: ' + str(eggs_number)
    return result                             # o que a função devolve

def square(x):
    return x ** 2

print(square(5))   # 25
```

```desenho funcao-liquidificador
Os ingredientes entram pelos parâmetros, a receita acontece lá dentro e o copo sai pelo return. Troque os ingredientes e use a mesma máquina.
```

> [!def] Parâmetro × argumento
> **Parâmetro** é o nome na definição (`x` em `def square(x)`). **Argumento** é o valor que você passa na chamada (`5` em `square(5)`).

## Por que usar: tirar repetição :engrenagem:

Sem função, a mesma regra se repete para cada item ("desconto de 10% se a quantidade passar de 5"):

```python
item_total_1 = item_price_1 * item_quantity_1
if item_quantity_1 > 5:
    item_total_1 *= 0.9
# ...e de novo para o item 2, e de novo para o item 3
```

Com função, a regra fica num lugar só e as variáveis viram parâmetros:

```python
def calculate_total_price(price, quantity):
    total = price * quantity
    if quantity > 5:
        total *= 0.9
    return total

calculate_total_price(20.0, 20)   # 360.0
calculate_total_price(30.0, 1)    # 30.0
calculate_total_price(10.0, 6)    # 54.0
```

## Funções de filtragem

O filtro de tabela do Sprint 1 vira uma função reaproveitável:

```python
def filter_by_year(data, min_year):
    filtered_result = []
    for row in data:
        if row[2] > min_year:            # coluna 2 = ano
            filtered_result.append(row)
    return filtered_result

def print_movie_info(data):
    for movie in data:
        print(movie)

print_movie_info(filter_by_year(movies_info, 1995))     # movies_info: tabela do 1.4
# ['The Return of the King', 'New Zealand', 2003]
# ['Good Will Hunting', 'USA', 1997]
```

## Parâmetros com valor padrão e argumentos nomeados

```python
def omelet(cheese, eggs_number=2):    # eggs_number vale 2 se ninguém passar nada
    ...

omelet(True)                          # usa 2 ovos
omelet(eggs_number=3, cheese=True)    # nomeados: a ordem não importa
```

## Variáveis locais e globais

- **Local:** criada dentro da função. Só existe lá dentro.
- **Global:** criada fora de qualquer função. Vale no código todo.
- Se uma local tem o mesmo nome de uma global, dentro da função vale a local. A global continua intacta do lado de fora.

```python
result = 'A omelete está pronta!'          # global

def omelet(cheese, eggs_number=2):
    result = 'Ovos usados: ' + str(eggs_number)   # local, outra variável
    print(result)

omelet(cheese=True, eggs_number=3)   # Ovos usados: 3
print(result)                        # A omelete está pronta!  (a global não mudou)
```

## print × return :alerta:

`print` **mostra** o resultado na tela. `return` **entrega** o resultado para você guardar e usar depois.

```desenho print-return
Com print você vê o bolo na vitrine e sai de mãos vazias. Com return você leva o bolo para casa.
```

```python
def soma_print(a, b):
    print(a + b)

def soma_return(a, b):
    return a + b

x = soma_print(2, 3)      # mostra 5 na tela, mas x vale None
y = soma_return(2, 3)     # não mostra nada, e y vale 5
y * 10                    # 50
x * 10                    # TypeError: não dá para multiplicar None
```

> [!teste] Teste rápido
> 1. `calculate_total_price(10.0, 5)` dá 45 ou 50?
>
> 2. Sua função faz a conta certa e mostra o valor na tela, mas `total = minha_funcao()` deixa `total` valendo `None`. O que falta?
>
> *Respostas: 1) 50. O desconto só vale quando a quantidade **passa** de 5, e 5 não é maior que 5. 2) O `return`. A função só tem `print`.*


# ===== 2.4-pandas =====

---
sprint: 2
sprint_title: Python para dados e pandas
cap: "2.4"
title: Biblioteca pandas
fontes: ["24 Biblioteca Pandas"]
---

## DataFrame :panda:

pandas é a biblioteca para trabalhar com tabelas grandes. A tabela se chama **DataFrame**: linhas com um **índice** (0, 1, 2...) e colunas com nome. Uma coluna sozinha é uma **Series**.

```desenho dataframe
linhas com índice, colunas com nome
```

```python
import pandas as pd       # pd é o apelido (alias) padrão

atlas = [['France', 'Paris'], ['Russia', 'Moscow'], ['China', 'Beijing']]
geography = ['country', 'capital']
world_map = pd.DataFrame(data=atlas, columns=geography)
```

## Lendo arquivos

```python
df = pd.read_csv('/datasets/music_log.csv')     # CSV: valores separados por vírgula
df = pd.read_excel('/datasets/music_log.xlsx')  # Excel
```

No CSV, a primeira linha vira o nome das colunas e cada vírgula separa uma coluna.

## Primeira olhada :lupa:

| Comando | Mostra |
|---|---|
| `df.head()` / `df.head(3)` | Primeiras 5 (ou 3) linhas |
| `df.tail()` | Últimas linhas |
| `df.shape` | `(linhas, colunas)`. `df.shape[0]` = só linhas |
| `df.dtypes` | Tipo de cada coluna |
| `df.columns` | Nomes das colunas |
| `df.info()` | Tudo junto: linhas, colunas, não nulos por coluna, tipos e memória |

Os nomes dos tipos mudam um pouco do Python para o pandas:

| Python | pandas |
|---|---|
| `str` | `object` |
| `int` | `int64` |
| `float` | `float64` |
| `bool` | `bool` |

No pandas 3, a coluna de texto aparece como `str` em vez de `object`. Os exemplos deste guia funcionam igual nos dois.

> [!dica] info() já mostra os ausentes
> Se a coluna tem 67963 linhas e `info()` mostra `65223 non-null` em `genre`, faltam 2740 valores ali.

## Indexação com .loc

`.loc[linha, coluna]` usa o **rótulo** do índice e o **nome** da coluna.

| Quero | `.loc` | Abreviado |
|---|---|---|
| Uma célula | `df.loc[7, 'genre']` | |
| Uma coluna | `df.loc[:, 'genre']` | `df['genre']` |
| Várias colunas | `df.loc[:, ['Artist', 'genre']]` | `df[['Artist', 'genre']]` |
| Colunas em sequência | `df.loc[:, 'user_id':'genre']` | |
| Uma linha | `df.loc[1]` | |
| Da linha 1 até o fim | `df.loc[1:]` | `df[1:]` |
| Até a linha 3 | `df.loc[:3]` (**inclui** a 3) | `df[:3]` (**não inclui** a 3) |
| Linhas 2 a 5 | `df.loc[2:5]` (inclui a 5) | `df[2:5]` (não inclui a 5) |

> [!erro] Fatia com .loc inclui o fim
> Diferente das listas, `.loc[2:5]` traz as linhas 2, 3, 4 **e 5**. A fatia abreviada `df[2:5]` segue a regra das listas e para na 4.

## Filtrando com condição (indexação lógica)

Uma tabela pequena, para dar para conferir de cabeça (`total play` são os segundos que a música tocou):

| | user_id | genre | total play |
|---|---|---|---|
| **0** | A1 | pop | 200 |
| **1** | B2 | rock | 15 |
| **2** | A1 | pop | 100 |
| **3** | C3 | jazz | 240 |
| **4** | B2 | pop | 30 |

`df['genre'] == 'pop'` devolve uma Series de `True`/`False`, uma por linha. Colocando isso dentro de `df[...]`, ficam só as linhas `True`:

```desenho mascara-filtro
A pergunta "é pop?" é feita linha por linha. Quem responde True fica; quem responde False sai. O índice original continua: 0, 2 e 4.
```

```python
df.loc[df.loc[:, 'genre'] == 'pop']   # completo
df.loc[df['genre'] == 'pop']          # misto
df[df['genre'] == 'pop']              # abreviado (o mais usado)
```

Operadores: `==`, `!=`, `<`, `>`, `<=`, `>=`.

## Contar, somar, média

Filtra, escolhe a coluna, aplica o cálculo. Dá para fazer em uma linha:

```python
# tempo médio das músicas pop: (200 + 100 + 30) / 3
df[df['genre'] == 'pop']['total play'].mean()        # 110.0

# quantas músicas tocaram MAIS de 180 segundos
df[df['total play'] > 180]['total play'].count()     # 2

# quanto tempo o usuário A1 passou ouvindo
df[df['user_id'] == 'A1']['total play'].sum()        # 300
```

```fluxo
Filtrar linhas → Escolher a coluna → mean / count / sum
```

Para **contar** quantas linhas passam na condição, dá para pular o filtro:

```lado prefira
somar os True :: filtrar e contar
(df['total play'] > 180).sum()
---
(df[df['total play'] > 180]
   ['total play'].count())
===
**Por quê:** `True` vale 1 e `False` vale 0, então a soma já é a contagem. Filtre quando você precisa das linhas, e não só de quantas são.
```

> [!teste] Teste rápido
> 1. Na tabela de 5 músicas, quais linhas vêm em `df[df['total play'] < 100]`?
>
> 2. `df.loc[1:3]` e `df[1:3]` trazem a mesma coisa?
>
> *Respostas: 1) As linhas 1 (15) e 4 (30). A linha 2 tem exatamente 100, e 100 não é menor que 100. 2) Não. O `.loc` traz 1, 2 e 3; o `df[1:3]` traz só 1 e 2.*


# ===== 2.5-pre-processamento =====

---
sprint: 2
sprint_title: Python para dados e pandas
cap: "2.5"
title: Pré-processamento de dados
fontes: ["25 Pré-processamentos"]
---

## Por que limpar antes de analisar :vassoura:

Pré-processamento é a limpeza: renomear colunas, tratar ausentes, tirar duplicados. A regra é **GIGO** (*garbage in, garbage out*): dado ruim na entrada dá resultado ruim na saída, por melhor que seja a análise.

Os problemas mais comuns:

- **Valores ausentes**, em geral `NaN`.
- **Duplicados**, que inflam contagens e somas.
- **Erros de apresentação**, como um espaço invisível no nome da coluna.

## Renomear colunas

Comece com `df.info()` ou `df.columns`. Em `['Celestial bodies ', 'MIN', 'MAX']` há três problemas: espaço sobrando no fim, padrão misturado (maiúscula e minúscula) e nomes que não dizem nada.

O padrão é **snake_case**: tudo minúsculo, palavras separadas por `_`, sem espaço nem acento.

```python
columns_new = {
    'Celestial bodies ': 'celestial_bodies',
    'MIN': 'min_distance',
    'MAX': 'max_distance',
}
celestial = celestial.rename(columns=columns_new)        # devolve uma cópia
celestial.rename(columns=columns_new, inplace=True)      # altera o próprio df
```

Para muitas colunas, limpe todos os nomes de uma vez:

```lado prefira
.str em todas :: um for
celestial.columns = (
    celestial.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_')
)
---
new_col_names = []
for old_name in celestial.columns:
    name = old_name.strip().lower()
    name = name.replace(' ', '_')
    new_col_names.append(name)
celestial.columns = new_col_names
===
**Por quê:** o `.str` aplica o método em cada nome, sem lista auxiliar. Cada linha é um passo: tira espaço das pontas, deixa minúsculo, troca espaço por `_`. O `for` é o jeito que o curso ensina primeiro.
```

## Valores ausentes :buraco:

O esperado é aparecer como `NaN` (colunas numéricas) ou `None` (colunas `object`). Mas às vezes o ausente vem disfarçado: `0`, `?`, `NN`, `n/a`. Esses o `isna()` não pega.

```python
cholera.isna().sum()    # ausentes por coluna (isna e isnull são a mesma coisa)
```

Duas saídas: **preencher** ou **remover**.

```desenho fillna-dropna
Na mesma tabela, fillna(0) tapa o buraco e mantém as 3 linhas; dropna() joga fora a linha inteira do Brasil.
```

```python
# preencher
cholera['imported_cases'] = cholera['imported_cases'].fillna(0)

# remover linhas que têm ausente em QUALQUER uma dessas colunas
cholera = cholera.dropna(subset=['total_cases', 'deaths', 'case_fatality_rate'])

# remover colunas que têm algum ausente
cholera = cholera.dropna(axis='columns')

# remover colunas ou linhas pelo nome, tendo ausente ou não
cholera = cholera.drop(labels=['notes'], axis='columns')
df.drop(labels=[0, 2, 5], axis='index')
```

| Termo | Faz o quê |
|---|---|
| `inplace=True` | Altera o DataFrame original em vez de devolver uma cópia |
| `fillna(valor)` | Preenche ausentes |
| `dropna()` | Remove linhas (ou colunas) com ausentes |
| `subset=[...]` | Limita o `dropna` a essas colunas |
| `axis` | Linhas: `0`, `'index'` ou `'rows'`. Colunas: `1` ou `'columns'` |
| `labels=[...]` | Quais linhas (índice) ou colunas (nome) o `drop` remove |

> [!erro] Erro comum: achar que dropna tira os zeros
> `dropna(subset=[...])` tira as linhas com valor **ausente (NaN)** em **qualquer** uma dessas colunas. Zero é um valor como outro: fica na tabela.

> [!erro] Erro comum: preencher tudo com 0
> "Não informado" é diferente de "zero casos". No desenho, a média sem o Brasil é (10 + 20) / 2 = **15**. Com o 0 no lugar do buraco, cai para 30 / 3 = **10**. Só use 0 quando a falta quer dizer zero mesmo.

> [!regra] Ordem sugerida
> 1. `fillna` no que dá para preencher.
> 2. `dropna(subset=...)` nas linhas que ficaram sem salvação.
> 3. `drop` ou `dropna(axis='columns')` para colunas inúteis.

## Duplicados explícitos

Linhas idênticas em todas as colunas.

```python
df.duplicated().sum()         # quantas linhas duplicadas
df = df.drop_duplicates().reset_index(drop=True)
```

Depois de apagar linhas, o índice fica com buracos (0, 1, 3, 4...). `reset_index()` renumera, e `drop=True` evita que o índice antigo vire uma coluna nova.

```fluxo
drop_duplicates() → reset_index() → drop=True
```

## Duplicados implícitos

Mesma coisa escrita diferente: `'Roger Federer'`, `'Roger Federerr'`, `'Roger Fedrer'`.

```desenho crachas-federer
Para você é a mesma pessoa; para o pandas são três. O replace troca as grafias erradas pela certa, e os títulos se somam.
```

```python
tennis['name'].unique()     # lista os valores distintos: é aqui que você enxerga o erro
tennis['name'].nunique()    # quantos são
```

Corrija com `replace`:

```lado prefira
replace com a lista :: um replace por vez
tennis['name'] = tennis['name'].replace(
    ['Roger Federerr', 'Roger Fedrer'],
    'Roger Federer')
---
wrong = ['Roger Federerr', 'Roger Fedrer']
for w in wrong:
    tennis['name'] = tennis['name'].replace(
        w, 'Roger Federer')
===
**Por quê:** o `replace` aceita a lista inteira de erros de uma vez, então o `for` sobra.
```

Para reaproveitar em outras colunas e tabelas, o curso põe isso numa função:

```python
def replace_wrong_values(df, column, wrong_values, correct_value):
    df[column] = df[column].replace(wrong_values, correct_value)
    return df

tennis = replace_wrong_values(
    tennis, 'name', ['Roger Federerr', 'Roger Fedrer'], 'Roger Federer')
```

## Agrupamento (groupby) :caixa:

Três passos: **dividir** a tabela por grupos, **aplicar** um cálculo em cada grupo, **combinar** os resultados.

```desenho groupby
dividir, aplicar, combinar
```

```python
exoplanet.groupby('discovered').count()               # quantos por ano
exoplanet.groupby('discovered')['radius'].mean()      # raio médio por ano
```

`groupby` sozinho não mostra nada (só `<DataFrameGroupBy object>`). Precisa de um cálculo depois: `count`, `sum`, `mean`...

> [!dica] O que o Sprint 3 acrescenta
> - `value_counts()` conta quantas vezes cada valor aparece. Bom para achar grafias erradas.
> - `isin()` e `query()` filtram com menos código.
> - `merge()` junta duas tabelas por uma coluna em comum. Começa no [3.1](#c3-1).

> [!teste] Teste rápido
> 1. Uma coluna de idade tem valores `0` e `?`. O `isna().sum()` mostra 0 ausentes. Está tudo certo?
>
> 2. Depois de `df.drop_duplicates()`, o `df` continua com as linhas repetidas. Por quê?
>
> *Respostas: 1) Não. O ausente está disfarçado, e o `isna()` só pega `NaN` e `None`. Olhe os valores com `unique()`. 2) O método devolve uma cópia. Guarde: `df = df.drop_duplicates()`.*


# ===== 3.1-leitura-e-visao-geral =====

---
sprint: 3
sprint_title: Manipulação de dados com pandas
cap: "3.1"
title: Leitura e visão geral dos dados
fontes: ["31 Leitura e visual de dados"]
---

## CSV que não vem no padrão

CSV quer dizer *comma-separated values*, mas o arquivo pode usar outro separador: ponto e vírgula, barra vertical `|`, tabulação (`.tsv`). Lido sem ajuste, tudo cai numa coluna só.

```desenho sep-coluna
O mesmo arquivo lido de dois jeitos. Sem avisar o separador, o pandas procura vírgulas, não acha e deixa tudo grudado.
```

```python
column_names = ['country', 'name', 'capacity_mw', 'latitude',
                'longitude', 'primary_fuel', 'owner']

data = pd.read_csv(
    '/datasets/gpp_modified.csv',
    sep='|',               # o separador do arquivo
    header=None,           # o arquivo não tem linha de cabeçalho
    names=column_names,    # nomes que eu escolho para as colunas
    decimal=',',           # decimal com vírgula (padrão brasileiro)
)
```

| Parâmetro | Para quê |
|---|---|
| `sep=` | Separador das colunas. Padrão: `,` |
| `decimal=` | Separador decimal. Padrão: `.` |
| `header=None` | Avisa que não há cabeçalho. O padrão (`'infer'`) usa a primeira linha como cabeçalho |
| `names=[...]` | Define os nomes das colunas |

> [!erro] Sem header=None, você perde uma linha
> Se o arquivo não tem cabeçalho e você não avisa, a primeira linha de dados vira nome de coluna.

## Excel com várias planilhas

`read_excel` carrega só a primeira planilha. Para outra, use `sheet_name` com o nome ou a posição (0, 1, 2... e `-1` para a última). Os outros parâmetros são os mesmos do `read_csv`.

```python
df_products = pd.read_excel('/datasets/product_reviews.xlsx', sheet_name='products')
df_products.sort_values('id')          # ordena pela coluna id
df_categories = pd.read_excel('/datasets/product_reviews.xlsx', sheet_name=-1)
```

## Primeira olhada :lupa:

```python
data.info()                 # sempre o primeiro comando num DataFrame novo
n_rows, n_cols = data.shape # shape é uma tupla: (34936, 7)
data.sample(5)              # 5 linhas aleatórias
data.sample(5, random_state=1369)   # as mesmas 5 toda vez que rodar
```

> [!def] Tupla
> Parece lista, mas com parênteses e **imutável**: `('uma', 2, 'três')`. Não dá para trocar, adicionar ou remover itens.

> [!dica] Por que sample e não head
> `head()` mostra só o começo do arquivo, que pode ser diferente do resto (dados mais antigos, um único país). `sample()` dá uma visão mais honesta. O `random_state` (qualquer inteiro de 0 a 4.294.967.295) fixa o sorteio para o resultado ser reproduzível.

## describe()

Em colunas numéricas:

| Linha | Significado |
|---|---|
| `count` | Valores não ausentes |
| `mean` | Média |
| `std` | Desvio padrão |
| `min` / `max` | Mínimo / máximo |
| `25%` / `50%` / `75%` | Quartis (o `50%` é a mediana) |

Em colunas de texto (`object`):

| Linha | Significado |
|---|---|
| `count` | Valores não ausentes |
| `unique` | Quantos valores distintos |
| `top` | O valor mais frequente |
| `freq` | Quantas vezes o `top` aparece |

```python
data.describe()                    # só as numéricas
data['country'].describe()         # uma coluna de texto
data.describe(include='object')    # todas as de texto (no pandas 3: include='str')
data.describe(include='all')       # todas (com NaN onde a medida não se aplica)
```

> [!dica] Lendo o describe em 10 segundos
> - **Média longe da mediana (`50%`)?** Tem valor extremo puxando.
> - **`min` ou `max` absurdo?** Idade 0 ou 999 costuma ser erro ou ausente disfarçado.
> - **Quartis:** 25% dos dados ficam abaixo do `25%`, e 25% ficam acima do `75%`. O **desvio padrão** diz o quanto os valores se espalham em volta da média. Com calma no [4.1](#c4-1).

## Ordenando a tabela: sort_values :grafico:

As listas do Python se ordenam com `sort` e `sorted` (capítulo [1.4](#c1-4)). No pandas, tabela e Series se ordenam com **`sort_values`**.

```python
df.sort_values('valor')                       # do menor para o maior
df.sort_values('valor', ascending=False)      # do maior para o menor
df.sort_values(['bairro', 'valor'],           # primeiro pelo bairro (A→Z)...
               ascending=[True, False])       # ...e, em cada bairro, pelo maior valor
df['valor'].sort_values()                     # numa Series: igual, sem nome de coluna
```

> [!erro] sort_values não muda a tabela
> Igual ao `sorted`, ele devolve uma tabela **nova** e a original fica como estava. Sozinho na linha, como em `df_products.sort_values('id')` lá em cima, ele só mostra o resultado. Para guardar: `df = df.sort_values('id')`.

| | `lista.sort()` | `sorted(lista)` | `df.sort_values('col')` |
|---|---|---|---|
| Serve para | Lista | Lista | Tabela ou Series |
| Muda a original? | Sim | Não | Não |
| Devolve | `None` | Lista nova | Tabela nova |
| Decrescente | `reverse=True` | `reverse=True` | `ascending=False` |

> [!dica] Dois detalhes que confundem
> **O índice vai junto.** Depois de ordenar, as linhas guardam o número antigo (5, 2, 0, 3...). Para numerar de novo: `.reset_index(drop=True)`.
>
> **Os NaN vão para o fim**, na ordem crescente ou decrescente. Para trazer para o começo: `na_position='first'`.

Quer só os maiores? Tem um atalho:

```lado prefira
nlargest() :: ordenar e cortar
df.nlargest(3, 'valor')
---
(df.sort_values('valor', ascending=False)
   .head(3))
===
**Por quê:** diz o que você quer ("os 3 maiores") e não dá para esquecer o `ascending=False`. Para os menores, `nsmallest()`. Use o `sort_values` quando precisa da tabela toda em ordem.
```

> [!ex] Ordenando o resultado de um groupby
> `df.groupby('sabor')['valor'].sum().sort_values(ascending=False)`: o total de cada sabor, do que mais vendeu para o que menos vendeu. É o uso mais comum no dia a dia.

> [!teste] Teste rápido
> 1. Você leu um CSV e o `df.shape` deu `(500, 1)`. O que deve ter acontecido?
>
> 2. Por que `df.sort_values('valor')` seguido de `df.head()` mostra a tabela fora de ordem?
>
> *Respostas: 1) O separador não é vírgula, e tudo caiu numa coluna só. Abra o arquivo, veja qual é e passe no `sep=`. 2) O `sort_values` devolveu uma tabela nova que ninguém guardou. Use `df = df.sort_values('valor')`.*


# ===== 3.2-ausentes-e-duplicados =====

---
sprint: 3
sprint_title: Manipulação de dados com pandas
cap: "3.2"
title: Valores ausentes e duplicados
fontes: ["32 Valores ausentes e duplicados"]
---

## NaN × None :buraco:

| | `NaN` | `None` |
|---|---|---|
| Significa | *Not a Number*, um cálculo impossível ou valor que não existe | Ausência de valor |
| Tipo | `float` | `NoneType` |
| Aceita conta? | Sim (o resultado vira `NaN`) | Não, dá erro |
| Aparece em | Colunas numéricas | Colunas `object` |

> [!erro] NaN atrapalha o groupby
> Linhas com `NaN` na coluna de agrupamento somem do resultado. Antes de apagar essas linhas, veja se dá para recuperar o valor.

## Contando ausentes

```python
df.isna().sum()                                 # por coluna
df['source'].value_counts(dropna=False)         # contagem de cada valor, NaN incluso
df['source'].value_counts(dropna=False).sort_index()   # em ordem alfabética, NaN no fim
```

`value_counts()` conta quantas vezes cada valor aparece e ordena do mais frequente ao menos. Por padrão ele **ignora** o `NaN` (`dropna=True`). Passe `dropna=False` para ver os ausentes.

## Filtrando ausentes

```python
df_logs[df_logs['source'].isna()]                     # só as linhas sem source

# source é email E o email NÃO está ausente
df_logs[(df_logs['source'] == 'email') & ~(df_logs['email'].isna())]
```

> [!regra] Condições combinadas no pandas
> - `&` é "e", `|` é "ou", `~` é "não".
> - Cada condição vai entre parênteses. Sem eles, o Python resolve na ordem errada e dá erro.
> - `and` / `or` / `not` não funcionam com Series fora do `query()`.

## Variáveis categóricas e quantitativas

- **Quantitativa:** número de um intervalo, dá para fazer conta. Idade, peso, tempo, receita.
- **Categórica:** valor de um conjunto limitado. Marca, cor, cidade, plano.
- **Lógica (booleana):** `True`/`False` (1/0). Comprou ou não.

## Ausentes em categóricas

Primeiro veja se o ausente tem padrão (está concentrado num grupo) ou é aleatório. Se for aleatório, preencha com um valor padrão:

```python
df_logs['email'] = df_logs['email'].fillna('')     # string vazia

# ou já leia o arquivo sem converter vazios em NaN
df_logs = pd.read_csv('/datasets/visit_log.csv', keep_default_na=False)
df_logs['source'] = df_logs['source'].replace('', 'email')
```

Com `keep_default_na=False`, células vazias viram strings vazias `''` em vez de `NaN`, e aí dá para trocar com `replace`.

```desenho tipos-ausente
A mesma pesquisa com respostas faltando. Ao acaso (MCAR), só entre os menores de idade (MAR), ou justamente de quem bebe muito (MNAR).
```

> [!def] Os três tipos de ausente
> - **MCAR** (*missing completely at random*): falta ao acaso, sem relação com nada.
> - **MAR** (*missing at random*): a falta depende de outra coluna que você tem, e não do próprio valor. Ex.: menores de 18 pulam a pergunta sobre álcool, e a idade está na tabela.
> - **MNAR** (*missing not at random*): a falta depende do próprio valor. Ex.: quem bebe muito deixa a pergunta em branco. É o caso mais difícil.
>
> MCAR e MAR podem ser preenchidos com valor padrão. MNAR pede investigação.
>
> **Como descobrir qual é:** compare a taxa de vazios entre grupos de outra coluna, por exemplo `df.groupby('faixa_idade')['resposta'].apply(lambda s: s.isna().mean())`. O `lambda` é uma função de uma linha montada na hora: aqui, para cada grupo `s`, ele calcula a fração de vazios (`isna()` marca True onde falta, e a média dos True é a fração). Taxa parecida em todos os grupos: provavelmente MCAR. Taxa que muda conforme o grupo: MAR. O MNAR não aparece nessa conta, porque depende justamente do valor que falta; aí quem ajuda é conhecer o assunto (quem teria motivo para não responder?).

## Ausentes em quantitativas: média ou mediana

Preencha com um valor representativo:

```desenho media-mediana
um outlier puxa a média, a mediana fica
```

- **Sem outliers relevantes:** média (`mean()`).
- **Com outliers:** mediana (`median()`).

> [!ex] Por que a mediana resiste a outliers
> Cinco salários de 30 mil: média e mediana = 30 mil. Entra um diretor ganhando 90 mil. A média sobe para 40 mil, a mediana continua 30 mil. A mediana representa melhor o salário típico.

```python
age_avg = analytics_data['age'].mean()
analytics_data['age'] = analytics_data['age'].fillna(age_avg)
```

Se os grupos são diferentes, preencha **por grupo** (média do desktop para o desktop, do mobile para o mobile):

```lado prefira
transform() :: um aparelho de cada vez
media = analytics_data.groupby('device_type')['time'].transform('mean')
analytics_data['time'] = analytics_data['time'].fillna(media)
---
for tipo in ['desktop', 'mobile']:
    linhas = analytics_data['device_type'] == tipo
    media = analytics_data.loc[linhas, 'time'].mean()
    analytics_data.loc[linhas, 'time'] = analytics_data.loc[linhas, 'time'].fillna(media)
===
**Por quê:** o `transform('mean')` devolve, em cada linha, a média do grupo **daquela linha**. Aí o `fillna` só encaixa. No outro jeito, um tipo de aparelho esquecido na lista fica sem preencher.
```

> [!regra] Boas práticas ao preencher
> 1. Nunca preencha a variável principal da análise, nem use ela para preencher outras.
> 2. Anote quando, onde, por que e como preencheu.
> 3. O preenchimento não pode mudar a conclusão. Na dúvida, rode a análise com e sem os preenchidos (análise de sensibilidade).
> 4. Se o ausente é pouco (algo como 5 a 10% dos dados, depende do caso), excluir costuma ser aceitável.

## Taxa de conversão

```formula
Taxa de conversão = compras // visitas
```

```python
visits = df_logs.groupby('source')['user_id'].count()
purchases = df_logs.groupby('source')['purchase'].sum()
conversion = purchases / visits      # divide grupo a grupo
```

## Duplicados :alerta:

**Achar:**

```python
df.duplicated().sum()          # quantas linhas repetidas
df[df.duplicated()]            # quais são
df['col_1'].value_counts()     # valores que aparecem mais de uma vez sobem para o topo
```

**Duplicados com maiúsculas e minúsculas:** para o Python, `'A'` e `'a'` são diferentes. Padronize com `.str.lower()` ou `.str.replace()` (o `.str` aplica o método de string na coluna inteira).

```python
stock['item'] = stock['item'].str.replace('GB', 'gb')
df_stock['item_lowercase'] = df_stock['item'].str.lower()   # coluna nova: preserva a original
```

**Remover por uma coluna:**

```python
df.drop_duplicates(subset='col_1')      # mantém a primeira ocorrência de cada valor
```

> [!erro] Apagar duplicado pode apagar informação
> Em `phone_stock`, "iPhone Xr 64gb" aparecia duas vezes com estoques 10 e 19. Apagar a segunda linha perde 19 aparelhos. Some antes de apagar:
> ```python
> df_stock.groupby('item_lowercase')['count'].sum()
> ```

> [!teste] Teste rápido
> 1. Numa pesquisa, a renda está vazia em 5% dos homens e em 30% das mulheres. Que tipo de ausente isso sugere?
>
> 2. Salários: 2, 2, 3, 3 e 40 mil, e um valor faltando. Preencher com média ou mediana?
>
> *Respostas: 1) MAR: a falta muda conforme outra coluna que você tem (o gênero). 2) Mediana, que é 3 mil. A média é 10 mil, puxada pelo salário de 40, e ninguém ali ganha perto disso.*


# ===== 3.3-filtragem =====

---
sprint: 3
sprint_title: Manipulação de dados com pandas
cap: "3.3"
title: Filtragem de dados
fontes: ["33 filtragem de dados", "Mapa mental Caps 1-3"]
---

## Índices

Todo DataFrame e toda Series têm um índice. O padrão é um `RangeIndex(start=0, stop=n, step=1)`: começa em 0, para antes de `n`, anda de 1 em 1. Você pode trocar:

```python
oceans = pd.Series(['Pacific', 'Atlantic', 'Indian'], index=['A', 'B', 'C'])
oceans.index = [1, 2, 3]          # ou depois de criado

df = df.set_index('state')        # uma coluna vira o índice
df.index.name = None              # tira o nome "state" que fica em cima do índice
```

## loc × iloc

| | `.loc[]` | `.iloc[]` |
|---|---|---|
| Usa | **Rótulos**: nome do índice e da coluna | **Posições**: números 0, 1, 2... |
| Exemplo | `df.loc['state 4', 'insect']` | `df.iloc[3, 2]` |
| Fatia inclui o fim? | Sim: `loc['state 1':'state 3']` traz 3 linhas | Não: `iloc[0:3]` traz 0, 1, 2 |

```desenho loc-iloc
loc usa nomes; iloc usa posições
```

```python
df.loc[['state 1', 'state 3'], ['flower', 'insect']]   # listas de rótulos
df.loc['state 1':'state 3', 'flower':'insect']          # intervalos
df.iloc[[0, 2], 1:]                                     # linhas 0 e 2, da coluna 1 em diante
```

## Máscara: filtrar e escolher colunas :funil:

```python
mask = df['jp_sales'] >= 1
df[mask][['name', 'jp_sales']]
```

O segundo par de colchetes recebe uma **lista** de colunas, por isso fica `[['name', 'jp_sales']]`. Para uma coluna só, `['name']` basta.

## query()

Escreve o filtro como texto, mais perto de como você falaria:

```python
df.query("jp_sales > 1")[['name', 'jp_sales']]
df.query("publisher == 'Nintendo'")                   # texto: use as outras aspas
df.query("platform == 'Wii' and genre != 'Sports'")   # and / or / not funcionam aqui
```

## isin(): está na lista?

Quero só os jogos de consoles portáteis:

```lado prefira
isin() :: vários == com |
handhelds = ['3DS', 'DS', 'GB',
             'GBA', 'PSP']

df[df['platform'].isin(handhelds)]
---
df[(df['platform'] == '3DS')
   | (df['platform'] == 'DS')
   | (df['platform'] == 'GB')
   | (df['platform'] == 'GBA')
   | (df['platform'] == 'PSP')]
===
**Por quê:** saiu um portátil novo? No `isin` você põe mais um item na lista. No outro jeito, escreve mais uma condição inteira e não pode errar os parênteses.
```

A mesma ideia no `query()`:

```python
df.query("platform in @handhelds")        # @ chama uma variável de fora da string
df.query("platform not in @handhelds")
```

## Filtrar usando estruturas externas

O `@` funciona com dicionário, Series e DataFrame. Diga se quer os valores ou o índice:

```python
df.query("a in @our_dict")            # compara com as CHAVES do dicionário
df.query("a in @our_dict.values()")   # compara com os VALORES
df.query("a in @our_series")          # valores da Series
df.query("c in @our_series.index")    # índice da Series
df.query("c in @our_df.index")        # índice de outro DataFrame
df.query("a in @our_df.b1")           # uma coluna de outro DataFrame
```

## Várias condições

| Python puro / `query()` | pandas (fora do query) |
|---|---|
| `and` | `&` |
| `or` | `\|` |
| `not` | `~` |

```lado quando
são várias condições :: a coluna tem espaço no nome
df.query("platform == 'Wii' "
         "and genre != 'Sports'")
---
df[(df['platform'] == 'Wii')
   & (df['genre'] != 'Sports')]
===
**Como escolher:** o `query()` lê quase como uma frase e dispensa repetir `df`. Os colchetes funcionam com qualquer nome de coluna, como `df['total play']`, e deixam guardar cada condição numa variável.
```

```python
# críticos OU usuários com nota alta, E gênero em uma lista
df[((df['critic_score'] >= 90) | (df['user_score'] >= 9))
   & (df['genre'].isin(['Role-Playing', 'Strategy', 'Puzzle']))]
```

Cada condição entre parênteses. Quando um "ou" está dentro de um "e", ele ganha parênteses extras.

> [!ex] Exemplo com query e várias regras
> Jogos vendidos nas três regiões, com Japão vendendo mais que América do Norte e Europa somadas, de desenvolvedoras de uma lista:
> ```python
> developers = ['SquareSoft', 'Enix Corporation', 'Square Enix']
> q_string = ("jp_sales > (na_sales + eu_sales) and jp_sales > 0 "
>             "and na_sales > 0 and eu_sales > 0 and developer in @developers")
> df.query(q_string)[['name', 'developer', 'na_sales', 'eu_sales', 'jp_sales']]
> ```

## Substituir com where()

`serie.where(condição, novo_valor)` **mantém** o valor onde a condição é `True` e **troca** onde é `False`. É o contrário do que a intuição pede, por isso a condição costuma vir invertida.

```desenho where-porteiro
O porteiro do where tem a lista de quem FICA. Quem responde True passa igual; quem responde False entra com outro nome.
```

```python
# agrupa editoras raras em 'other': mantém quem NÃO (~) está na lista
rare = ['Red Flagship', 'Max Five', '989 Sports']
df['publisher'] = df['publisher'].where(
    ~df['publisher'].isin(rare), 'other')
```

Para trocar um valor só, compare os dois jeitos:

```lado prefira
.loc :: where()
novo = 'Nintendo Entertainment System'

df.loc[df['platform'] == 'NES',
       'platform'] = novo
---
novo = 'Nintendo Entertainment System'

df['platform'] = df['platform'].where(
    df['platform'] != 'NES', novo)
===
**Por quê:** no `.loc` a condição diz **o que trocar**. No `where()` ela diz o que manter, ao contrário do que se pensa. Conheça os dois: o curso usa bastante o `where()`.
```

> [!erro] str.replace troca pedaços
> `df['platform'].str.replace('NES', '...')` também mexe em `'SNES'`, que vira `'S...'`. Para trocar o valor inteiro, use `where`, `.loc[condição, 'col'] = valor` ou `replace` sem o `.str`.

## Arsenal do pandas (mapa dos capítulos 2.4 a 3.3) :panda:

| Missão | Ferramenta |
|---|---|
| Selecionar | `df['col']`, `df[['c1', 'c2']]`, `df[condição]` |
| Localizar | `.loc[]` por rótulo, `.iloc[]` por posição |
| Montar condição | `==`, `>`, `<`; `isin()`; `query()` |
| Combinar condições | `&` `\|` `~` fora do query; `and` `or` `not` dentro |
| Fonte externa | lista, dict, Series, DataFrame com `@variavel` no query |
| Detectar problema | `isna()`, `duplicated()`, `value_counts(dropna=False)` |
| Substituir ausente/errado | `fillna()`, `.loc[cond, 'col'] = valor`, `where()`, `str.replace()` |

> [!teste] Teste rápido
> 1. O que está errado em `df[df['year'] > 2000 and df['year'] < 2010]`?
>
> 2. `s` tem os valores 5, 0 e 8. O que devolve `s.where(s > 0, 1)`?
>
> *Respostas: 1) Fora do `query()` é `&`, e cada condição vai entre parênteses: `df[(df['year'] > 2000) & (df['year'] < 2010)]`. 2) 5, 1 e 8. O `where` mantém quem é maior que 0 e troca o resto.*


# ===== 3.4-visualizacao =====

---
sprint: 3
sprint_title: Manipulação de dados com pandas
cap: "3.4"
title: Visualização de dados
fontes: ["34 Visualização de dados"]
---

## Para que serve

Gráfico tem dois usos: **analisar** (enxergar padrões que a tabela esconde) e **comunicar** (mostrar a conclusão para outra pessoa).

Regra dos eixos: a **variável independente** (a causa, o que muda por conta própria, como o tempo) vai no eixo X. A **dependente** (o efeito) vai no Y.

## Qual gráfico usar :grafico:

| Gráfico | Use para | pandas |
|---|---|---|
| Barras | Comparar um número entre **categorias** | `kind='bar'` |
| Histograma | Ver a **distribuição** (frequência) de uma variável numérica | `.hist()` ou `kind='hist'` |
| Linha | Dados **em ordem no tempo**, onde cada ponto se liga ao anterior | padrão do `plot()` |
| Dispersão | **Relação** entre duas variáveis numéricas | `kind='scatter'` |
| Caixa (boxplot) | Mediana, quartis e outliers | ver [4.1](#c4-1) |

```desenho barras-vs-hist
barras comparam categorias; histograma mostra distribuição
```

> [!comp] Barras × histograma
> Barras comparam categorias, e você pode reordenar as barras como quiser. No histograma, o eixo X é a própria variável dividida em faixas (*bins*), as barras se encostam e a ordem é fixa.

## Gráficos que enganam :alerta:

```desenho eixo-cortado
Os mesmos números, 95 e 100. Com o eixo começando em 90, uma diferença de 5 parece o dobro.
```

- Pizza que soma mais de 100%.
- Eixo Y que não começa no zero e transforma uma variação de 5% numa barra "duas vezes maior".
- Eixo com espaçamento irregular entre os valores.
- Cores sem ordem lógica num mapa de escala.
- Informação demais num gráfico só.

## plot(): o básico

```python
import pandas as pd
from matplotlib import pyplot as plt   # pyplot é o módulo de gráficos do matplotlib

df.plot()        # índice no eixo X, cada coluna numérica vira uma linha
plt.show()       # mostra o gráfico
```

> [!erro] Erro comum: achar que tudo é matplotlib
> - **pyplot** é uma parte do matplotlib.
> - **seaborn** é outra biblioteca, construída **em cima** do matplotlib.
> - **plotly** é uma biblioteca **separada**, para gráficos interativos.
> - `df.plot()` do pandas usa o matplotlib por baixo. Por isso o `plt.show()` funciona com ele.

| Parâmetro | Faz o quê |
|---|---|
| `x=`, `y=` | Colunas dos eixos |
| `kind=` | Tipo: `'line'`, `'bar'`, `'hist'`, `'scatter'`, `'box'`... |
| `title=` | Título |
| `xlabel=`, `ylabel=` | Nome dos eixos |
| `style=` | `'o'` só pontos, `'x'` marcador x, `'o-'` linha e pontos |
| `xlim=`, `ylim=` | Limites dos eixos: `xlim=(0, 30)` |
| `grid=True` | Linhas de grade (padrão: `False`) |
| `figsize=(largura, altura)` | Tamanho em polegadas |
| `legend=False` | Esconde a legenda (padrão: `True`) |
| `alpha=` | Transparência de 0 (invisível) a 1 (sólido) |
| `rot=` | Gira os rótulos do eixo X, em graus |
| `bins=` | Número de faixas do histograma (padrão: 10) |

```python
df.plot(x='days', y='revenue', style='o-', xlim=(0, 30), ylim=(0, 120000),
        figsize=(4, 5), title='Receita por dia', grid=True)
plt.savefig('myplot.png', dpi=300)    # salva o último gráfico
```

## matplotlib + pandas juntos

O jeito mais flexível: o matplotlib cria a figura (`fig`) e o eixo (`ax`), o pandas desenha, e você ajusta pelo `ax`.

```python
fig, ax = plt.subplots(figsize=(12, 8))
df.plot(x='days', y='revenue', style='o-', ax=ax)
ax.set_title('A vs B')
ax.set_xlim(0, 30)
ax.grid(True)
fig.savefig('myplot.png', dpi=300)
```

## Histogramas sobrepostos

```python
df[df['male'] == 1]['height'].plot(kind='hist', bins=30)
df[df['male'] == 0]['height'].plot(kind='hist', bins=30, alpha=0.8)
plt.legend(['Male', 'Female'])     # mesma ordem dos plots
```

Com `alpha` abaixo de 1, dá para ver um histograma através do outro.

## Dispersão

```python
df.plot(x='height', y='weight', kind='scatter', alpha=0.36)
```

Com muitos pontos sobrepostos, um `alpha` baixo mostra onde a nuvem é mais densa.

> [!erro] Linha em dado fora de ordem
> `plot()` sem `kind` liga os pontos na ordem das linhas da tabela. Se o X não estiver ordenado, vira um rabisco. `df.sort_values('height').plot(x='height', y='weight')` resolve.

## Correlação

Mede o quanto duas variáveis andam juntas. O coeficiente de Pearson vai de **−1 a +1**:

```desenho correlacao
de −1 a +1
```

| Valor | Leitura | Exemplo |
|---|---|---|
| Perto de +1 | Positiva forte: uma sobe, a outra sobe | m² e preço da casa |
| Perto de −1 | Negativa forte: uma sobe, a outra desce | distância do centro e preço |
| Perto de 0 | Sem relação linear | m² e idade do dono |

```python
df['height'].corr(df['weight'])     # 0.9166
df.corr(numeric_only=True)          # matriz com todos os pares de colunas numéricas
df.corr(numeric_only=True).loc['male', ['height', 'weight', 'age']]
pd.plotting.scatter_matrix(df, figsize=(9, 9))   # dispersão de todos os pares
```

Sem o `numeric_only=True`, uma coluna de texto na tabela faz o `corr()` dar erro.

```desenho sorvete-afogamento
Quem causa os dois é o calor. Proibir sorvete não salvaria ninguém de se afogar.
```

> [!erro] Correlação não é causa
> Venda de sorvete e afogamentos sobem juntos no verão. Um não causa o outro: os dois dependem do calor.
> A correlação de Pearson também só enxerga relação **linear**. Uma relação em curva pode dar perto de 0.

> [!teste] Teste rápido
> 1. Você quer mostrar quantos clientes existem em cada faixa de idade. Barras ou histograma? E o total de vendas por cidade?
>
> 2. A correlação entre horas de estudo e nota deu −0,9. Quem estuda mais tira nota maior?
>
> *Respostas: 1) Idade é número dividido em faixas: histograma. Cidade é categoria: barras. 2) Não. O sinal negativo diz que, nesses dados, quem estudou mais tirou nota menor. Antes de concluir, confira se os dados estão certos: correlação também não prova causa.*


# ===== 3.5-tipos-de-dados =====

---
sprint: 3
sprint_title: Manipulação de dados com pandas
cap: "3.5"
title: Tipos de dados no pandas
fontes: ["35 Tipos de dados"]
---

## Não confie no tipo que o pandas escolheu

Ao ler um arquivo, o pandas adivinha o tipo de cada coluna. Uma coluna de números com um único `'?'` no meio vira `object` (texto) inteira. Por isso, `df.info()` antes de qualquer conta.

## astype(): converter

```python
df['col1'] = df['col1'].astype('int')     # substitui a coluna
df['nova'] = df['col1'].astype('int')     # cria outra e preserva a original
df.astype('str')                          # o DataFrame todo vira texto (object)
```

> [!erro] astype('int') corta casas decimais sem avisar
> `6.01` vira `6`. Antes de converter, confira se a conversão é segura:
> ```python
> import numpy as np
> np.array_equal(df['col1'], df['col1'].astype('int'))   # False: vai perder informação
> ```

## to_numeric(): texto para número

Transforma em `int64` ou `float64` conforme o conteúdo (`'1.0'` vira float, `'3'` vira int). O parâmetro `errors` decide o que fazer com o que não é número:

| `errors=` | O que acontece com `'B.0'` |
|---|---|
| `'raise'` (padrão) | Para tudo com erro |
| `'coerce'` | Vira `NaN` |
| `'ignore'` | Ficava como estava. **Não existe mais no pandas 3**: dá erro |

```python
numeros = pd.to_numeric(df['user_score'], errors='coerce')
df.loc[numeros.isna(), 'user_score'].unique()    # 1. olhe o que vai virar NaN
df['user_score'] = numeros                       # 2. se for só lixo, guarde
```

## to_datetime(): texto para data :calendario:

```python
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], format='%Y-%m-%dT%H:%M:%SZ')
```

| Código | Significa | Exemplo |
|---|---|---|
| `%d` | Dia (01 a 31) | 17 |
| `%m` | Mês (01 a 12) | 12 |
| `%Y` | Ano com 4 dígitos | 2010 |
| `%y` | Ano com 2 dígitos | 10 |
| `%H` | Hora 0 a 23 | 17 |
| `%I` | Hora 1 a 12 | 05 |
| `%M` | Minuto | 34 |
| `%S` | Segundo | 15 |
| `T`, `Z` | Separador entre data e hora / marca de UTC | `2010-12-17T12:38:00Z` |

> [!erro] 08/03 é março ou agosto?
> No Brasil, `08.03.2021` é 8 de março (`%d.%m.%Y`). Nos EUA, `08/03/2021` é 3 de agosto (`%m/%d/%Y`). Sem o `format`, o pandas pode chutar errado.

## Pegando partes da data

```python
df['InvoiceDate'][0].year        # de um valor só: 2010
df['InvoiceDate'].dt.day         # da coluna inteira: precisa do .dt
df['InvoiceDate'].dt.month
df['InvoiceDate'].dt.hour
df['InvoiceDate'].dt.weekday     # dia da semana (0 = segunda)
pd.DatetimeIndex(df['InvoiceDate']).year   # forma alternativa
```

```lado prefira
.dt na coluna toda :: apply em cada data
df['InvoiceDate'].dt.year
---
df['InvoiceDate'].apply(lambda d: d.year)
===
**Por quê:** o `.dt` faz a coluna inteira de uma vez, mais rápido e mais curto. Ele está para as datas como o `.str` está para os textos.
```

## Fuso horário :relogio:

- `tz_localize('UTC')`: só **cola a etiqueta** de fuso. A hora não muda.
- `tz_convert('America/Sao_Paulo')`: **converte** para outro fuso. A hora muda. Só funciona depois do `localize`.

```desenho fuso-relogio
localize só escreve o fuso no relógio, e os ponteiros não mexem. convert mostra que horas eram em São Paulo naquele mesmo instante.
```

```python
dt = pd.to_datetime('2002-12-20 04:31:00')
dt_utc = dt.tz_localize('UTC')                     # 04:31+00:00
dt_sp = dt_utc.tz_convert('America/Sao_Paulo')     # 02:31-02:00 (era horário de verão)

df['timestamp'].dt.tz_localize('America/Toronto')  # coluna inteira usa .dt
```

Fora do horário de verão, São Paulo fica 3 horas atrás do UTC (`-03:00`). O pandas sabe a regra de cada data, então não faça a conta na mão.

> [!teste] Teste rápido
> 1. Uma coluna de preços veio como texto porque tem um `'?'` no meio. `astype('float')` resolve?
>
> 2. O sistema grava em UTC. Uma compra aparece às 01:00 do dia 10 de junho de 2024. Em que dia ela foi feita em São Paulo?
>
> *Respostas: 1) Não, ele para com erro no `'?'`. Use `pd.to_numeric(..., errors='coerce')`, que transforma o `'?'` em `NaN`. 2) No dia 9, às 22:00. Sem converter o fuso, as vendas da noite caem no dia errado.*


# ===== 3.6-engenharia-de-caracteristicas =====

---
sprint: 3
sprint_title: Manipulação de dados com pandas
cap: "3.6"
title: Engenharia de características
fontes: ["36 Engenharia de características"]
---

## O que é :lampada:

Criar colunas novas a partir das que já existem, para responder perguntas que os dados brutos não respondem direto.

## Colunas com contas

```python
df['total_sales'] = df['na_sales'] + df['eu_sales'] + df['jp_sales']
df['eu_sales_share'] = df['eu_sales'] / df['total_sales']     # parcela da Europa
```

A conta é feita linha a linha, e o resultado já entra no DataFrame como coluna.

## Colunas booleanas

```python
df['is_nintendo'] = df['publisher'] == 'Nintendo'
df['platform_check'] = df['platform'].str.lower().isin(['gb', 'wii'])
```

## Tipo category: economizar memória

Uma coluna com 16 mil linhas e só 31 valores distintos (plataformas) pode virar `category`. O pandas guarda os 31 nomes uma vez e, nas linhas, só um código.

```python
df['platform'] = df['platform'].astype('category')
```

| | `object` (texto) | `category` |
|---|---|---|
| Memória | Mais pesada | Bem mais leve |
| groupby e filtros | Mais lentos | Mais rápidos |
| Faz sentido quando | Valores únicos e livres (nome, comentário) | Valores que se repetem (plataforma, gênero, país) |

## Categorizar com apply()

Escreva uma função que recebe **um valor** e devolve a categoria. O `apply` roda a função em cada valor da coluna.

```python
def era_group(year):
    if year < 2000:
        return 'retro'
    elif year < 2010:
        return 'modern'
    elif year >= 2010:
        return 'recent'
    else:
        return 'unknown'     # NaN cai aqui: toda comparação com NaN dá False

df['era_group'] = df['year_of_release'].apply(era_group)
df['era_group'].value_counts()
```

Depois, a coluna nova vira base para agrupar:

```python
df.groupby('score_group')['na_sales'].sum()
```

## Função que olha a linha inteira (axis=1)

Quando a categoria depende de mais de uma coluna, a função recebe a **linha** (uma Series) e lê as colunas pelo nome:

```desenho apply-carimbo
A função é quem carimba: pega uma linha por vez, lê o ano e o total, e carimba a categoria na coluna nova.
```

```python
def era_sales_group(row):
    year = row['year_of_release']
    total = row['na_sales'] + row['eu_sales'] + row['jp_sales']
    if year < 2000:
        return 'retro' if total < 1 else 'classic'
    if year < 2010:
        return 'modern' if total < 1 else 'classic'
    return 'recent' if total < 1 else 'big hit'

df['game_category'] = df.apply(era_sales_group, axis=1)
```

> [!regra] apply em coluna × apply no DataFrame
> - `df['col'].apply(f)`: `f` recebe um valor de cada vez.
> - `df.apply(f, axis=1)`: `f` recebe uma linha inteira de cada vez.
> - `df.apply(f)` sem `axis` (ou `axis=0`) manda **colunas** para a função, que quase nunca é o que você quer.

Se é só uma conta entre colunas, nem precisa de função:

```lado prefira
conta direta nas colunas :: apply com axis=1
df['total_sales'] = (df['na_sales']
                     + df['eu_sales']
                     + df['jp_sales'])
---
def soma(row):
    return (row['na_sales']
            + row['eu_sales']
            + row['jp_sales'])

df['total_sales'] = df.apply(soma, axis=1)
===
**Por quê:** a conta direta é bem mais rápida em tabela grande, porque o `apply` chama a função uma vez por linha. Guarde o `apply` para regras com vários `if`, como a de cima.
```

> [!dica] Teste a função antes de aplicar
> Monte linhas falsas com `pd.Series([1989, 0, 0, 0.6], index=cols)` e chame a função nelas. Se cada uma devolver o esperado, aplique no DataFrame.

> [!teste] Teste rápido
> 1. Pela função `era_sales_group`, qual é a categoria de um jogo de 2005 que vendeu 3 milhões no total?
>
> 2. Você quer a coluna `is_cheap`, que marca os preços abaixo de 10. Precisa de `apply`?
>
> *Respostas: 1) `'classic'`: 2005 é menor que 2010, e o total não é menor que 1. 2) Não: `df['is_cheap'] = df['price'] < 10` já devolve `True` ou `False` em cada linha.*


# ===== 3.7-transformacoes =====

---
sprint: 3
sprint_title: Manipulação de dados com pandas
cap: "3.7"
title: Transformações de dados
fontes: ["37 Transformações de dados"]
---

## groupby por várias colunas

```python
df.groupby(['platform', 'genre'])['critic_score'].mean()
```

O resultado tem um índice de dois níveis (plataforma, depois gênero). Por trás está o esquema **split-apply-combine** (SAC):

```fluxo
Split: dividir em grupos → Apply: calcular em cada grupo → Combine: juntar os resultados
```

## agg(): cálculos diferentes por coluna

Recebe um dicionário `{coluna: cálculo}`:

```python
grp = df.groupby(['platform', 'genre'])
grp.agg({'critic_score': 'mean', 'jp_sales': 'sum'})
grp.agg({'col2': ['count', 'sum'], 'col3': ['min', 'max']})   # vários por coluna

def double_it(sales):
    return sales.sum() * 2
grp.agg({'jp_sales': double_it})      # função sua também vale
```

## pivot_table(): tabela dinâmica

A mesma ideia da tabela dinâmica do Excel.

| Parâmetro | Vira |
|---|---|
| `index=` | Linhas da tabela |
| `columns=` | Colunas da tabela |
| `values=` | O número que vai no cruzamento |
| `aggfunc=` | Como agregar: `'sum'`, `'mean'` (padrão), `'median'`, `'count'`, `'min'`, `'max'`, `'first'`, `'last'` ou uma lista |

```python
df.pivot_table(index='genre', columns='platform', values='eu_sales', aggfunc='sum')
```

> [!comp] groupby × pivot_table
> `groupby` com uma coluna de valor devolve uma **Series** com índice em vários níveis. `pivot_table` devolve um **DataFrame** em formato de grade, mais fácil de ler e de plotar.

```lado quando
quer a grade pronta :: já está num groupby
df.pivot_table(index='genre',
               columns='platform',
               values='eu_sales',
               aggfunc='sum')
---
(df.groupby(['genre', 'platform'])
   ['eu_sales'].sum()
   .unstack())
===
**Como escolher:** para uma tabela de cruzamento, a `pivot_table` diz com todas as letras o que vai em cada lugar. O `.unstack()` pega o último nível do índice (`platform`) e vira colunas. Sem ele, o `groupby` fica empilhado numa lista só. Em versões novas do pandas, as colunas podem sair em outra ordem, com os mesmos valores.
```

## Juntar tabelas: concat ou merge?

```desenho concat-merge
concat empilha folhas com as mesmas colunas. merge casa as linhas pela coluna em comum.
```

## concat(): empilhar

```python
pd.concat([rpgs, platformers])                  # um embaixo do outro (axis=0)
pd.concat([mean_score, num_sales], axis='columns')   # lado a lado, alinhando pelo índice
```

## merge(): juntar por uma chave :chave:

```python
df_1.merge(df_2, on='author', how='inner')
```

| `how=` | Mantém |
|---|---|
| `'inner'` (padrão) | Só as chaves que existem nos dois |
| `'left'` | Tudo da esquerda; da direita, só o que casa (o resto vira `NaN`) |
| `'right'` | Tudo da direita; da esquerda, só o que casa |
| `'outer'` | Tudo dos dois, com `NaN` onde não casou |

- Colunas com o mesmo nome nos dois lados ganham sufixos `_x` e `_y`. Troque com `suffixes=['_1', '_2']`.
- Chaves com nomes diferentes: `left_on='authors', right_on='author'`. As duas colunas aparecem no resultado; tire uma com `.drop('author', axis='columns')`.
- `on=` aceita uma lista para juntar por várias colunas.
- `join()` é um atalho do `merge` que junta pelo índice.
- No SQL, o `merge` se chama `JOIN`, e os quatro tipos têm os mesmos nomes. Com desenhos no [7.4](#c7-4).

> [!teste] Teste rápido
> 1. São 12 arquivos de vendas, um por mês, com as mesmas colunas. `concat` ou `merge`?
>
> 2. De 100 pedidos, 10 são de clientes fora da tabela `clientes` (uma linha por cliente). Quantas linhas saem de `pedidos.merge(clientes)` com `inner`? E com `left`?
>
> *Respostas: 1) `concat`: é empilhar folhas iguais. 2) `inner` dá 90, porque os 10 sem cadastro somem. `left` dá 100, com `NaN` nos dados desses clientes.*


# ===== 4.1-estatistica-descritiva =====

---
sprint: 4
sprint_title: Estatística
cap: "4.1"
title: Estatística descritiva
fontes: ["41 Estatística Descritiva"]
---

## Tipos de variável

```fluxo
Variável → Categórica (qualitativa) | Quantitativa (numérica) → Discreta | Contínua
```

| | Discreta | Contínua |
|---|---|---|
| O que é | Valores contáveis, "pulados" | Qualquer valor dentro de um intervalo |
| Exemplos | Convidados, páginas, sacos vendidos | Tempo de espera, peso, altura |
| Macete | Cabe um valor no meio? **Não** | Cabe um valor no meio? **Sim** |

Uma categórica pode até ser guardada como número (vermelho = 1, azul = 2), mas esse número é só um rótulo: não faz sentido somar ou tirar média.

## Histograma de frequência e de densidade

O histograma divide os valores em faixas (*bins*) e conta quantos caem em cada uma. Os limites das faixas mudam muito a leitura, então teste mais de uma opção:

```python
data.hist(bins=4)                                  # 4 faixas de mesmo tamanho
data.hist(bins=[11, 20, 30, 40, 50, 60, 70, 80, 90, 99])   # limites escolhidos
```

Quando as faixas têm larguras diferentes, a altura engana. O **histograma de densidade** resolve: a **área** da barra é a frequência e a altura é a densidade.

```formula
Densidade = frequência // largura da faixa
```

> [!ex] Lendo um histograma de densidade
> Faixa de 2 a 4 com 3 valores: densidade 3 / 2 = **1,5**. Faixa de 4 a 8 com 6 valores: 6 / 4 = **1,5**. As duas têm a mesma densidade, embora a segunda tenha o dobro de valores. A curva de densidade é a versão suavizada da mesma ideia.

## Medidas de localização: média e mediana

- **Média** (μ, "mi"): soma ÷ quantidade. Medida *algébrica*.
- **Mediana**: o valor do meio com os dados ordenados. Com quantidade par, a média dos dois do meio. Medida *estrutural*.

```desenho media-mediana
um outlier puxa a média, a mediana fica
```

```formula
μ = Σ xᵢ // n
```

> [!ex] Qual usar
> Site de doações: a maioria doa pouco, alguns fãs doam centenas. A **média** fica alta e é boa para propaganda. A **mediana** mostra quanto a maioria das pessoas realmente doa.

## Quartis e diagrama de caixa (boxplot) :grafico:

Os quartis cortam os dados ordenados em quatro partes iguais:

```desenho boxplot-quartis
```

- **Q1** (25%): um quarto dos valores está abaixo.
- **Q2** (50%): a mediana.
- **Q3** (75%): três quartos abaixo.
- **IQR** (intervalo interquartil) = Q3 − Q1: onde ficam os 50% do meio.

```formula
IQR = Q3 − Q1
Limite superior = Q3 + 1,5 × IQR
Limite inferior = Q1 − 1,5 × IQR
```

A caixa vai de Q1 a Q3, com a mediana no meio. Os bigodes vão até o último valor dentro dos limites. O que passa dos limites aparece como ponto solto: **outlier**.

```python
import seaborn as sns
sns.boxplot(dataset)
df.boxplot()            # versão do pandas
```

> [!ex] É outlier?
> Q1 = 25, Q3 = 41 → IQR = 16 → limite superior = 41 + 1,5 × 16 = **65**. O valor 64 **não** é outlier.

> [!erro] Bigode comprido não quer dizer mais clientes
> Comparando dois canais de anúncio, o boxplot com bigode direito bem mais longo mostra que **alguns clientes gastam muito mais** (distribuição assimétrica à direita, média acima da mediana). Não diz nada sobre quantas pessoas o canal alcança.

## Variância e desvio padrão

**Variância** (σ²): média das distâncias até a média, ao quadrado. Quanto maior, mais espalhados os dados.

```formula
σ² = Σ (xᵢ − μ)² // n
σ = √σ²
```

O problema da variância é a unidade: minutos², kg², anos². O **desvio padrão** (σ, "sigma") tira a raiz e volta para a unidade original.

```desenho desvio-pizzarias
As duas pizzarias entregam em 30 min na média. Na A o desvio é 1,4 min; na B é 14,1 min. A média é igual, a confiança não.
```

```python
import numpy as np
np.var([1, 2, 3, 4, 5, 6])    # 2.9167
np.std([1, 2, 3, 4, 5, 6])    # 1.7078
np.sqrt(2.9167)               # 1.7078

pd.Series([1, 2, 3, 4, 5, 6]).std()    # 1.8708  ← diferente!
```

> [!erro] numpy e pandas dão desvios diferentes
> O numpy divide por **n** (população). O pandas divide por **n − 1** (amostra). Para os dados 1 a 6, a variância é 2,9167 no numpy e 3,5 no pandas. Para o numpy usar n − 1: `np.var(x, ddof=1)`.

## Covariância

Mede se duas variáveis variam juntas:

```formula
Cov(x, y) = Σ (xᵢ − x̄)(yᵢ − ȳ) // n
```

- **> 0**: andam juntas (casa maior, preço maior).
- **< 0**: andam em sentidos opostos.
- **≈ 0**: sem relação linear.

```python
cov_matrix = np.cov(x, y)     # matriz 2×2: [[var x, cov], [cov, var y]]
cov_matrix[0][1]              # a covariância (linha 0, coluna 1)
```

A covariância depende da unidade, então o número sozinho diz pouco. A **correlação** ([3.4](#c3-4)) é a covariância padronizada entre −1 e +1.

## Distribuição normal e regra dos três sigmas :sino:

A distribuição normal (gaussiana) tem forma de sino, simétrica em torno da média. Quanto maior o σ, mais achatado o sino.

```desenho sino-tres-sigmas
```

| Intervalo | Valores dentro |
|---|---|
| μ ± 1σ | ≈ 68% |
| μ ± 2σ | ≈ 95% |
| μ ± 3σ | ≈ 99,7% |

Quase tudo cabe em **(μ − 3σ, μ + 3σ)**. O que fica de fora é atípico.

> [!ex] Quantos prêmios comprar
> 6 mil participantes, 3% acertam em média, desvio de 0,4%.
> μ = 6000 × 0,03 = 180; σ = 6000 × 0,004 = 24.
> Intervalo: 180 − 3 × 24 = **108** até 180 + 3 × 24 = **252** vencedores.

## Assimetria

- **Assimetria positiva** (à direita): cauda longa para a direita. Alguns valores muito altos puxam a média para cima: **média > mediana**. Ex.: renda, tempo no site.
- **Assimetria negativa** (à esquerda): cauda longa para a esquerda: **média < mediana**.
- **Simétrica**: média ≈ mediana.

Dá para saber sem gráfico: compare média e mediana.

> [!teste] Teste rápido
> 1. Cinco salários, em mil reais: 2, 2, 3, 3 e 40. Qual é a média, qual é a mediana, e qual descreve melhor o grupo?
>
> 2. Um conjunto tem média 50 e desvio padrão 5, em forma de sino. Um valor de 70 é atípico?
>
> *Respostas: 1) Média 10, mediana 3. A mediana: o salário de 40 puxou a média para um valor que ninguém ganha. 2) Sim. O intervalo de 3 sigmas vai de 35 a 65, e o 70 fica fora.*


# ===== 4.2-probabilidade =====

---
sprint: 4
sprint_title: Estatística
cap: "4.2"
title: Teoria da probabilidade
fontes: ["42 Teoria da probabilidade"]
---

## Conceitos básicos :dado:

- **Experimento:** algo que dá para repetir e que tem mais de um resultado possível (jogar um dado).
- **Espaço amostral (S):** todos os resultados possíveis. Dado: `S = {1, 2, 3, 4, 5, 6}`. Dois dados: 6 × 6 = 36 pares.
- **Evento (A):** um pedaço do espaço amostral que interessa ("sair número par").
- Evento impossível tem probabilidade 0; evento certo, 1. Todo o resto fica entre 0 e 1.

```formula
P(A) = resultados que satisfazem A // total de resultados
```

> [!ex] Dois exemplos
> Número par num dado: 3 / 6 = **50%**.
> Soma 5 com dois dados: (1,4), (4,1), (2,3), (3,2) → 4 / 36 ≈ **11%**.

No pandas, a mesma conta é "linhas que batem ÷ total de linhas":

```python
len(cool_rock[cool_rock['Song'] == 'Smells Like Teen Spirit']) / len(cool_rock)   # 0.1
```

## Lei dos grandes números

Quanto mais vezes você repete um experimento, mais a frequência observada se aproxima da probabilidade real. Funciona ao contrário também: se não sabe a probabilidade, repita muitas vezes e use a frequência como estimativa.

## Interseção, exclusão e independência

- **Interseção (A e B):** resultados que estão nos dois eventos. O diagrama de Venn mostra como a área em comum.
- **Mutuamente exclusivos:** não podem acontecer juntos. P(A e B) = 0. No Venn, os círculos não se tocam.
- **Independentes:** um não muda a chance do outro. Aí vale a multiplicação:

```desenho venn-eventos
```

```formula
P(A e B) = P(A) × P(B)
```

> [!ex] Independente × dependente
> Cara na moeda **e** par no dado: 1/2 × 3/6 = **1/4**.
> Tirar dois ímpares seguidos de 20 bolinhas (10 ímpares) **sem reposição**: 10/20 × 9/19 = 90/380 = **9/38**. A segunda tirada depende da primeira, porque sobrou uma bolinha a menos.

## Combinatória

**Permutação** (a ordem importa): de quantos jeitos dá para organizar `n` itens?

```formula
P = n! = 1 × 2 × … × n
```

**Combinação** (a ordem não importa): de quantos jeitos dá para escolher `k` itens de `n`?

```formula
C(n, k) = n! // k!(n − k)!
```

```python
from math import factorial, comb
factorial(3)      # 6 jeitos de tirar 3 bolinhas
```

Casquinhas de 3 sabores, escolhendo entre 10:

```lado prefira
comb() :: a fórmula com factorial
comb(10, 3)      # 120
---
factorial(10) // (
    factorial(3) * factorial(7))   # 120
===
**Por quê:** só dois números, na ordem em que se fala: "de 10, escolho 3". A fórmula serve para entender de onde vem a conta (o 7 é 10 − 3).
```

```desenho podio-casquinha
Os mesmos 3 itens: no pódio, trocar a ordem muda o resultado (6 pódios). Na casquinha, trocar a ordem dá a mesma casquinha (1 só).
```

> [!erro] Erro comum: confundir o k
> O k é quantos itens você **escolhe** (3 sabores). A quantidade de combinações é o **resultado** da fórmula (120), não o k.

Para virar probabilidade: calcule o total de resultados possíveis (permutação ou combinação) e divida os resultados desejados por ele.

> [!ex] Jogo de missões
> 10 tarefas, só **uma ordem** ganha: 1 / 10! ≈ 0,00000028.
> Escolher a combinação secreta de **3 tarefas** entre 10, ordem livre: 1 / C(10, 3) = 1/120 ≈ **0,83%**.

## Variáveis aleatórias e distribuições

Uma variável aleatória não dá para prever com certeza, mas dá para saber os valores possíveis e a chance de cada um. Pode ser discreta (quantos produtos o cliente leva) ou contínua (quanto tempo ele fica na loja).

| Distribuição | Tipo | Ideia | Exemplo |
|---|---|---|---|
| Binomial | Discreta | Quantos sucessos em `n` tentativas de sim/não | Quantas ligações viram venda |
| Uniforme | Discreta ou contínua | Todo valor tem a mesma chance | Face de um dado (discreta) |
| Normal | Contínua | Valores se juntam em torno da média, em forma de sino | Altura, nota do ENEM |

> [!erro] Erro comum: discreta ou contínua?
> A normal é sempre **contínua**. A uniforme existe nas duas formas: a face de um dado é uniforme **discreta**; um horário sorteado entre 14h e 15h é uniforme **contínua**.

## Distribuição binomial

Condições: número fixo de tentativas `n`; cada tentativa tem só dois resultados; tentativas independentes; a chance de sucesso `p` é a mesma sempre. O fracasso é `q = 1 − p`.

```formula
Uma ordem específica = pᵏ × qⁿ⁻ᵏ
Qualquer ordem = C(n, k) × pᵏ × qⁿ⁻ᵏ
```

> [!ex] Raspadinhas
> 10 raspadinhas, 88% de chance de prêmio em cada, quero exatamente 7 premiadas.
> Nas 7 primeiras, nessa ordem: 0,88⁷ × 0,12³ ≈ **0,07%**.
> Em qualquer ordem: 120 × 0,88⁷ × 0,12³ ≈ **8,47%**.

```python
from math import comb
comb(10, 7) * 0.88**7 * 0.12**3     # 0.0847
```

## Distribuição normal :sino:

`X ~ N(μ, σ²)`: X segue uma normal com média μ e variância σ². A fatia de valores em cada faixa de desvio padrão é sempre a mesma:

| Faixa | Fatia |
|---|---|
| Média até 1σ (cada lado) | 34,1% |
| 1σ até 2σ | 13,6% |
| 2σ até 3σ | 2,1% |
| Além de 3σ | 0,1% |

> [!ex] Academia
> Média de 4 horas, σ = 1. Mais de 6 horas é além de 2σ: 2,1% + 0,1% ≈ **2,2%** (menos de 3%).

Gerar dados normais aleatórios:

```python
import numpy as np
data = np.random.normal(15, 5, size=20)    # média 15, desvio 5, 20 valores
```

## cdf e ppf (scipy)

São duas perguntas opostas sobre a mesma curva:

- **`cdf`:** tenho o **valor**, quero a **chance**. "Qual a chance de vender menos de 4.000?"
- **`ppf`:** tenho a **chance**, quero o **valor**. "Abaixo de que valor ficam as 10% piores semanas?"

Os nomes vêm do inglês: *cumulative distribution function* (soma a chance acumulada até ali) e *percent point function* (o caminho de volta). No código, `dist` guarda a curva, com a média e o desvio padrão:

```python
from scipy import stats as st
dist = st.norm(5000, 1500)      # média, DESVIO PADRÃO (não a variância)
```

```desenho cdf-ppf
```

| Método | Você tem | Você quer | Exemplo |
|---|---|---|---|
| `cdf(valor)` | Um valor | A probabilidade de ficar **abaixo** dele | `dist.cdf(4000)` → 0,25 |
| `ppf(prob)` | Uma probabilidade | O valor que deixa essa fatia **abaixo** | `dist.ppf(0.1)` → 3077 |

Os dois olham sempre para **a esquerda** (o grupo de baixo). Para o lado de cima:

```python
1 - dist.cdf(75)        # probabilidade de MAIS de 75: o "1 -" fica fora
dist.ppf(1 - 0.20)      # valor que separa os 20% de CIMA: o "1 -" fica dentro
dist.cdf(1100) - dist.cdf(900)   # probabilidade entre dois valores
```

> [!regra] O pulo do gato
> `cdf`: o `1 −` vai **por fora** (inverte a probabilidade que saiu).
> `ppf`: o `1 −` vai **por dentro** (inverte a probabilidade que entra).

> [!ex] Estoque
> Vendas semanais ~ N(420, 65). Quantos jogos encomendar para ter 90% de chance de vender tudo?
> Quero o valor que tem 90% das vendas **acima** dele: `st.norm(420, 65).ppf(1 - 0.9)` → **336**.

## Normal como atalho para a binomial

Com `n` grande, a binomial fica com cara de normal. Dá para usar `cdf` com:

```formula
μ = n × p
σ = √(n × p × (1 − p))
```

> [!ex] Os 715 cliques
> Anúncio com 15% de cliques, 5000 impressões: esperado 750. Vieram 715. Isso é raro?
> ```python
> import math
> mu = 5000 * 0.15
> sigma = math.sqrt(5000 * 0.15 * 0.85)
> st.norm(mu, sigma).cdf(715)      # 0.083
> ```
> 8,3%: de cada 100 empresas, umas 8 recebem 715 ou menos. Não é raro, a queixa não procede.

> [!def] Por que isso funciona: o TCL em uma frase
> Quando você **soma** muitos resultados independentes, o total tende a ter forma de sino. Aqui são 5000 impressões, cada uma clicou ou não, e o total de cliques é a soma delas. Esse é o **teorema central do limite (TCL)**, explicado com desenho no [4.3](#c4-3).

> [!teste] Teste rápido
> 1. As vendas seguem `st.norm(5000, 1500)`. Você quer a chance de vender **mais** de 6500. Qual é o código?
>
> 2. De 5 colegas, de quantos jeitos dá para escolher uma dupla? E para escolher um presidente e um vice?
>
> *Respostas: 1) `1 - dist.cdf(6500)`, que dá cerca de 16%. 2) Dupla: 10, com `comb(5, 2)`, porque a ordem não importa. Presidente e vice: 5 × 4 = 20, porque trocar os dois muda o resultado.*


# ===== 4.3-teste-de-hipoteses =====

---
sprint: 4
sprint_title: Estatística
cap: "4.3"
title: Teste de hipóteses
fontes: ["43 Teste de hipóteses"]
---

## População e amostra :pessoas:

- **População estatística:** o conjunto completo (todos os clientes).
- **Amostra:** um pedaço dela que você consegue medir.
- **Amostra aleatória:** sorteada. É o jeito mais simples de ela ser **representativa**.
- **Amostra estratificada:** quando a população tem grupos bem diferentes e de tamanhos desiguais (**estratos**), sorteia-se uma parte proporcional de cada grupo. Ex.: passageiros da classe executiva são poucos, mas se comportam diferente; sem estratificar, eles podem sumir da amostra.
- **Média amostral / variância amostral:** calculadas na amostra, usadas para estimar as da população.
- **Distribuição amostral:** a distribuição de todas as médias amostrais possíveis.

```desenho sopa-amostra
Para saber se a sopa está salgada, basta uma colher, desde que você mexa a panela antes. Mexer é sortear: faz a amostra parecer com o todo.
```

## Teorema central do limite (TCL)

Pegue muitas amostras grandes de **qualquer** população (mesmo assimétrica) e calcule a média de cada uma. Essas médias formam uma distribuição **normal** em torno da média real da população. É isso que permite usar a normal nos testes.

```desenho tcl-medias
Os dados são tortos. Mas sorteie 40 valores, anote a média e repita muitas vezes: as médias formam um sino em volta da média real.
```

> [!erro] Erro comum: trocar o TCL pela lei dos grandes números
> O TCL fala da **forma**: as médias amostrais se distribuem em sino em torno da média da população. A lei dos grandes números fala da **proximidade**: quanto maior a amostra, mais a média dela chega perto da média real.

### Erro padrão

Cada amostra dá uma média um pouco diferente. O **erro padrão** diz quanto a média da sua amostra costuma se afastar da média real. Serve para saber se uma diferença é grande ou se é só a oscilação normal do sorteio.

```formula
E.S.E. = S // √n
```

`S` é o desvio padrão estimado, `n` o tamanho da amostra (E.S.E. vem de *estimated standard error*).

> [!ex] Tempo de entrega
> Desvio padrão de 10 minutos. Com 25 entregas: 10 ÷ √25 = **2 minutos**. Com 100 entregas: 10 ÷ √100 = **1 minuto**. Amostra 4 vezes maior, erro padrão pela metade.

> [!comp] Desvio padrão × erro padrão
> O desvio padrão mede o quanto **uma entrega** varia. O erro padrão mede o quanto **a média** das entregas varia de uma amostra para outra.

## Hipótese nula e alternativa

| | H₀ (nula) | H₁ (alternativa) |
|---|---|---|
| Diz | Nada mudou; a diferença é acaso | Mudou de verdade |
| Sinal | Sempre com igualdade (=, ≤, ≥) | ≠, <, > |
| Exemplo | A média de entrega continua 30 min | A média de entrega mudou |

O teste nunca **prova** H₀. Ou os dados são improváveis demais se H₀ fosse verdade (rejeitamos H₀), ou não são (não rejeitamos H₀).

> [!regra] Como escrever a conclusão
> "Rejeitamos a hipótese nula" ou "Não podemos rejeitar a hipótese nula". Nunca "aceitamos H₀" nem "provamos H₁".

## Bicaudal × unicaudal

| | Bicaudal | Unicaudal |
|---|---|---|
| Pergunta | Mudou? (qualquer direção) | Aumentou? ou Diminuiu? |
| H₁ | μ ≠ A | μ > A ou μ < A |
| Onde fica o α (5%) | 2,5% em cada cauda | Os 5% inteiros numa cauda só |
| Exemplo | A média de entrega mudou depois do novo motoboy | A pizza está chegando mais tarde |

```desenho caudas-hipotese
```

## Valor-p e nível de significância (α) :balanca:

**Valor-p:** supondo que H₀ é verdadeira, qual a chance de obter um resultado tão extremo quanto o observado (ou mais)?

**α (alfa):** o limite que você escolhe **antes** do teste. Os mais comuns são 5% e 1%.

```fluxo
Valor-p < α → rejeita H₀
```

```fluxo
Valor-p ≥ α → não rejeita H₀
```

> [!ex] A moeda
> Você espera uma moeda honesta (H₀) e joga 20 vezes: 18 caras. Se a moeda fosse honesta, a chance de algo tão desequilibrado é minúscula. Valor-p baixo → rejeitamos H₀.

```desenho moeda-valor-p
Cada barra é a chance de um número de caras em 20 jogadas de uma moeda honesta. O valor-p soma as pontas: 18 ou mais e, do outro lado, 2 ou menos. Dá 0,0004.
```

> [!erro] Erro comum: achar que o valor-p é a diferença
> O valor-p é uma **probabilidade**, entre 0 e 1. A diferença entre a sua média e o valor comparado, medida em erros padrão, é a **estatística do teste** (o t, em `results.statistic`).

> [!erro] Erro comum: trocar a região de H₀
> O meio da curva é a região onde **não rejeitamos H₀**. Se 95,45% dos resultados ficam entre 800 e 1200, um resultado de 1000 não surpreende. São as **caudas**, fora desse intervalo, que levam a rejeitar.

## Os três testes t do scipy

| Teste | Pergunta | Função |
|---|---|---|
| Uma amostra | A média da população é igual a um valor? | `st.ttest_1samp(amostra, valor)` |
| Duas amostras independentes | Duas populações têm a mesma média? | `st.ttest_ind(a, b, equal_var=True)` |
| Amostras pareadas | A média mudou para os **mesmos** indivíduos (antes × depois)? | `st.ttest_rel(antes, depois)` |

```python
from scipy import stats as st

alpha = 0.05
results = st.ttest_1samp(scooters, 30)      # média de scooters por estação é 30?
print('valor-p:', results.pvalue)           # 0.0003

if results.pvalue < alpha:
    print('Rejeitamos a hipótese nula')
else:
    print('Não podemos rejeitar a hipótese nula')
```

### equal_var no ttest_ind

- `True` (padrão): as duas populações variam parecido. Ex.: altura de duas turmas da mesma idade.
- `False`: uma é bem mais espalhada que a outra. Ex.: salário de formados de duas faculdades, uma em que todos seguem carreiras parecidas e outra em que o pessoal se espalha por todo lado. Na dúvida, `False` é o mais seguro.

> [!ex] Interpretando um valor-p alto
> `ttest_ind` deu valor-p = 0,19. Mesmo que as médias dos dois canais fossem iguais, haveria 19% de chance de ver uma diferença desse tamanho só por acaso. Não dá para concluir que são diferentes.

### Pareado

As duas listas medem as mesmas unidades, na mesma ordem, e têm o mesmo tamanho (peso dos pacotes dos mesmos clientes antes e depois da mudança no frete).

## Teste unicaudal no código

As funções devolvem o valor-p **bicaudal**. Para unicaudal: divida por 2 **e** confira se a média foi para o lado da H₁.

```python
# H₁: o número de blocos vistos DIMINUIU (cauda à esquerda)
results = st.ttest_1samp(screens, 4.867)
if (results.pvalue / 2 < alpha) and (screens.mean() < 4.867):
    print('Rejeitamos a hipótese nula')

# H₁: os jogadores usam MAIS balas depois (cauda à direita)
results = st.ttest_rel(bullets_before, bullets_after)
if (results.pvalue / 2 < alpha) and (bullets_before.mean() < bullets_after.mean()):
    print('Rejeitamos a hipótese nula')
```

> [!dica] Versões novas do scipy
> Hoje dá para pedir o teste unicaudal direto: `st.ttest_1samp(screens, 4.867, alternative='less')` (ou `'greater'`). O valor-p já sai unicaudal. A plataforma do curso usa uma versão antiga, por isso o truque do `/ 2`.

> [!ver] Mais à frente
> No teste A/B do [9.2](#c9-2), o valor-p decide se a versão nova ganhou de verdade ou se foi sorte do sorteio.

> [!teste] Teste rápido
> 1. O teste deu valor-p = 0,03. O que você conclui com α = 5%? E com α = 1%?
>
> 2. O desvio padrão é 20 e a amostra tem 100 pessoas. Qual é o erro padrão? Quantas pessoas você precisa para ele cair pela metade?
>
> *Respostas: 1) Com 5%, rejeitamos H₀ (0,03 < 0,05). Com 1%, não podemos rejeitar. Por isso o α é escolhido antes do teste. 2) 20 ÷ √100 = 2. Para chegar a 1, 400 pessoas.*


# ===== 5.1-linha-de-comando =====

---
sprint: 5
sprint_title: Ferramentas do desenvolvedor
cap: "5.1"
title: Linha de comando (CLI)
fontes: ["51 Introdução à linha de comando (CLI)"]
---

## O que é e como abrir :terminal:

A CLI (*command-line interface*) é o terminal: você digita comandos em vez de clicar. Serve para mexer em arquivos, rodar scripts e automatizar tarefas.

| Sistema | Como abrir |
|---|---|
| Windows | `Win + R` → `cmd`, ou procurar "PowerShell" |
| macOS | `Cmd + Espaço` → "Terminal" |
| Linux | `Ctrl + Alt + T` |
| Jupyter | New → Terminal |

O terminal abre no diretório **home** (`~`), a pasta do seu usuário. Os comandos abaixo são do Linux/macOS (bash), os mesmos do terminal do Jupyter.

## Anatomia de um comando

```text
ls -r -a sql_project
↑  ↑      ↑
comando  opções (flags)  argumento
```

- `comando --help`: resumo das opções.
- `man comando`: o manual completo.

## Navegar

```desenho arvore-pastas
As pastas são uma árvore. cd nome desce para uma pasta; cd .. sobe um nível.
```

| Comando | Significa | Faz |
|---|---|---|
| `pwd` | *print working directory* | Mostra onde você está |
| `ls` | *list* | Lista arquivos e pastas em ordem alfabética |
| `ls -a` | *all* | Inclui os ocultos (nomes que começam com `.`) |
| `ls -r` | *reverse* | Ordem inversa |
| `cd pasta` | *change directory* | Entra na pasta |
| `cd ..` | | Sobe um nível |
| `cd ~` | | Vai para o home |

> [!erro] Erro comum: ler o D como disk
> Em `pwd` e `cd`, o D é de ***directory***, que quer dizer pasta. `cd` troca de **pasta**, e não de disco.

> [!def] Caminho relativo × absoluto
> - Relativo, a partir de onde você está: `cd ./intro_to_ml/`. O `.` é a pasta atual, o `..` é a pasta de cima.
> - Absoluto, desde a raiz: `cd /home/anthony/edu_materials/intro_to_ml/`.

**Atalhos:** `clear` limpa a tela; seta para cima repete comandos anteriores; `Tab` completa nomes (aperte duas vezes para ver as opções).

## Criar, copiar, mover, apagar

| Comando | Faz |
|---|---|
| `mkdir a b c` | Cria pastas (várias de uma vez, separadas por espaço) |
| `mkdir -p pai/filho` | Cria a pasta pai junto, se ainda não existir |
| `touch arquivo.txt` | Cria um arquivo vazio |
| `cp origem destino` | Copia arquivo |
| `cp -r pasta destino` | Copia pasta com conteúdo |
| `mv origem destino` | Move ou renomeia |
| `rm arquivo` | Apaga arquivo |
| `rm -d pasta` | Apaga pasta **vazia** |
| `rm -r pasta` | Apaga pasta com tudo dentro |

Opções úteis: `-v` (*verbose*) mostra o que foi feito; `-i` pergunta antes (responda `y` ou `n`).

> [!erro] rm não tem lixeira
> O que o `rm` apaga não volta. Use `-i` quando tiver dúvida, principalmente com `-r` e coringas.

## Ver e escrever conteúdo

```desenho seta-arquivo
Um > arranca o que estava escrito e começa de novo. Dois >> escrevem na linha de baixo.
```

| Comando | Faz |
|---|---|
| `cat arquivo` | Mostra o conteúdo |
| `echo "texto" > arq` | Escreve no arquivo, **substituindo** o que havia |
| `echo "texto" >> arq` | **Acrescenta** no fim |
| `cat > arq` | Digita conteúdo direto (Ctrl + D termina) |
| `wc arquivo` | Linhas, palavras e bytes: `1 5 17 teste.txt` |
| `head -n 2 arq` / `tail -n 2 arq` | Primeiras / últimas linhas |

## Coringas (wildcards)

| Coringa | Casa com | Exemplo |
|---|---|---|
| `*` | Qualquer sequência de caracteres | `*.jpg`, `foto_*.jpg` |
| `?` | Exatamente um caractere | `foto_?.jpg` pega `foto_1`, não `foto_10` |
| `[ ]` | Um caractere da lista ou faixa | `A[cgp]e.txt`, `A[a-j]e.txt` |
| `{ }` | Qualquer um dos padrões | `ls {file*.txt,A[a-j]e.txt}` |

## Buscar

**find** procura arquivos por nome, tipo ou data:

```bash
find . -name "relatorio.csv"      # nome exato, na pasta atual (.)
find ~ -iname "*.CSV"             # ignora maiúscula/minúscula, no home (~)
find . -type f                    # só arquivos (d = pastas)
find . -mtime -2                  # modificados há menos de 2 dias
find . -mmin -30                  # modificados há menos de 30 minutos
find . -name "*.txt" -delete      # apaga o que achou (cuidado!)
```

**grep** procura texto **dentro** dos arquivos:

```bash
grep "buy" bike.txt        # linhas com "buy" (pega "buying" também)
grep -w "buy" *            # palavra inteira, em todos os arquivos da pasta
grep -i "buy" *            # ignora maiúscula/minúscula
grep -c "buy" *            # conta as linhas que batem, por arquivo
grep -l "buy" *            # só o nome dos arquivos que têm
```

## Pipes `|`

O `|` manda a **saída** de um comando como **entrada** do próximo:

```desenho pipe-montagem
Cada comando recebe o que o anterior soltou, faz a sua parte e passa adiante.
```

```bash
cat super_text_file.txt | grep "python" | head -3
history | grep "cat"
```

## Histórico

`history` lista os comandos já usados; `history 3` mostra os 3 últimos; `history > historico.txt` salva num arquivo.

## Alias

Apelido para um comando longo:

```bash
alias cdp="cd /home/student/work/my_amazing_project"
unalias cdp
```

Para durar entre sessões, coloque a linha no arquivo `~/.bashrc`.

## Variáveis de ambiente

```bash
MY_V="valor"                       # variável do shell: só esta janela, só o shell
export MY_V="my first variable"    # variável de ambiente: programas abertos daqui enxergam
echo $MY_V                         # mostra o valor
printenv                           # lista todas
```

Para ficar permanente no Linux: adicione `MY_V="..."` ao arquivo `/etc/environment`.

No Python:

```python
import os
os.environ.get("MY_V")     # None se não existir
```

## No Windows: o que muda no PowerShell :terminal:

`pwd`, `cd`, `mkdir`, `cat`, `cp`, `mv` e `history` funcionam igual. O resto muda de nome:

| Linux / macOS | PowerShell |
|---|---|
| `ls -a` | `ls -Force` |
| `touch notas.txt` | `New-Item notas.txt` |
| `rm -r pasta` | `rm -Recurse pasta` |
| `head -n 2 arq` / `tail -n 2 arq` | `cat arq -TotalCount 2` / `cat arq -Tail 2` |
| `grep "buy" bike.txt` | `Select-String "buy" bike.txt` |
| `find . -name "*.csv"` | `ls -Recurse -Filter "*.csv"` |
| `export MY_V="valor"` / `echo $MY_V` | `$env:MY_V = "valor"` / `echo $env:MY_V` |

Se você instalou o Git, o **Git Bash** veio junto e aceita a maioria dos comandos do Linux.

> [!dica] Por que variável de ambiente importa
> Senhas e chaves de API vão em variáveis de ambiente, nunca escritas no código que vai para o GitHub.

> [!teste] Teste rápido
> 1. Você está em `projeto/dados` e quer ir para `projeto/graficos`. Qual comando?
>
> 2. `vendas.txt` tem 100 linhas. O que sobra depois de `echo "fim" > vendas.txt`?
>
> *Respostas: 1) `cd ../graficos`: o `..` sobe para `projeto`, e depois você desce para `graficos`. 2) Só a palavra "fim". Para acrescentar no final, era `>>`.*


# ===== 5.2-ambiente-e-ide =====

---
sprint: 5
sprint_title: Ferramentas do desenvolvedor
cap: "5.2"
title: Ambiente de programação e IDE
fontes: ["52 Ambiente de programação", "55 Ambiente de programação individual (IDE)"]
---

## Ambiente virtual :caixa:

Cada projeto precisa de versões específicas de bibliotecas. Um **ambiente virtual** é uma instalação isolada do Python com só os pacotes daquele projeto. Assim, atualizar o pandas num projeto não quebra outro.

```desenho caixas-venv
Cada projeto tem a sua caixa de ferramentas. Trocar o pandas de uma não mexe na outra.
```

Os seus projetos usam `venv` (pasta `.venv` ou `venv` dentro do projeto). O curso também mostra o **conda**.

| Tarefa | venv + pip | conda |
|---|---|---|
| Criar | `python -m venv .venv` | `conda create --name myenv python=3.9` |
| Ativar | `.venv\Scripts\activate` (Windows) / `source .venv/bin/activate` | `conda activate myenv` |
| Instalar | `pip install pandas` | `conda install -n myenv pandas` |
| Exportar | `pip freeze > requirements.txt` | `conda env export > ENV.yml` |
| Recriar | `pip install -r requirements.txt` | `conda env create --file ENV.yml` |

Exporte e recrie sempre com o **mesmo arquivo**: `requirements.txt` no pip, `ENV.yml` no conda. O `ENV.yml` já guarda o nome do ambiente, por isso o `conda env create` não precisa de `--name`.

## Projeto novo, passo a passo

No terminal do Windows:

```bash
mkdir meu_projeto
cd meu_projeto
python -m venv .venv              # 1. cria a caixa
.venv\Scripts\activate            # 2. abre a caixa: aparece (.venv) no começo da linha
pip install pandas matplotlib     # 3. põe as ferramentas dentro
pip freeze > requirements.txt     # 4. anota o que tem na caixa
```

Nos outros dias, basta o passo 2. Se o PowerShell reclamar de "execução de scripts", abra o `cmd` e rode a mesma linha.

> [!erro] Erro comum: instalar com a caixa fechada
> Sem o `(.venv)` no começo da linha, o `pip install` põe o pacote no Python do computador, e não no projeto. Depois vem o `ModuleNotFoundError` "mas eu instalei!". Ative primeiro, instale depois.

## requirements.txt

Lista as bibliotecas e versões do projeto, uma por linha:

```text
pandas==1.3.1
scipy==1.6.2
streamlit==1.12.2
```

Quem clonar o projeto roda um comando e tem o mesmo ambiente. Todo projeto entregue deve ter um.

A pasta `.venv` **não** vai para o GitHub: é pesada e só funciona no seu computador. Escreva `.venv/` no arquivo `.gitignore`. O que viaja é a lista, e quem baixar remonta a caixa com ela.

## IDE

IDE (*integrated development environment*) junta editor de código, terminal, depurador, testes e controle de versão num lugar só. O **VS Code** (Microsoft) é o mais usado; tecnicamente é um editor que vira IDE com extensões.

> [!comp] Jupyter × VS Code
> - Jupyter: explorar dados, ver gráfico e tabela logo abaixo do código, contar a história da análise.
> - VS Code: scripts `.py`, apps (como o Streamlit do car-market-explorer), projetos com vários arquivos. Ele também abre notebooks.

> [!teste] Teste rápido
> 1. Um colega baixou o seu projeto e recebeu `ModuleNotFoundError: No module named 'pandas'`. O que ele esqueceu?
>
> 2. Por que mandar o `requirements.txt` em vez da pasta `.venv`?
>
> *Respostas: 1) Criar e ativar o ambiente dele e rodar `pip install -r requirements.txt`. 2) A lista é um texto pequeno e serve em qualquer computador. A `.venv` é pesada e guarda caminhos do seu.*


# ===== 5.4-python-intermediario =====

---
sprint: 5
sprint_title: Ferramentas do desenvolvedor
cap: "5.4"
title: Python intermediário
fontes: ["54 Python intermediário"]
---

## Scripts com argumentos (argparse)

Um script `.py` que sempre abre `'tripleten_logo.jpeg'` só serve para essa imagem. Com `argparse`, quem roda o script no terminal escolhe:

```python
# image_rotator.py
import argparse
from PIL import Image

parser = argparse.ArgumentParser()
parser.add_argument('input_file', help='input file path')          # posicional
parser.add_argument('output_file', help='output file path')        # posicional
parser.add_argument('--angle', '-a', type=int, default=90,
                    help='rotação anti-horária (graus)')            # opcional
parser.add_argument('-i', '--info', action='store_true',
                    help='exibir tamanho da imagem')                # sinalizador
args = parser.parse_args()

im = Image.open(args.input_file)
if args.info:
    print('dimensões:', im.size)
im.rotate(args.angle).save(args.output_file)
```

```bash
python image_rotator.py logo.jpeg out.png --angle 180 -i
python image_rotator.py -h        # ajuda gerada a partir dos help=
```

| Tipo | Como se escreve | Regra |
|---|---|---|
| Posicional | `'input_file'` | Obrigatório, na ordem definida |
| Opcional | `'--angle', '-a'` | Pode vir em qualquer lugar, com o nome antes. Tem `default` |
| Sinalizador | `action='store_true'` | Sem valor. Presente = `True`, ausente = `False` |

## Escopo e argumentos de função

Escopo: **local** (dentro da função, tem prioridade), **global** (fora de funções), **integrado** (*built-in*: `print`, `len`, `slice`...).

| Argumento | Exemplo |
|---|---|
| Posicional | `trip_price(409, 35)` na ordem da definição |
| Nomeado | `trip_price(price=3.8, mpg=35, dist_miles=409)`, qualquer ordem |
| Misto | `trip_price(409, 35, price=3.8)`: posicionais **antes** dos nomeados |
| Padrão | `def f(loc_from='A')`: usado se ninguém passar outro |

## Dicas de tipo e mypy

**Dica de tipo** é uma anotação que diz o que a função espera receber (`text: str`) e o que devolve (`-> list`). Serve para quem lê o código não precisar adivinhar:

```python
def list_of_words(text: str, sep: str = " ") -> list:
    return text.split(sep)
```

O Python **não** confere os tipos ao rodar: `list_of_words("a b", sep=None)` funciona. O `mypy` é um programa à parte, que lê o arquivo **sem rodar** e avisa quando uma anotação não bate:

```bash
mypy list_of_words.py
# error: Argument "sep" has incompatible type "None"; expected "str"
```

> [!dica] Analista usa isso?
> Pouco. Num notebook, quase nunca. Você vai encontrar as dicas de tipo lendo código de outras pessoas, então basta saber ler. O mypy aparece em projetos grandes, com muita gente mexendo no mesmo código.

## Exceções: try / except / else / finally :alerta:

```desenho try-caminhos
Deu certo: try, else, finally. Deu erro: try, except, finally. O finally está no fim dos dois caminhos.
```

```python
im = None                                     # ainda não abriu nada
try:
    im = Image.open(args.input_file)          # tenta
except FileNotFoundError:
    print('arquivo não encontrado')           # erro específico primeiro
except Exception as error_msg:
    print(error_msg)                          # qualquer outro erro
else:
    print('funcionando sem problemas')        # só se NÃO deu erro
finally:                                      # SEMPRE roda
    if im is not None:                        # só fecha se chegou a abrir
        im.close()
```

> [!erro] Erro comum: fechar o que nunca abriu
> Se o arquivo não existe, o `Image.open` falha e a variável `im` não é criada. Um `im.close()` direto no `finally` daria um **segundo erro** (`NameError`). Por isso o `im = None` no começo e o `if` no fim.

> [!dica] finally é fechar a geladeira
> Você abre a geladeira procurando algo para beber. Achando ou não, fecha a porta. Em dados: fechar a conexão com o banco ou o arquivo, com erro ou sem erro.

## Módulos, pacotes e bibliotecas

**Módulo** é um arquivo `.py`. **Pacote** é uma pasta de módulos. **Biblioteca** é um conjunto de pacotes.

```python
# module.py
import re
def check_email(string: str):
    if re.match(r'[.\w]+@\w+[.]\w+', string):    # tem cara de e-mail?
        print('correto')

# myscript.py (mesma pasta)
from module import check_email      # melhor que "import *": deixa claro o que veio de onde
```

Aquele texto estranho é uma **expressão regular** (regex): um molde para reconhecer pedaços de texto. O `re.match` confere se o texto **começa** seguindo o molde. Com `ana.silva@gmail.com`:

| Pedaço | Aceita | No exemplo |
|---|---|---|
| `[.\w]+` | Um ou mais: letra, número, `_` ou ponto | `ana.silva` |
| `@` | O próprio @ | `@` |
| `\w+` | Uma ou mais letras, números ou `_` | `gmail` |
| `[.]` | Um ponto de verdade | `.` |
| `\w+` | Uma ou mais letras, números ou `_` | `com` |

Não precisa decorar agora: a regex completa, com todos os símbolos, está no [7.1](#c7-1).

### if \_\_name\_\_ == '\_\_main\_\_'

Serve para um arquivo ter **dois usos**: rodar sozinho e ser importado por outro. O Python guarda em `__name__` o jeito como o arquivo foi chamado:

| Como foi chamado | `__name__` vale | O bloco do `if` |
|---|---|---|
| `python module.py` | `'__main__'` | Roda |
| `import module` em outro arquivo | `'module'` | É ignorado |

```python
# no fim do module.py
if __name__ == '__main__':
    check_email('ana.silva@gmail.com')     # teste rápido: não roda quando alguém importa
```

Em notebook não faz falta. Em script `.py` é comum, então vale reconhecer.

## Programação orientada a objetos (classes)

Dicionários guardam dados, mas cada "personagem" vira uma cópia solta e as funções ficam separadas. Uma **classe** é um molde que junta **atributos** (dados) e **métodos** (funções).

```desenho forma-biscoito
A classe é a forma; cada objeto é um biscoito feito com ela. Saem da mesma forma, mas cada um tem o seu nome e a sua vida.
```

Você já usa classes sem perceber: `DataFrame` é uma classe, `df` é um objeto, `df.shape` é um atributo e `df.head()` é um método. Um analista raramente **escreve** uma classe, mas usa várias todo dia.

```python
class Knight:
    def __init__(self, name):         # roda ao criar o objeto
        self.name = name              # self = o próprio objeto
        self.health = 100
        self.knowledge = 20

    def heal(self, amount=20):        # método normal: usa self
        self.health += amount

arthur = Knight('Arthur')             # objeto (instância)
arthur.heal(10)                       # health = 110
arthur.health = 150                   # atributo pode ser alterado direto
```

Um **decorador** é a linha com `@` logo acima do `def`. É uma etiqueta que muda o jeito como a função é tratada. Nas classes, ele diz o que o método recebe primeiro:

| Tipo de método | Decorador | Primeiro parâmetro | Uso típico |
|---|---|---|---|
| Normal (de instância) | nenhum | `self` | Ler ou mudar dados do objeto |
| Estático | `@staticmethod` | nenhum | Função utilitária que mora na classe mas não usa nem o objeto nem a classe |
| De classe | `@classmethod` | `cls` | Jeito alternativo de **criar** objetos |

```python
class Stock:
    def __init__(self, ticker, amount, price):
        self.ticker, self.amount, self.price = ticker, amount, price

    @staticmethod
    def show_current_price(ticker):     # Stock.show_current_price('AAPL')
        ...

    @classmethod
    def from_string(cls, string):       # cria um Stock a partir de 'ABC 10 1.5'
        ticker, amount, price = string.split()   # split() sem argumento já separa por espaço
        return cls(ticker, int(amount), float(price))

abc = Stock.from_string('ABC 10 1.5')
```

**Herança:** a classe filha recebe tudo da classe pai e acrescenta o que é dela.

```python
class Character:
    def __init__(self, name):
        self.name = name
        self.health = 100

class Knight(Character):
    def __init__(self, name):
        super().__init__(name)     # roda o __init__ do pai
        self.damage = 25
```

## Arquivos (file I/O)

```python
with open('my_file.txt') as f:           # 'r' (leitura) é o padrão
    for line in f:
        print(line.rstrip())             # tira o \n do fim
```

```lado prefira
with :: abrir e fechar na mão
with open('my_file.txt') as f:
    texto = f.read()
---
f = open('my_file.txt')
texto = f.read()
f.close()
===
**Por quê:** o `with` fecha o arquivo sozinho, mesmo que dê erro no meio. Na mão, um erro antes do `f.close()` deixa o arquivo aberto.
```

| Leitura | Devolve |
|---|---|
| `f.read()` | O arquivo inteiro numa string |
| `f.readlines()` | Lista com uma string por linha (cada uma com `\n`) |
| `for line in f` | Uma linha por vez (bom para arquivos grandes) |

| Modo | Faz |
|---|---|
| `'r'` | Lê (padrão) |
| `'w'` | Cria ou **sobrescreve** |
| `'a'` | Acrescenta no fim (cria se não existir) |

```python
with open('output.txt', 'w') as f:
    f.writelines(['linha 1\n', 'linha 2\n'])
```

**ZIP:**

```python
from zipfile import ZipFile
with ZipFile('archive.zip', mode='a') as archive:
    archive.write('logs.txt')
    archive.printdir()                       # lista o conteúdo
with ZipFile('archive.zip') as archive:
    with archive.open('logs.txt') as f:
        print(f.read().decode())             # dentro do zip vem em bytes
```

## JSON e YAML

Formatos de texto para guardar e trocar dados estruturados. JSON é o padrão das APIs; YAML é mais fácil de ler (usado em arquivos de configuração).

| Função | Faz |
|---|---|
| `json.loads(texto)` | Texto JSON → objeto Python |
| `json.load(f)` | Arquivo JSON → objeto Python |
| `json.dumps(obj)` | Objeto Python → texto JSON |
| `json.dump(obj, f)` | Objeto Python → grava no arquivo |
| `yaml.dump(obj)` | Objeto Python → texto YAML |

Macete: o **s** no fim é de **s**tring.

```desenho json-ida-volta
O texto JSON é o que viaja pela internet. loads transforma o texto em dicionário; dumps faz o caminho de volta.
```

## APIs web

API é a "porta" que um sistema abre para outros programas pedirem dados. Você manda uma requisição para um **endpoint** (URL) e recebe a resposta, quase sempre em JSON.

```python
import requests

params = {'from': 'USD', 'to': 'GBP', 'amount': 20}
res = requests.get('https://api.frankfurter.app/latest', params=params)
res.json()                         # {'amount': 20.0, 'base': 'USD', 'rates': {'GBP': 15.36}}
res.headers['Content-Type']        # cabeçalhos da resposta

url = 'https://collectionapi.metmuseum.org/public/collection/v1/objects/437133'
requests.get(url).json()['artistDisplayName']      # 'Claude Monet'
```

Os parâmetros podem ir no dicionário `params` ou direto na URL (`?from=USD&to=GBP`). Algumas APIs exigem uma **chave de API** (um token, tipo senha), que vai numa variável de ambiente.

## Qualidade de código

- **pylint**: analisa estilo e dá nota de 0 a 10. Aponta ponto e vírgula sobrando, falta de linha final, falta de *docstring*.
- **docstring**: o texto entre `"""` logo abaixo do `def`, explicando o que a função faz.
- **pytest**: roda automaticamente as funções que começam com `test_`. Dentro delas, `assert` confere o resultado:

```python
def test_get_age_group():
    assert get_age_group(-1) == 'desconhecido'
    assert get_age_group(8) == 'crianças'
```

> [!teste] Teste rápido
> 1. Seu arquivo tem um teste dentro de `if __name__ == '__main__':`. Um colega escreve `import module`. O teste roda no computador dele?
>
> 2. Você recebeu o texto `'{"base": "USD"}'` e quer ler a moeda. Qual função usa antes?
>
> *Respostas: 1) Não. Quando o arquivo é importado, `__name__` vale `'module'`, e o bloco é ignorado. 2) `json.loads(texto)["base"]`: o `loads`, com s de string, transforma o texto em dicionário.*


# ===== 6.1-documentacao-e-erros =====

---
sprint: 6
sprint_title: Python em mais detalhes
cap: "6.1"
title: Documentação e mensagens de erro
fontes: ["61 Uso da documentação"]
---

## Lendo a documentação

Quando não lembrar como um método funciona, a documentação oficial tem a assinatura (os parâmetros e seus valores padrão), a explicação e exemplos.

```text
print(*objects, sep=' ', end='\n', file=None, flush=False)
```

Lendo essa linha: `print` aceita qualquer quantidade de objetos (`*objects`), separa com espaço (`sep=' '`) e termina com quebra de linha (`end='\n'`). Dá para mudar: `print('a', 'b', sep='-', end='!')` → `a-b!`.

Onde procurar: docs.python.org (Python), pandas.pydata.org (pandas), matplotlib.org, docs.scipy.org. No notebook, `help(função)` ou `função?` mostram a documentação ali mesmo.

## Lendo um erro (traceback) :alerta:

O traceback mostra o caminho até o erro. Leia **de baixo para cima**: a última linha diz o tipo de erro e a mensagem; a setinha `---->` aponta a linha do seu código.

```desenho traceback-leitura
Comece pela última linha: KeyError, a chave 'pão' não existe. Depois suba até a setinha, que mostra a linha do código.
```

| Erro | Causa | Exemplo |
|---|---|---|
| `SyntaxError` | Sintaxe errada | Faltou `:` ou parêntese |
| `IndentationError` | Indentação errada | Espaço sobrando antes de `print` |
| `NameError` | Nome não definido ou digitado errado | `print(sampl)` |
| `IndexError` | Posição que não existe numa lista ou string | `['olá', 'mundo'][6]` |
| `KeyError` | Chave que não existe num dicionário (ou coluna no pandas) | `df['colna']` |
| `TypeError` | Tipo errado para a operação | `'a' + 1` |
| `ValueError` | Tipo certo, valor impossível | `int('abc')` |

> [!erro] Erro comum: trocar IndexError e KeyError
> Lista usa posição, então a posição que falta dá `IndexError`. Dicionário usa chave, então a chave que falta dá **`KeyError`**. Coluna de DataFrame também é chave: nome errado dá `KeyError`.

> [!relembrando] try / except
> O `try` roda um código que pode dar erro; se der, o `except` pega o erro e o programa segue em vez de parar. Ex.: `float('abc')` dentro de um `try` cai no `except ValueError`. Começou no [1.2](#c1-2) e foi a fundo no [5.4](#c5-4).

> [!teste] Teste rápido
> 1. A última linha do erro é `KeyError: 'idade'`, e o código era `df['idade']`. O que você confere primeiro?
>
> 2. `int('12 anos')` dá `TypeError` ou `ValueError`?
>
> *Respostas: 1) Os nomes das colunas, com `df.columns`: pode ser maiúscula, acento ou espaço sobrando. 2) `ValueError`: o tipo está certo (texto), o conteúdo é que não vira número.*


# ===== 6.2-python-em-mais-detalhes =====

---
sprint: 6
sprint_title: Python em mais detalhes
cap: "6.2"
title: Dicionários, funções e Series a fundo
fontes: ["62 Python em mais detalhes"]
---

Três temas do Sprint 2, agora com mais detalhe.

> [!relembrando] O básico em 30 segundos
> - **Dicionário** guarda pares de chave e valor: em `precos = {'leite': 4.5}`, `precos['leite']` dá 4.5. ([2.2](#c2-2))
> - **Função** é um bloco com nome: recebe **parâmetros**, faz a conta e entrega com `return`. ([2.3](#c2-3))
> - **DataFrame** é a tabela; **Series** é uma coluna dela, como `df['genre']`. ([2.4](#c2-4))

## Percorrendo um dicionário

```python
financial_info = {'American Express': 93.23, 'Boeing': 178.44, 'Nike': 97.99}

for key in financial_info.keys():          # só as chaves (é o padrão do "for key in dic")
    print(key)
for value in financial_info.values():      # só os valores
    print(value)
for key, value in financial_info.items():  # os dois juntos
    print(key, value)
```

Precisa da chave e do valor:

```lado prefira
.items() :: buscar pela chave
for key, value in financial_info.items():
    print(key, value)
---
for key in financial_info:
    print(key, financial_info[key])
===
**Por quê:** o valor já vem na mão, com nome próprio. No outro jeito você volta ao dicionário a cada volta do ciclo.
```

Precisa só do total:

```lado prefira
sum() nos valores :: somar no for
total = sum(financial_info.values())
---
total = 0
for value in financial_info.values():
    total += value
===
**Por quê:** é o mesmo `sum()` das listas, porque `.values()` entrega os valores em fila. Funciona também com `max()` e `min()`.
```

## Estruturas aninhadas

**Dicionário de listas:** cada chave guarda uma lista.

```python
bus_schedule = {
    '72': ['8:00', '12:00', '17:30'],
    '26': ['9:30', '15:00'],
}
for route, times in bus_schedule.items():   # os nomes route e times são livres
    for time in times:
        print(f'Linha {route} - Partida {time}')
    earliest = times[0]                     # primeiro horário da linha
```

**Lista de dicionários:** funciona como uma tabela, cada dicionário é uma linha e as chaves são as colunas. É o formato que as APIs costumam devolver.

```desenho dicts-tabela
Cada dicionário vira uma linha, e cada chave vira uma coluna. Por isso o pd.DataFrame aceita a lista direto.
```

```python
movies_table = [
    {'movie_name': 'The Shawshank Redemption', 'year': 1994, 'rating': 9.111},
    {'movie_name': 'The Godfather', 'year': 1972, 'rating': 8.730},
]
movies_table[1]['movie_name']     # linha 1, coluna 'movie_name'

total_order = 0
for item in order:
    if item['category'] == 'pizza':
        total_order += item['price'] * item['quantity']

pd.DataFrame(movies_table)        # vira DataFrame direto
```

## Funções: parâmetros e retornos

Parâmetro com valor padrão é **opcional**; sem padrão é **obrigatório**. Os obrigatórios vêm antes na definição.

```python
def filter_by_genre(data, genre='drama'):
    filtered_result = []
    for row in data:
        if genre in row[3]:              # 'drama' in 'drama, crime' → True
            filtered_result.append(row)
    return filtered_result
```

**Vários `return`:** a função para no primeiro `return` que alcançar.

```python
def omelet(eggs_number=2):
    if eggs_number > 0:
        return 'A omelete está pronta! Ovos usados: ' + str(eggs_number)
    else:
        return 'Como fazer uma omelete sem ovos?'
    print('Eu nunca serei impressa :(')     # código depois de return não roda
```

**Devolver vários valores:** separe por vírgula. O Python devolve uma **tupla**, que você desempacota na mesma ordem:

```python
def find_area_and_perim(side1, side2):
    area = side1 * side2
    perimeter = 2 * (side1 + side2)
    return area, perimeter

find_area_and_perim(2, 3)                       # (6, 10)
rec_area, rec_perimeter = find_area_and_perim(7, 3)    # 21 e 20
```

## Series a fundo

Uma Series é uma coluna solta: valores mais um índice. Atributos úteis: `.name` (nome da coluna) e `.size` (quantidade de elementos).

| Quero | `.loc` | Abreviado |
|---|---|---|
| Um elemento | `s.loc[7]` | `s[7]` |
| Vários | `s.loc[[5, 7, 10]]` | `s[[5, 7, 10]]` |
| Fatia | `s.loc[5:10]` (inclui o 10) | `s[5:10]` (não inclui o 10) |

**Filtro numa Series:** a condição gera uma Series de `True`/`False`; colocada entre colchetes, filtra.

```python
total_play = df['total play']
lower_20 = total_play < 20        # máscara booleana
total_play[lower_20]              # só os valores < 20 (Series)
df[lower_20]                      # a mesma máscara filtra o DataFrame inteiro
```

## Estatística descritiva com pandas :grafico:

```python
df['total_play'].max()                               # o valor
df[df['total_play'] == df['total_play'].max()]       # a linha inteira desse valor

df_drop_skip = df[df['total_play'] > 30]             # tira as músicas puladas
df['total_play'].median(), df_drop_skip['total_play'].median()   # 21.3 → 202.0
df['total_play'].mean(), df_drop_skip['total_play'].mean()       # 99.7 → 206.1
```

> [!dica] Limpar aproxima média e mediana
> Com as músicas puladas (poucos segundos), a mediana era 21 e a média 100: distribuição bem assimétrica. Tirando os pulos, as duas ficam perto de 200. Filtrar o que não interessa muda a conclusão.

> [!teste] Teste rápido
> 1. O que `omelet(0)` devolve, e o `print` do fim aparece na tela?
>
> 2. Numa Series com índice 0, 1, 2, 3..., quantos elementos vêm em `s.loc[5:10]` e em `s[5:10]`?
>
> *Respostas: 1) Devolve 'Como fazer uma omelete sem ovos?'. O `print` nunca aparece: a função já parou no `return`. 2) `s.loc[5:10]` traz 6 (inclui o 10); `s[5:10]` traz 5 (para antes do 10).*


# ===== 7.1-dados-da-web =====

---
sprint: 7
sprint_title: SQL e dados externos
cap: "7.1"
title: Extraindo dados da web
fontes: ["71 Extraindo dados de recursos online"]
---

## Web scraping

Coletar dados de sites para enriquecer uma análise. Ex.: você desconfia que a loja vende mais em dia de chuva e cruza as vendas com dados do clima. Também se chama *web mining* ou *parsing*. Dá para coletar conteúdo (texto, tabelas), estrutura (links) e comportamento de usuários.

- **HTML:** a linguagem da página.
- **Navegador:** o programa que mostra o HTML.
- **HTTP/HTTPS:** as regras de transferência. O **S** é de *secure* (criptografado).

## Requisições: GET e POST :loja:

| | `requests.get()` | `requests.post()` |
|---|---|---|
| Para quê | **Pedir** uma página ou dados | **Enviar** dados (preencher formulário, login) |
| Parâmetros | Vão na URL (`?busca=galaxy`) | Vão no corpo da requisição, escondidos |

```python
import requests
req = requests.get('https://loja.com/ofertas', params={'busca': 'galaxy'})
req.status_code     # 200
req.text            # o HTML em texto
```

| Código | Significa |
|---|---|
| 200 | Deu certo |
| 404 | Página não encontrada |
| 500 | Erro no servidor |

```desenho web-garcom
A requisição é um pedido no restaurante: o requests leva o pedido ao servidor, que devolve um código (200, 404, 500) e o HTML.
```

## Lendo HTML

```html
<p class="produto">Galaxy S25</p>
```

`<p` abre a tag, `class="produto"` é um atributo, `Galaxy S25` é o conteúdo, `</p>` fecha. Tags ficam umas dentro das outras, formando uma árvore.

| Tag | É |
|---|---|
| `<html>`, `<head>`, `<body>` | Página, bastidores, o que aparece |
| `<title>` | Nome na aba do navegador |
| `<div>`, `<span>` | Caixas para agrupar (bloco / trecho de linha) |
| `<h1>` a `<h6>`, `<p>` | Títulos e parágrafos |
| `<a href="...">` | Link |
| `<img src="...">` | Imagem |
| `<ul>`, `<ol>`, `<li>` | Listas e itens |
| `<table>`, `<tr>`, `<th>`, `<td>` | Tabela, linha, cabeçalho, célula |

`id` identifica **um** elemento único; `class` marca um **grupo** de elementos. Para achar as tags de um site: F12 ou botão direito → Inspecionar.

## Expressões regulares (regex) :lupa:

Padrões para achar pedaços de texto. Módulo `re`.

| Método | Faz | Devolve |
|---|---|---|
| `re.search(padrão, texto)` | Acha a **primeira** ocorrência | Objeto; use `.group()`. `None` se não achar |
| `re.findall(padrão, texto)` | Acha **todas** | Lista (vazia se nada) |
| `re.split(padrão, texto)` | Corta onde o padrão aparece | Lista |
| `re.sub(padrão, novo, texto)` | Troca o padrão | String nova |

| Símbolo | Significa | Exemplo |
|---|---|---|
| `[abc]` | Um caractere da lista | `[ao]` → a ou o |
| `[^a]` | Qualquer um **menos** esses | |
| `[0-9]`, `[A-Za-z]` | Faixa | |
| `.` | Qualquer caractere (menos quebra de linha) | `c.sa` → casa, cosa |
| `\d` | Dígito | |
| `\w` | Letra, dígito ou `_` | |
| `?` | 0 ou 1 vez | `cores?` → cor, cores |
| `+` | 1 ou mais | `\d+` |
| `*` | 0 ou mais | |
| `^` / `$` | Começo / fim do texto | |
| `\$`, `\.` | O símbolo literal | |

```python
import re
t = 'Leite integral: R$4,23, Manteiga sem sal: R$12,90'
re.findall(r'R\$\d+,\d+', t)        # ['R$4,23', 'R$12,90']
re.findall(r'Galaxy[A-Za-z0-9 -]*', texto)   # nome completo dos Galaxy
```

> [!dica] Montando o padrão
> Pense em quais caracteres o que você quer **pode** ter e coloque todos nos colchetes. O caractere que marca o fim (a vírgula, o `:`) fica de fora, e é ele que faz o padrão parar.
> Acentos: use `[A-Za-zÀ-ÿ]`. O `r` antes das aspas evita que o Python confunda as barras.

> [!erro] Hífen e [A-z]
> - Hífen no meio dos colchetes vira intervalo: `[0-9 -9]` aceita símbolos estranhos. Ponha o hífen no **começo ou no fim**: `[A-Za-z0-9 -]`.
> - `[A-z]` inclui `[ ] ^ _` e outros símbolos que ficam entre o Z e o a. Use `[A-Za-z]`.

## BeautifulSoup

Em vez de caçar padrões no texto, navega pela estrutura do HTML.

```python
from bs4 import BeautifulSoup
soup = BeautifulSoup(req.text, 'lxml')      # 'lxml' é o analisador (parser)

soup.find('h2')                              # primeira tag h2
soup.find_all('p')                           # lista com todas
soup.find('h2').text                         # só o conteúdo
soup.find_all('p', attrs={'class': 'produto'})   # filtra por classe ou id
soup.find('a')['href']                       # valor de um atributo
```

**Tabela do site para DataFrame:**

```python
table = soup.find('table', attrs={'id': 'precos'})
heading = [th.text for th in table.find_all('th')]
content = []
for row in table.find_all('tr'):
    if not row.find_all('th'):                       # pula o cabeçalho
        content.append([td.text for td in row.find_all('td')])
df = pd.DataFrame(content, columns=heading)
```

> [!erro] Lista de listas vira linha, não coluna
> `pd.DataFrame([nomes, precos], columns=['name', 'price'])` dá erro: cada lista interna virou uma **linha**. Monte por colunas: `pd.DataFrame({'name': nomes, 'price': precos})`.
> Lembre também que `.text` devolve string: converta o preço com `pd.to_numeric`.

> [!comp] Regex × BeautifulSoup
> Regex procura **padrões de texto** (preço, e-mail). BeautifulSoup procura pela **estrutura** (a tabela de id tal). Na prática se completam: o BeautifulSoup acha a tag e a regex limpa o texto.

## APIs e JSON

Quando o site oferece uma API, é melhor que raspar HTML: você pede os dados direto e recebe JSON organizado.

```python
params = {'categoria': 'celular', 'limite': 2}
response = requests.get('https://api.loja.com/produtos', params=params)
dados = response.json()           # já vira lista/dicionário Python
pd.DataFrame(dados)               # lista de dicionários → DataFrame
```

| JSON | Python |
|---|---|
| `{ }` | dicionário |
| `[ ]` | lista |
| `"texto"` (sempre aspas duplas) | str |
| `true` / `false` | True / False |
| `null` | None |

`json.loads(texto)` converte texto JSON em Python; `json.dumps(obj)` faz o contrário. Mais detalhes em [5.4](#c5-4).


# ===== 7.2-sql-basico =====

---
sprint: 7
sprint_title: SQL e dados externos
cap: "7.2"
title: SQL básico, filtros e agregações
fontes: ["72 SQL como ferramenta de dados"]
---

## Banco de dados relacional :banco:

O banco é um conjunto de tabelas.

| Tabela | Banco de dados |
|---|---|
| Coluna | Campo |
| Linha | Registro |
| Célula | Célula |

A **chave primária (PK)** identifica cada registro: nunca se repete e nunca fica vazia. Pode ser uma coluna (número do funcionário) ou várias juntas (**chave composta**), desde que a combinação seja única.

## SELECT, FROM, WHERE :funil:

```sql
SELECT name, author        -- quais COLUNAS mostrar
FROM books                 -- de qual TABELA
WHERE pages > 700;         -- quais LINHAS manter
```

É o `books.query('pages > 700')[['name', 'author']]` do pandas. `SELECT *` traz todas as colunas.

```desenho where-peneira
O WHERE tira as linhas que não passam (Carrie e Coraline têm menos de 700 páginas). O SELECT escolhe as colunas que aparecem.
```

> [!erro] O que muda em relação ao Python
> - Igualdade é **um** `=`, não `==`.
> - Texto e data só com **aspas simples**: `'Stephen King'`, `'2013-01-01'`.
> - Comentário é `--`, não `#`.
> - Diferente pode ser `!=` ou `<>`.

| Operador | Exemplo |
|---|---|
| `=`, `!=`, `<>`, `>`, `<`, `>=`, `<=` | `WHERE pages > 1000` |
| `AND`, `OR`, `NOT` | `WHERE author = 'Stephen King' AND NOT genre = 'Thriller'` |
| `BETWEEN a AND b` | `WHERE date_pub BETWEEN '1996-01-01' AND '2000-12-31'` (inclui os limites) |
| `IN (...)` / `NOT IN (...)` | `WHERE genre IN ('Humor', 'Fantasy')` |

```lado prefira
IN :: vários OR
SELECT name FROM books
WHERE genre IN ('Humor', 'Fantasy');
---
SELECT name FROM books
WHERE genre = 'Humor'
   OR genre = 'Fantasy';
===
**Por quê:** é o `isin()` do SQL. Cresce com mais um item na lista, e você escapa da armadilha do `AND` com `OR` explicada a seguir.
```

> [!regra] AND antes de OR
> Como no Python, o `AND` é resolvido antes. Use parênteses:
> ```sql
> WHERE (author = 'Stephen King' OR author = 'Dean Koontz')
>   AND pages > 700
> ```

## Funções de agregação

Transformam muitas linhas num número só. `AS` dá um apelido para a coluna do resultado.

```sql
SELECT COUNT(*) AS cnt,
       COUNT(publisher_id) AS pub_cnt,
       COUNT(DISTINCT publisher_id) AS pub_uniq
FROM books;                     -- 30 | 28 | 19
```

| SQL | pandas | Conta |
|---|---|---|
| `COUNT(*)` | `len(df)` | Todas as linhas |
| `COUNT(col)` | `df['col'].count()` | Só as não vazias (ignora NULL) |
| `COUNT(DISTINCT col)` | `df['col'].nunique()` | Valores diferentes |
| `SUM(col)` | `.sum()` | Soma (só números) |
| `AVG(col)` | `.mean()` | Média (só números) |
| `MIN(col)` / `MAX(col)` | `.min()` / `.max()` | Funciona com número, data e texto |

O `WHERE` filtra primeiro, a função calcula depois: `SELECT SUM(pages) FROM books WHERE author = 'Dean Koontz'`.

## CAST: converter tipos

Número guardado como texto (`'4.2'`) não aceita `AVG`. Converta na própria consulta:

```sql
SELECT AVG(CAST(rating AS real)) AS average FROM books;   -- jeito por extenso
SELECT AVG(rating::real) AS average FROM books;           -- jeito curto do PostgreSQL
```

A conversão vale só para aquela consulta; a tabela não muda. Funciona no `SELECT`, dentro de funções e no `WHERE` (`WHERE rating::real > 4.3`).

| Tipo PostgreSQL | O que guarda | Python |
|---|---|---|
| `integer` | Inteiro | `int` |
| `real` | Decimal (até 6 casas) | `float` |
| `numeric` | Decimal exato (use no `ROUND`) | |
| `varchar(n)` | Texto com até n caracteres | `str` |
| `text` | Texto de qualquer tamanho | `str` |
| `date` | Data | `date` |
| `timestamp` | Data e hora | `datetime` |
| `boolean` | `TRUE`, `FALSE` ou `NULL` | `bool` |

> [!erro] Duas pegadinhas
> - `CAST('4.43' AS integer)` dá erro: texto com decimal vira `real`, não `integer`.
> - `7 / 2` dá **3** no SQL (inteiro dividido por inteiro corta as casas). Use `CAST(7 AS real) / 2` → 3.5.

## Operadores de texto e contas

| Operador | Exemplo | Resultado |
|---|---|---|
| `\|\|` | `'Leite' \|\| ' integral'` | `'Leite integral'` (concatena) |
| `%` | `7 % 2` | 1 |
| `^` | `2 ^ 3` | 8 |
| `ROUND(x, n)` | `ROUND(price::numeric, 1)` | Arredonda |
| `ABS(x)` | `ABS(-5)` | 5 |


# ===== 7.3-sql-avancado =====

---
sprint: 7
sprint_title: SQL e dados externos
cap: "7.3"
title: Agrupamento, datas, subconsultas e janelas
fontes: ["73 Funcionalidades avançadas para SQL", "72 SQL como ferramenta de dados"]
---

## GROUP BY :caixa:

Calcula uma agregação **para cada grupo**, como o `groupby` do pandas.

```sql
SELECT author, COUNT(name) AS cnt
FROM books
GROUP BY author;
```

```python
books.groupby('author')['name'].count()      # mesma coisa no pandas
```

Várias colunas: `GROUP BY author, genre` (cada combinação vira um grupo). Várias funções: separe por vírgula no `SELECT`.

> [!regra] As duas regras de ouro
> 1. Toda coluna solta no `SELECT` (fora de função) tem que estar no `GROUP BY`. Atalho: copie tudo do SELECT para o GROUP BY, menos as funções.
> 2. Função de agregação nunca vai dentro do `GROUP BY`.

## ORDER BY, LIMIT e HAVING

```sql
SELECT author, COUNT(name) AS name_cnt
FROM books
WHERE pages > 500                 -- 1º filtra LINHAS
GROUP BY author
HAVING COUNT(name) > 1            -- 2º filtra GRUPOS
ORDER BY name_cnt DESC, author    -- ordena (desempate pelo nome)
LIMIT 3;                          -- só as 3 primeiras
```

- `ORDER BY` é crescente (`ASC`) por padrão; `DESC` vem logo depois da coluna.
- `LIMIT` sem `ORDER BY` pega linhas em qualquer ordem. Com `ORDER BY ... DESC`, vira um "top N".

| | WHERE | HAVING |
|---|---|---|
| Filtra | Linhas, **antes** de agrupar | Grupos, **depois** de agrupar |
| Usa | Colunas da tabela | Resultado de funções (`COUNT(name) > 1`) |
| `COUNT()` dentro | Erro | É para isso que ele serve |

Só há um caso em que os dois funcionam: o filtro é numa coluna que está no `GROUP BY`.

```lado prefira
WHERE :: HAVING
SELECT author, COUNT(name)
FROM books
WHERE author != 'Stephen King'
GROUP BY author;
---
SELECT author, COUNT(name)
FROM books
GROUP BY author
HAVING author != 'Stephen King';
===
**Por quê:** o `WHERE` tira as linhas antes, e o banco agrupa menos coisa. Se o filtro usa uma conta, como `COUNT(name) > 1`, só o `HAVING` serve.
```

## Ordem de execução

Você **escreve** numa ordem, o banco **executa** em outra:

```desenho ordem-execucao-sql
```

```fluxo
FROM / JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
```

> [!erro] Apelido no WHERE ou no HAVING
> O apelido (`AS name_cnt`) nasce no `SELECT`, que roda **depois** do WHERE e do HAVING. Lá ele ainda não existe: repita a expressão (`HAVING COUNT(name) > 1`). No `ORDER BY` o apelido funciona.

## Datas: EXTRACT e DATE_TRUNC :calendario:

| | `EXTRACT(MONTH FROM log_on)` | `DATE_TRUNC('month', log_on)` |
|---|---|---|
| Faz | Recorta **uma peça** | Corta tudo **abaixo** do nível |
| `2019-03-25 14:30:46` vira | `3` (um número) | `2019-03-01 00:00:00` (uma data) |
| Escrita | Peça sem aspas, separada por `FROM` | Nível entre aspas, separado por vírgula |
| Use para | Comparar "dia 1 × dia 15", "segunda × sábado" | Linha do tempo, agrupar por mês/semana/hora |

Peças do `EXTRACT`: `YEAR`, `QUARTER`, `MONTH`, `WEEK`, `DAY`, `DOY` (dia do ano), `ISODOW` (segunda = 1, domingo = 7), `HOUR`, `MINUTE`.

Níveis do `DATE_TRUNC`: `'year'`, `'quarter'`, `'month'`, `'week'` (volta para a segunda), `'day'`, `'hour'`, `'minute'`...

> [!erro] A anomalia do dia 1
> Compras de 1º de junho a 1º de julho. `GROUP BY EXTRACT(DAY ...)` mostrou o dia 1 com quase o dobro dos outros (1989). Não era pico: o EXTRACT juntou **1º de junho** (961) e **1º de julho** (1028) no mesmo grupo. Com `DATE_TRUNC('day', ...)` cada data fica separada. Resultado estranho é motivo para investigar, não para concluir.

Data guardada como texto: converta antes (`date_upd::timestamp`).

| SQL | pandas |
|---|---|
| `EXTRACT(MONTH FROM col)` | `df['col'].dt.month` |
| `DATE_TRUNC('hour', col)` | `df['col'].dt.floor('h')` |
| `DATE_TRUNC('month', col)` | `df['col'].dt.to_period('M')` |

## Subconsultas

Uma consulta dentro de outra. Leia **de dentro para fora**.

| Onde | Vira | Regra |
|---|---|---|
| `FROM (...) AS sub` | Uma tabela | Precisa de nome; chame as colunas como `sub.coluna` |
| `WHERE col = (...)` | Um valor | A interna devolve 1 linha só |
| `WHERE col IN (...)` | Uma lista | Várias linhas, mas 1 coluna só |

```sql
-- média de avaliações por gênero: função dentro de função não pode,
-- então conta numa consulta e tira a média na outra
SELECT AVG(sub.count_rating) AS avg_count_rating
FROM (SELECT COUNT(rating) AS count_rating
      FROM books
      GROUP BY genre) AS sub;

-- livros acima da média de páginas
SELECT name, pages
FROM books
WHERE pages > (SELECT AVG(pages) FROM books);

-- livros de 3 editoras pelo nome (a tabela books só tem o id)
SELECT name FROM books
WHERE publisher_id IN (SELECT publisher_id FROM publisher
                       WHERE name IN ('Knopf', 'Collins', 'Crown'));
```

> [!erro] Subconsulta com =
> Se a interna devolve mais de uma linha, `=` dá erro ("more than one row returned"). Use `IN`.

## Funções de janela (OVER)

Calculam uma agregação **sem juntar as linhas**: o resultado aparece ao lado de cada linha.

```desenho group-vs-over
```

```sql
SELECT author_id, name, price,
       price / SUM(price) OVER (PARTITION BY author_id) AS ratio
FROM books_price;
```

| | GROUP BY | OVER |
|---|---|---|
| Linhas no resultado | Uma por grupo | Todas continuam |
| Outras colunas no SELECT | Precisam estar no GROUP BY | Livres |

Anatomia: `FUNÇÃO() OVER (PARTITION BY ... ORDER BY ... ROWS BETWEEN ...)`. Tudo dentro do `OVER` é opcional; `OVER ()` vazio usa a tabela toda.

| Parte | Responde | Exemplo |
|---|---|---|
| `PARTITION BY` | Quais grupos? (o "por" do enunciado) | "do autor" → `PARTITION BY author_id` |
| `ORDER BY` | Em que ordem percorrer? | `ORDER BY date_pub` |
| `ROWS BETWEEN` | Quantas linhas entram na conta? | `UNBOUNDED PRECEDING AND CURRENT ROW` |

**Soma acumulada:**

```sql
SUM(pages) OVER (PARTITION BY author_id ORDER BY date_pub
                 ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
```

`PRECEDING` = linhas acima, `FOLLOWING` = abaixo, `UNBOUNDED` = até a borda, `CURRENT ROW` = a atual. `ROWS BETWEEN 1 PRECEDING AND CURRENT ROW` é uma janela móvel de 2 linhas.

**Funções que só existem com OVER** (precisam de `ORDER BY` dentro):

| Função | Faz |
|---|---|
| `RANK()` | Posição no grupo; empate divide a posição e **pula** a próxima (1, 1, 3) |
| `DENSE_RANK()` | Empate não pula (1, 1, 2) |
| `ROW_NUMBER()` | Nunca empata (1, 2, 3) |
| `NTILE(n)` | Divide em n faixas com a mesma **quantidade** de linhas (não pelo valor) |
| `LAG(col)` / `LEAD(col)` | Valor da linha de cima / de baixo. O primeiro `LAG` é `NULL` |

```sql
receita - LAG(receita) OVER (ORDER BY mes) AS diferenca   -- variação mês a mês
```

> [!erro] Janela no WHERE
> A janela roda junto com o `SELECT`, depois do `WHERE`. Por isso `WHERE SUM(price) OVER (...) > 10` dá erro. Para filtrar pelo resultado, coloque a consulta numa subconsulta e filtre por fora. E a janela só enxerga as linhas que sobraram do `WHERE`.

> [!ex] Os dois ORDER BY
> O `ORDER BY` de **dentro** do OVER define a ordem da conta. O de **fora** define a ordem em que as linhas aparecem no resultado.

## Traduzindo o enunciado

| Se o enunciado diz | Vira |
|---|---|
| "o número de", "quantos" | `COUNT()` |
| "únicos", "diferentes" | `COUNT(DISTINCT col)` |
| "o total", "a soma" | `SUM()` |
| "a média" | `AVG()` |
| "o maior", "o menor" | `MAX()` / `MIN()` |
| "por dia", "para cada loja" | `GROUP BY` |
| "que custam mais de" | `WHERE` |
| "cujo total seja maior que" | `HAVING` |
| "nomeie como" | `AS` |
| "os 5 maiores" | `ORDER BY ... DESC LIMIT 5` |

> [!dica] O truque do "por"
> O que vem depois do "por" é a **caixa** (GROUP BY). O que você quer saber de cada caixa é a **conta** (a função). "Número de transações por dia" → `COUNT(id_transaction)` + `GROUP BY dia`.

> [!erro] "Leites e manteigas" é OR
> Em português, "e" junta as listas. O WHERE olha **uma linha por vez**, e nenhum produto é leite e manteiga ao mesmo tempo:
> `WHERE (category = 'milk' AND price > 17) OR (category = 'butter' AND price > 9)`

**Checklist de erros que já apareceram:**

- Vírgula entre condições do WHERE (use AND/OR).
- Apelido no WHERE ou HAVING.
- Coluna solta no SELECT fora do GROUP BY.
- `DISTINCT col` sozinho quando o enunciado pede "número de" (é `COUNT(DISTINCT col)`).
- Subconsulta de várias linhas com `=` (use IN).
- Data guardada como texto (converta com `::date` ou `::timestamp`).


# ===== 7.4-relacionamento-entre-tabelas =====

---
sprint: 7
sprint_title: SQL e dados externos
cap: "7.4"
title: Relacionamento entre tabelas e JOINs
fontes: ["74 Relacionamento entre tabelas", "72 SQL como ferramenta de dados"]
---

## O banco da loja :loja:

Os exemplos deste capítulo e do 7.6 usam o banco de uma rede de lojas. São 4 tabelas:

| Tabela | Uma linha é | Colunas principais |
|---|---|---|
| `products` | um produto | `id_product`, `name`, `category`, `weight` |
| `stores` | uma loja | `id_store`, `name_store` |
| `products_stores` | o preço de um produto numa loja, numa coleta | `id_product`, `id_store`, `price`, `date_upd` |
| `transactions` | um produto dentro de uma compra | `id_transaction`, `id_product`, `id_store`, `date` |

Os exemplos de livros (`books`, `author`, `genre`) são de outro banco, o de uma livraria.

## Chaves e diagrama ER

- **PK (chave primária):** o "CPF" de cada linha. Nunca repete, nunca fica vazia.
- **FK (chave estrangeira):** uma coluna que guarda a PK de **outra** tabela. Pode repetir. O `author_id` é PK em `author` e FK em `books`.

O **diagrama ER** (entidade-relacionamento) é o mapa dessas ligações: cada caixa é uma tabela (nome no topo, colunas embaixo, PK marcada com chave 🔑), e as linhas mostram quem se liga a quem. "Pé de galinha" na ponta da linha = lado "muitos".

| Relacionamento | Exemplo | Como se monta |
|---|---|---|
| Um para um | Funcionário ↔ conta de pagamento | Raro; separa dados sensíveis |
| Um para muitos | Um autor → vários livros | A FK fica no lado "muitos" (books) |
| Muitos para muitos | Livros ↔ autores; lojas ↔ produtos | Precisa de uma **tabela no meio** (`products_stores`) |

Desenhar o banco é trabalho do engenheiro de dados. O analista lê o diagrama para achar onde está cada informação.

> [!ex] Por que dividir as tabelas
> Na `products_data_all`, o nome e a categoria de cada produto se repetiam em toda linha. Dividido: `products` (cada produto uma vez), `stores` (cada loja uma vez) e `products_stores` (só o que muda: o preço em cada loja e data). A PK de `products_stores` é composta: `id_product + id_store + date_upd`.

## Deduzindo uma ligação

Nem toda ligação aparece como linha no diagrama. Pense no mercado: o cupom :recibo: do caixa diz o que você comprou, mas o preço está na etiqueta :etiqueta: da prateleira, que muda de dia para dia.

```desenho cupom-etiqueta
O cupom (transactions) não tem preço. A etiqueta (products_stores) tem. Elas se ligam por produto, loja e dia.
```

Para "quanto o cliente pagou numa compra?":

1. O que eu quero? O preço, que só existe em `products_stores`.
2. O que eu tenho? `transactions`: produto, loja e data.
3. Tem linha ligando as duas? Não.
4. Quais colunas têm o **mesmo significado** nas duas? Produto, loja e data (com nomes diferentes: `date` e `date_upd`).
5. O formato bate? `date` tem hora da compra (14:37); `date_upd` tem hora da coleta (08:00). Converta as duas para dia: `::date`.
6. Teste com um caso e confira se a quantidade de linhas não mudou.

```sql
FROM transactions
LEFT JOIN products_stores
  ON products_stores.id_product = transactions.id_product
 AND products_stores.id_store   = transactions.id_store
 AND products_stores.date_upd::date = transactions.date::date
```

> [!erro] Ligação deduzida pode falhar
> Sem coleta de preço no dia, a compra fica sem preço. Com duas coletas no dia, a compra aparece **duas vezes** e a soma infla. Conte as linhas antes e depois do JOIN.

```desenho join-duplica
Antes: 2 compras. Depois do JOIN: 3 linhas, porque o leite teve duas coletas de preço no mesmo dia.
```

## INNER JOIN

Junta duas tabelas pela coluna em comum e traz **só as linhas que têm par nos dois lados** (a interseção).

```sql
SELECT books.name, author.first_name, author.last_name
FROM books
INNER JOIN author ON author.author_id = books.author_id;
```

- `ON` diz a regra da ligação.
- `tabela.coluna`: as duas têm `author_id`, então o SQL precisa saber de qual.
- No INNER a ordem das tabelas não muda o resultado.
- Apelidos ajudam: `FROM books AS b JOIN author AS a ON a.author_id = b.author_id`.

> [!erro] JOIN pode multiplicar linhas
> Se um id aparece duas vezes do outro lado, a linha da esquerda aparece duas vezes. Somar depois conta em dobro. Para contar compras depois de um JOIN que repetiu linhas: `COUNT(DISTINCT id_transaction)`. Se as linhas repetidas forem 100% iguais, `SELECT DISTINCT` resolve.

## LEFT JOIN e RIGHT JOIN

| JOIN | Traz |
|---|---|
| `INNER` | Só quem tem par nos dois lados |
| `LEFT` | **Toda** a tabela do `FROM` (esquerda) + o par da direita, se houver; sem par vira `NULL` |
| `RIGHT` | **Toda** a tabela do `JOIN` (direita) + o par da esquerda |

```desenho joins-venn
```

```sql
SELECT ...
FROM author                 -- ESQUERDA: vem inteira
LEFT JOIN books             -- DIREITA
  ON books.author_id = author.author_id;
```

`author LEFT JOIN books` → 33 linhas: todos os autores, os sem livro com `NULL`. `books LEFT JOIN author` → 30 linhas: um por livro. **No LEFT e no RIGHT, a ordem importa.**

`A RIGHT JOIN B` é o mesmo que `B LEFT JOIN A`. No mercado quase todo mundo usa só o LEFT, deixando a tabela principal no `FROM`.

> [!dica] Qual tabela vai no FROM?
> Pergunte: "de qual tabela eu preciso de **todas** as linhas?". Ela vai no `FROM`, e a outra no `LEFT JOIN`.

## Achando o que falta: LEFT JOIN + IS NULL :lupa:

```sql
-- produtos que nunca foram vendidos na loja 3
SELECT DISTINCT products.name
FROM products
LEFT JOIN (SELECT DISTINCT id_product
           FROM transactions
           WHERE id_store = 3) AS subquery
  ON subquery.id_product = products.id_product
WHERE subquery.id_product IS NULL;
```

Quem ficou com `NULL` do lado direito é quem não tem par. No dia a dia: clientes que nunca compraram, produtos sem venda no mês, pedidos sem pagamento.

## Vários JOINs

Cada JOIN traz mais uma tabela para dentro do resultado, de cima para baixo:

```sql
SELECT books.name, author.last_name, genre.name AS genre_name
FROM books
INNER JOIN author ON author.author_id = books.author_id
INNER JOIN genre  ON genre.genre_id   = books.genre_id;
```

> [!erro] INNER depois de LEFT apaga os NULL
> `genre LEFT JOIN books` trouxe gêneros sem livro (com `author_id` NULL). Um `INNER JOIN author` em seguida não acha par para NULL e remove essas linhas. Para manter tudo de uma tabela, use LEFT em todos os JOINs seguintes.

## JOIN + agregação

O JOIN acontece antes de tudo, então dá para agrupar por uma coluna de uma tabela e contar outra de outra:

```sql
SELECT genre.name AS genre_name, COUNT(books.name) AS name_cnt
FROM books
INNER JOIN genre ON genre.genre_id = books.genre_id
GROUP BY genre.name;
```

> [!comp] Condição no ON × no WHERE (com LEFT JOIN)
> - `LEFT JOIN books ON ... AND books.pages > 900`: **todos** os autores ficam; quem não tem livro de mais de 900 páginas fica com NULL (16 linhas).
> - `LEFT JOIN books ON ... WHERE books.pages > 900`: o WHERE roda depois e tira os NULL (3 linhas).

## UNION e UNION ALL

O JOIN cola tabelas **lado a lado** (mais colunas). O UNION **empilha** uma embaixo da outra (mais linhas), sem precisar de chave.

```sql
SELECT year_tag, name, weight FROM cows_grandpa
UNION                       -- ou UNION ALL
SELECT tag, name, weight FROM cows_grandma;
```

| | UNION | UNION ALL |
|---|---|---|
| Linhas repetidas | Remove (iguais em **todas** as colunas) | Mantém |
| Velocidade | Mais lento | Mais rápido |
| Use quando | Quer contar cada item uma vez | Sabe que não há repetição, ou a repetição importa (vendas de janeiro + fevereiro) |

Regras: mesma quantidade de colunas, na mesma ordem, com tipos compatíveis. Os nomes vêm do primeiro SELECT. Cuidado: duas colunas de texto em ordem trocada (`name, breed` e `breed, name`) não dão erro e embaralham os dados.

Para contar depois do UNION, coloque-o numa subconsulta: `SELECT COUNT(sub.name) FROM (... UNION ...) AS sub;` (o `;` só no final de tudo).

> [!relembrando] Junções no pandas (3.7)
> `df1.merge(df2, on='id', how='left')` faz o mesmo que o LEFT JOIN: mantém todas as linhas da esquerda. O `how` aceita `'inner'`, `'left'`, `'right'` e `'outer'`, como os JOINs. E `pd.concat([df1, df2])` empilha tabelas, como o UNION ALL. Detalhes no [3.7](#c3-7).

## NULL e CASE

`NULL` é a célula vazia: "não sei o valor". Não é zero nem texto vazio.

```sql
WHERE publisher_id IS NULL        -- as vazias
WHERE publisher_id IS NOT NULL    -- as preenchidas
```

> [!erro] Com NULL, nunca use =
> `WHERE publisher_id = NULL` não dá erro, mas devolve 0 linhas: "não sei = não sei" não é verdadeiro. Sempre `IS NULL`. `COUNT(*) - COUNT(col)` dá quantos vazios a coluna tem.

**CASE** é o `if / elif / else` do SQL:

```sql
SELECT name, pages,
  CASE WHEN pages >= 1000 THEN 'gigante'
       WHEN pages >= 500  THEN 'longo'
       ELSE 'curto'
  END AS tamanho
FROM books;
```

- Testa os `WHEN` de cima para baixo e para no primeiro verdadeiro (a ordem importa).
- Sem `ELSE`, o que não bateu vira NULL.
- Todos os resultados precisam ser do mesmo tipo.
- `COALESCE(publisher_id, -1)`: devolve o primeiro valor não NULL. Serve para "trocar NULL por X":

```lado prefira
COALESCE :: CASE
SELECT name,
  COALESCE(publisher_id, -1) AS editora
FROM books;
---
SELECT name,
  CASE WHEN publisher_id IS NULL THEN -1
       ELSE publisher_id
  END AS editora
FROM books;
===
**Por quê:** uma linha, e o nome da coluna aparece uma vez só. Use o `CASE` quando a troca tem mais de uma regra.
```

## LIKE

Procura um pedaço de texto (o Ctrl + F do SQL):

| Curinga | Significa | Exemplo |
|---|---|---|
| `%` | Qualquer quantidade de caracteres (até zero) | `'%Vampire%'`, `'The%'`, `'%s'` |
| `_` | Exatamente um caractere | `'__'` = 2 caracteres |

- `LIKE` diferencia maiúsculas; `ILIKE` (PostgreSQL) não.
- `NOT LIKE` pega o que não tem o padrão.
- Para buscar o próprio `%`: `WHERE name LIKE '%1!%%' ESCAPE '!'` (o `!` avisa que o próximo símbolo é literal).

> [!teste] Teste rápido
> 1. A tabela `author` tem 33 autores, e 3 deles não têm livro. Quantas linhas sai de `author INNER JOIN books`, se cada um dos outros 30 tem exatamente 1 livro? E com LEFT JOIN?
>
> 2. Você quer somar as vendas de janeiro e de fevereiro, que estão em duas tabelas iguais. UNION ou UNION ALL?
>
> *Respostas: 1) INNER: 30 (só quem tem par). LEFT: 33 (os 3 sem livro vêm com NULL). 2) UNION ALL: duas vendas idênticas são vendas diferentes, e o UNION apagaria uma delas.*


# ===== 7.5-soft-skills =====

---
sprint: 7
sprint_title: SQL e dados externos
cap: "7.5"
title: O analista detetive (soft skills)
fontes: ["75 Soft Skills"]
---

## Ferramenta não é o objetivo

O time não precisa dos dados: precisa do insight que sai deles. SQL, Python e gráficos são a lupa; o objetivo é resolver o problema do negócio.

| Detetive | Analista |
|---|---|
| O crime | O problema do negócio |
| Interrogar testemunhas | Conversar com quem pediu |
| Lupa, digital | SQL, pandas, gráficos |
| Pistas | Números estranhos nos dados |
| Suspeito | Hipótese |
| Prender o culpado | Recomendação que resolve |

> [!ex] O caso das taxas de conversão
> **Pedido:** "Calcule as taxas de conversão dos anúncios."
> **Por quê?** "As newsletters estão caras e não dão resultado."
> **Onde olhar:** os e-mails são lidos no celular, segunda à tarde.
> **Pista:** no celular, o usuário vai ao checkout e a sessão cai.
> **Culpado:** o layout do celular quebrou e o botão "pagar" não aparece.
> Se o analista só calculasse todas as conversões em todos os aparelhos, os números estariam certos e o botão continuaria quebrado.

## Os 6 passos de uma tarefa

```fluxo
1 Quem → 2 Para quê → 3 Quais dados → 4 Registrar → 5 Rascunho → 6 Entregar
```

1. **Quem é o cliente?** Quem vai usar o resultado define o que vai nos gráficos e o tom.
2. **Para quê?** "Onde investir mais" e "qual canal cortar" pedem análises diferentes.
3. **Quais dados?** O nível de detalhe costuma estar escondido: pediram "por mês", mas precisam "por produto e dia da semana".
4. **Registrar o escopo**, mesmo que digam que não precisa: cliente, objetivo, pergunta, dados, período, detalhe, formato, prazo e o que fica de fora. É o contrato.
5. **Rascunho → feedback → revisão.** Mudar no meio é barato; no fim é caro.
6. **Entregar e fechar** o ticket ou o e-mail.

> [!dica] Antes de encerrar a reunião
> Repita o pedido: "Então você quer X, por Y, de tal período, em tal formato, até tal dia. É isso?". Se a pessoa disser que sim, escreva e mande por e-mail.

## Quando pedem para refazer :relogio:

- **Emoções:** respire antes de responder; refazer no fim é perda de tempo para os dois. Proponha mostrar um rascunho no meio do caminho da próxima vez.
- **Reflexão honesta:** a tarefa foi bem feita? Faltou perguntar algo? O escopo estava escrito? O código estava pronto para mudar?
- **Código flexível:** deixe o que pode mudar (período, nível de data, filtros) num lugar só. Trocar `DATE_TRUNC('month', ...)` por `'day'` é uma palavra.

## Soft skills

| Habilidade | No trabalho |
|---|---|
| Curiosidade | Perguntar "por quê?" antes do "como" |
| Escuta ativa | Repetir o pedido com suas palavras |
| Pensamento de detetive | Pista → hipótese → teste → conclusão |
| Organização | Escopo escrito, rascunho mostrado, ticket fechado |
| Inteligência emocional | Receber crítica sem brigar |
| Autocrítica | "O que eu poderia ter perguntado?" |

## Os 5 porquês :lupa:

Pergunte "por quê?" até chegar na causa (costuma aparecer em 3 a 5 perguntas). Comece pelo fato, cada resposta tem que ser verificável nos dados, e o tom é de curiosidade, não de culpa.

```fluxo
Pagamentos caíram → newsletters não convertem → quem lê no celular abandona o checkout → o botão não aparece → o layout quebrou
```


# ===== 7.6-manual-sql =====

---
sprint: 7
sprint_title: SQL e dados externos
cap: "7.6"
title: Manual do analista SQL
fontes: ["76 Mapa de análises SQL"]
---

Toda análise passa pelas mesmas 6 fases. Pular uma delas causa a maioria dos números errados. O caminho não é reto: na fase 4 ou 5 você pode achar um problema novo e voltar para a 2.

```fluxo
1 Conhecer → 2 Investigar → 3 Limpar → 4 Juntar → 5 Analisar → 6 Entregar
```

## 1. Conhecer o banco :banco:

- Olhe o diagrama ER: tabelas, PKs, FKs, ligações sem linha ([7.4](#c7-4)).
- Espie e conte: `SELECT * FROM products LIMIT 5;` e `SELECT COUNT(*) FROM products;`. Anote o total: é o ponto de controle da fase 4.
- Confira os tipos. O `information_schema` é o catálogo do banco: um conjunto de tabelas que descreve as outras (quais existem, que colunas têm, de que tipo). Você consulta como qualquer tabela:

```sql
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'products';
```

> [!regra] A pergunta mais importante
> "O que é **uma linha** desta tabela?" Em `transactions`, uma linha é um produto dentro de uma compra. Por isso "número de compras" é `COUNT(DISTINCT id_transaction)`.

## 2. Investigar (só olhar, ainda sem consertar) :lupa:

| Sintoma | Consulta |
|---|---|
| Vazio | `COUNT(*) - COUNT(col)` |
| Repetido | `GROUP BY id HAVING COUNT(*) > 1` |
| Escrita diferente ("Milk" × "milk") | `GROUP BY col` |
| Número impossível (preço negativo) | `MIN(col)`, `MAX(col)` |
| Tipo errado | `CAST` dá erro |
| Período coberto | `MIN(date::date)`, `MAX(date::date)` |

Saída da fase: uma lista de problemas ("weight: 1 vazio e 1 texto; category: Milk e milk").

## 3. Limpar e transformar :vassoura:

No SQL de análise você **não altera a tabela**: a limpeza fica dentro da consulta.

| Problema | Ferramenta |
|---|---|
| Número guardado como texto | `CAST`, `::real` |
| Vazio que deve virar valor | `COALESCE(col, 0)` |
| Criar faixas | `CASE WHEN` |
| Maiúsculas e espaços | `LOWER(TRIM(col))` |
| Texto parecido | `LIKE`, `ILIKE` |
| Data com hora / em texto | `::date`, `DATE_TRUNC`, `EXTRACT` |
| Valor impossível | `WHERE price > 0` |
| Linha copiada | `DISTINCT` |

**NULL tem três saídas:** remover (`IS NOT NULL`), preencher (`COALESCE`, só quando o valor é verdadeiro: "sem desconto" = 0) ou manter (AVG e SUM já ignoram). Trocar peso vazio por 0 puxa a média para baixo.

```sql
SELECT categoria, COUNT(*)
FROM (SELECT LOWER(TRIM(category)) AS categoria, weight::real AS peso
      FROM (SELECT DISTINCT * FROM products) AS p
      WHERE weight IS NOT NULL) AS limpo
GROUP BY categoria;
```

## 4. Juntar

| Eu quero | Use |
|---|---|
| Só o que tem par nas duas | `INNER JOIN` |
| Tudo da principal, com ou sem par | `LEFT JOIN` |
| O que **não** tem par ("nunca") | `LEFT JOIN` + `WHERE ... IS NULL` |
| Empilhar listas | `UNION` / `UNION ALL` |

**Conte antes e depois do JOIN.** Igual: ligação certa. Maior: duplicou (faltou condição no ON). Menor: sumiu linha (era para ser LEFT?).

> [!erro] Armadilhas do JOIN
> - INNER depois de um LEFT apaga os NULL que o LEFT guardou.
> - No LEFT JOIN, filtro da tabela da direita no `WHERE` vira INNER. Coloque no `ON`.
> - Coluna com o mesmo nome nas duas tabelas sem prefixo dá erro "ambiguous".
> - UNION com colunas em ordem diferente não dá erro: embaralha em silêncio.

## 5. Analisar: 8 receitas :grafico:

Todas usam o banco da loja ([7.4](#c7-4)). Os apelidos são sempre os mesmos: `t` = transactions, `p` = products, `s` = stores, `ps` = products_stores.

```sql
-- 1. Total por grupo: compras por mês
SELECT DATE_TRUNC('month', date) AS mes, COUNT(DISTINCT id_transaction) AS compras
FROM transactions GROUP BY 1 ORDER BY 1;

-- 2. Top N: 10 produtos mais vendidos
SELECT p.name, COUNT(*) AS vendas
FROM transactions t JOIN products p ON p.id_product = t.id_product
GROUP BY p.name ORDER BY vendas DESC LIMIT 10;

-- 3. Filtro de grupo: produtos com preço médio acima de 4
SELECT p.name, AVG(ps.price) AS preco_medio
FROM products_stores ps JOIN products p ON p.id_product = ps.id_product
WHERE ps.price > 0
GROUP BY p.name HAVING AVG(ps.price) > 4;

-- 4. Variação: quanto cresceu em relação ao mês anterior
SELECT mes, compras, compras - LAG(compras) OVER (ORDER BY mes) AS variacao
FROM (SELECT DATE_TRUNC('month', date) AS mes,
             COUNT(DISTINCT id_transaction) AS compras
      FROM transactions GROUP BY 1) AS m;

-- 5. Top por grupo: 3 mais caros de cada categoria
SELECT * FROM (
  SELECT p.category, p.name, ps.price,
         RANK() OVER (PARTITION BY p.category ORDER BY ps.price DESC) AS rk
  FROM products_stores ps JOIN products p ON p.id_product = ps.id_product) AS x
WHERE rk <= 3;

-- 6. Participação %: cada loja no total
SELECT s.name_store, SUM(ps.price) * 100 / SUM(SUM(ps.price)) OVER () AS pct
FROM products_stores ps JOIN stores s ON s.id_store = ps.id_store
GROUP BY s.name_store;

-- 7. Acumulado dia a dia
SELECT d, compras,
       SUM(compras) OVER (ORDER BY d ROWS BETWEEN UNBOUNDED PRECEDING
                                          AND CURRENT ROW) AS acumulado
FROM (SELECT date::date AS d, COUNT(DISTINCT id_transaction) AS compras
      FROM transactions GROUP BY 1) AS dia;

-- 8. O que falta: lojas que nunca venderam
SELECT s.name_store FROM stores s
LEFT JOIN transactions t ON t.id_store = s.id_store
WHERE t.id_store IS NULL;
```

> [!regra] Montando qualquer análise
> 1. Qual é a **caixa** (o "por")? → GROUP BY ou PARTITION BY.
> 2. Qual é a **conta**? → a função.
> 3. Filtro de **linha** ou de **grupo**? → WHERE ou HAVING.
> 4. Precisa comparar com outra linha? → janela (LAG, RANK, SUM OVER).

`GROUP BY 1` e `ORDER BY 1` são atalhos para "a primeira coluna do SELECT".

> [!def] Como ler o SUM(SUM(...)) OVER () da receita 6
> O `SUM(ps.price)` de dentro é a soma normal do GROUP BY: uma por loja. O `SUM(...) OVER ()` de fora soma esses resultados de todas as lojas, e o `()` vazio quer dizer "sem dividir em grupos". Cada loja fica com o seu total e o total geral na mesma linha, e aí é só dividir.

Nas receitas 4 e 7, a subconsulta faz a contagem por mês (ou dia) primeiro, e a janela trabalha em cima dela.

```desenho lag-janela
Receita 4: o LAG copia o valor da linha de cima, e a variação é compras menos esse valor. Janeiro não tem mês anterior, então fica NULL.
```

## 6. Entregar :alvo:

**Antes de entregar, confira:**

- O número de linhas faz sentido (1 por loja? 1 por mês?).
- Um total que você conhece bate.
- Não apareceu NULL onde não devia (veio de um LEFT JOIN?).
- "Compras" contou `DISTINCT id_transaction`.
- O período é o pedido (data com hora: use `::date`).
- Divisão de inteiros não cortou casas.
- O resultado responde **a pergunta**.

Nomes claros com `AS` (sem espaço nem acento), `ROUND` nos decimais e `ORDER BY` no final.

**Levando para o pandas:**

```python
from sqlalchemy import create_engine

# endereço: banco://usuário:senha@servidor:porta/nome_do_banco
engine = create_engine('postgresql://user:senha@host:5432/banco')

query = '''
SELECT name_store, COUNT(*) AS vendas
FROM transactions t JOIN stores s ON s.id_store = t.id_store
GROUP BY name_store;
'''
df = pd.read_sql(query, engine)
```

- `engine` é a conexão com o banco. Você cria uma vez e usa em todas as consultas.
- `query` é só um texto com o SQL. As três aspas (`'''`) deixam escrever em várias linhas.
- `pd.read_sql` roda a consulta no banco e devolve o resultado como DataFrame.

> [!erro] Senha no notebook
> Notebook enviado ou publicado leva a senha junto. Guarde usuário e senha fora do código (num arquivo de configuração ou em variável de ambiente) e leia de lá.

| Tarefa | Melhor em |
|---|---|
| Filtrar, juntar, agrupar tabelas grandes | SQL |
| Limpeza simples | SQL |
| Ranking, variação, acumulado | SQL (janela) |
| Gráficos | Python |
| Testes estatísticos, correlação | Python |
| Limpeza complexa, texto livre | Python |

> [!teste] Teste rápido
> 1. A tabela `transactions` tem 1.000 linhas. Depois de um LEFT JOIN com `products_stores`, ela tem 1.040. O que aconteceu?
>
> 2. Você quer o total de compras por mês, mas cada compra tem várias linhas (uma por produto). Qual conta usar?
>
> *Respostas: 1) Duplicou: algum produto teve duas coletas de preço no mesmo dia, e a compra achou dois pares. Ajuste a condição do ON antes de somar. 2) `COUNT(DISTINCT id_transaction)`, agrupando por `DATE_TRUNC('month', date)`.*


# ===== 8.1-metricas-e-funis =====

---
sprint: 8
sprint_title: Métricas de negócio
cap: "8.1"
title: Rentabilidade, conversão e funis
fontes: ["81 Métricas e Funis"]
---

## A escada do lucro :moeda:

Cada degrau desconta mais um tipo de gasto. Exemplo do curso: Basil and Sons, fones de ouvido.

```desenho escada-lucro
```

| Degrau | Conta | Valor |
|---|---|---|
| **Receita** (faturamento) | Tudo que os clientes pagaram | 1.000.000 |
| − custo primário | O que a empresa pagou pela mercadoria | − 300.000 |
| **Lucro bruto** | Comprei barato, vendi caro | 700.000 |
| − custos operacionais | Salários, aluguel, luz, internet | − 200.000 |
| **Lucro operacional (EBIT)** | Quanto a atividade principal rende | 500.000 |
| − impostos e empréstimos | 6% do faturamento; juros | − 60.000 |
| **Lucro líquido** | O que o dono leva ou reinveste | 440.000 |

```formula
LB = R − CP
LO = LB − CO
LL = LO − IE
```

**Margens:** o que sobrou no degrau dividido pela **receita** do topo. O divisor nunca muda.

```formula
Margem bruta = LB // R
Margem operacional = LO // R
```

No exemplo: margem bruta 70%, margem operacional 50%.

## Onde entra cada gasto

A pergunta que decide: **esse gasto existe por causa de cada venda, ou existe de qualquer jeito?**

| Tipo | Existe quando | Exemplos |
|---|---|---|
| Custo primário | Só porque houve venda (vendeu mais, gastou mais) | Mercadoria para revender, matéria-prima, embalagem, combustível da corrida no táxi |
| Custo operacional | De qualquer jeito, para a empresa funcionar | Salários, aluguel, marketing, software, contador, combustível do carro da empresa |

O marketing entra aqui como operacional porque a campanha é paga antes, venda ou não. No [8.3](#c8-3) ele aparece como custo **variável**: lá a pergunta é outra, e o 8.3 explica a diferença.
| Impostos e empréstimos | Obrigações com governo e bancos | Imposto (6% no curso), juros |

> [!dica] E a compra do carro?
> Não é despesa, é investimento. Na vida real ela entra aos poucos como custo operacional (depreciação). O curso não cobre isso.

## ROI, ROMI e ROAS :moeda:

O lucro olha um período. O **retorno** olha o dinheiro colocado em alguma coisa e pergunta: "quanto voltou do que eu gastei?". Muda só o tamanho do que se olha: o negócio inteiro (ROI), o marketing (ROMI) ou uma única campanha de anúncio (ROAS).

| Métrica | Pergunta que responde | Fórmula | Exemplo | Empata em |
|---|---|---|---|---|
| ROI do investimento | O dinheiro posto no negócio já voltou? | (lucro líquido − investimento) ÷ investimento | Fábrica: investiu 1 milhão, lucro de 200 mil: (200 mil − 1 milhão) ÷ 1 milhão = **−80%** | 0% |
| ROI do período | O negócio ganhou mais do que gastou no período? | (receita − custos) ÷ custos | Receita de 100 mil, custos de 80 mil: **25%** | 0% |
| ROMI sobre a verba | O marketing trouxe mais do que custou? | (receita − marketing) ÷ marketing | Campanha de 100 mil que trouxe 150 mil: **50%** | 0% |
| ROMI pelo lucro bruto | Quanto voltou para cada real de marketing, sem descontar a verba? | lucro bruto ÷ marketing | Jogo digital, que não tem custo de mercadoria (lucro bruto = receita): campanha de 100 mil, lucro bruto de 150 mil: **150%** | 100% |
| ROMI por cliente | Cada cliente paga o que custou para trazer? | LTV ÷ CAC | LTV de R$ 120, CAC de R$ 80: **1,5** | 1 |
| ROAS | Essa campanha de anúncio vendeu mais do que custou? | receita da campanha ÷ custo da campanha | Custou 2 mil, vendeu 5 mil: **250%** | 100% |

Termos da tabela: **LTV** é o lucro bruto que um cliente traz enquanto compra, e **CAC** é quanto custou trazer esse cliente (os dois no [8.3](#c8-3)). **ROAS** (*return on ad spend*) mede uma campanha de anúncio só ([9.1](#c9-1)).

Lendo o resultado: abaixo do empate, ainda não recuperou o que gastou; no empate, empatou; acima, recuperou e lucrou. No ROI do investimento, o lucro líquido é o **acumulado** desde que o dinheiro foi posto: a fábrica já lucrou 200 mil dos 1 milhão investidos, então o ROI de −80% quer dizer que ainda falta recuperar 80% do investimento.

O ROMI pelo lucro bruto só fica igual a "receita ÷ marketing" quando não há custo da mercadoria, como no jogo digital. Numa loja, desconte antes o custo do que foi vendido.

> [!erro] Compare com a mesma régua
> Metade das fórmulas **subtrai** o custo e empata em 0%; a outra metade não subtrai e empata em 100% (ou em 1). Um ROMI de 50% numa régua é o mesmo resultado que 150% na outra. Antes de comparar duas campanhas, pergunte qual fórmula a empresa usa.

## Curso × vida real

No curso, receita = faturamento e o imposto de 6% sai no fim. Numa empresa brasileira (DRE):

```fluxo
Receita bruta → − impostos sobre vendas e devoluções → Receita líquida → − custo da mercadoria → Lucro bruto → − despesas operacionais → EBIT → − juros e imposto sobre o lucro → Lucro líquido
```

O imposto sobre a venda sai logo no começo, e as margens costumam ser calculadas sobre a **receita líquida**. Antes de calcular uma margem, pergunte: o número é receita bruta ou líquida? Já tiraram devoluções e impostos?

## Taxa de conversão :carrinho:

Vender é transformar visitante em comprador.

```formula
Conversão = compradores // visitantes
```

"Visitante" é quem começou a interagir (entrou no site, baixou o app). "Comprador" é quem mudou de status (comprou, assinou, concluiu o tutorial).

| Quero | Conta |
|---|---|
| A taxa | compradores ÷ visitantes: 555 ÷ 22.755 = 2,439% |
| Os compradores | visitantes × taxa: 21.824 × 0,02154 = 470 |
| Os visitantes | compradores ÷ taxa: 712 ÷ 0,01821 = 39.099 |

> [!erro] Porcentagem não entra na conta
> Transforme em decimal antes: 2,154% → **0,02154**. Usar 2,154 direto dá um resultado 100 vezes errado.

## Funil de vendas :funil:

A conversão de 1% diz **quanto** a loja vende. O funil diz **em qual etapa** as pessoas desistem.

```desenho funil
```

| Etapa | Usuários | Conversão total | Para a próxima |
|---|---|---|---|
| Página principal | 10.000 | 100% | |
| Página do produto | 8.000 | 80% | 80% |
| Carrinho | 3.000 | 30% | 37,5% |
| Checkout | 1.000 | 10% | 33,3% |
| Pagou | 100 | 1% | **10%** |

```formula
Conversão total = etapa // primeira etapa
Para a próxima = etapa // etapa anterior
```

Procure o **maior vazamento**. Checkout → pagamento: só 10% passam. Tem algo errado na página de pagamento? O funil não dá a resposta, dá a pergunta certa: pergunta → hipótese → teste → acompanhar a etapa.

## Funil de marketing: CTR e CR

Começa antes do site: no anúncio.

```formula
CTR (%) = cliques // impressões
CR (%) = registros // cliques
```

- **CTR** baixo: problema no anúncio (imagem, texto, público).
- **CR** baixo: problema depois do clique (página lenta, formulário longo).

Impressão conta **exibições** do banner, não pessoas. Os dados de anúncio e do site moram em arquivos diferentes; o `merge` pela data monta o funil:

```python
funnel = pd.merge(ad_data, site_data, on='date')
funnel['ctr, %'] = funnel['clicks'] / funnel['impressions'] * 100
funnel['cr, %'] = funnel['registrations'] / funnel['clicks'] * 100
```

## Agrupando funis: some primeiro, divida depois

Dado diário é ruidoso; por semana ou mês o padrão aparece. Mas:

> [!erro] Média das taxas
> Uma semana com CRs diários de 1,80; 0,26; 1,50; 0,10; 0,48; 3,30; 0,20. A média dá **1,09%**, tratando o dia de 10.000 cliques igual ao de 1.000.
> O certo: 173 registros ÷ 25.000 cliques = **0,692%**.

```python
funnel_daily['week'] = funnel_daily['date'].dt.isocalendar().week   # nº da semana no ano
weekly = funnel_daily.groupby('week')[['impressions', 'clicks', 'registrations']].sum()
weekly['ctr, %'] = weekly['clicks'] / weekly['impressions'] * 100
weekly['cr, %'] = weekly['registrations'] / weekly['clicks'] * 100
```

No curso aparece `.dt.week`, que saiu do pandas novo; `.dt.isocalendar().week` dá o mesmo número.

> [!regra] Vale para toda métrica relativa
> Se a métrica é um número dividido por outro (CTR, CR, conversão, margem), nunca tire a média dela. **Some as partes e divida de novo.**

## Funil de produto (log de eventos)

O dado chega bruto: uma linha por **acontecimento**, com três colunas: `uid` (quem), `event_name` (o que fez), `event_time` (quando). O objetivo é transformar o log em uma contagem de **pessoas** por etapa.

> [!comp] Contar linhas × contar pessoas
> `events.groupby('event_name').agg({'uid': 'count'})` conta linhas: deu mais carrinhos (1233) que visitas (1084), impossível num funil. O usuário que pôs no carrinho 2 vezes contou 2.
> `events.groupby('event_name').agg({'uid': 'nunique'})` conta pessoas: 1084 → 802 → 272 → 97. Maior vazamento: carrinho → checkout (33,9%).

## Funil com sequência

O funil simples pergunta "fez o evento alguma vez?". O com sequência pergunta "fez **depois** da etapa anterior?".

**Passo 1: uma ficha por usuário**

```python
users = events.pivot_table(index='uid', columns='event_name',
                           values='event_time', aggfunc='min')    # a primeira vez de cada evento
```

Vira uma tabela com uma linha por usuário e uma coluna por evento. Em cada célula, o horário da **primeira** vez que ele fez aquilo (`aggfunc='min'`: o menor horário). Quem nunca fez fica com `NaN`.

**Passo 2: um teste por etapa**, cada um carregando o anterior. Cada linha dá uma coluna de `True`/`False`: `~` inverte (não é vazio = fez a etapa) e `&` exige as duas coisas ao mesmo tempo (passou na anterior **e** fez esta depois dela).

```python
step_1 = ~users['pageview'].isna()
step_2 = step_1 & (users['add_to_cart'] > users['pageview'])
step_3 = step_2 & (users['checkout'] > users['add_to_cart'])
step_4 = step_3 & (users['payment'] > users['checkout'])
```

**Passo 3: contar** quem passou: `users[step_2].shape[0]`.

Comparar com `NaN` sempre dá `False`, então quem nunca fez a etapa cai fora sozinho.

| Etapa | Simples | Com sequência | Fora da ordem |
|---|---|---|---|
| pageview | 1084 | 1084 | 0 |
| add_to_cart | 802 | 637 | 165 |
| checkout | 272 | 191 | 81 |
| payment | 97 | 63 | 34 |

Conversão final: 8,9% no simples, 5,8% com sequência. Os "fora da ordem" entraram por outro caminho (link direto para o checkout) ou o log registrou errado (o usuário 2554 pôs no carrinho 18 segundos antes da primeira visita). Bug assim deve ser reportado ao time.

| Use | Para |
|---|---|
| Simples | Quantos chegaram a cada etapa, visão rápida |
| Com sequência | Estudar a transição entre etapas, achar rotas inesperadas e bugs |
| Os dois juntos | A diferença mostra quanta gente foge do caminho |

> [!teste] Teste rápido
> 1. Segunda teve 2 registros em 100 cliques; terça, 30 em 1.000. Qual o CR dos dois dias juntos?
>
> 2. O funil mostra que só 10% passam do checkout para o pagamento. Isso já diz o que está errado?
>
> *Respostas: 1) 32 ÷ 1.100 ≈ 2,9% (some antes, divida depois; a média das taxas, 2,5%, erra). 2) Não: diz **onde** olhar. O porquê vira hipótese e teste.*


# ===== 8.2-analise-de-coortes =====

---
sprint: 8
sprint_title: Métricas de negócio
cap: "8.2"
title: Análise de coortes
fontes: ["82 Análise de Coortes"]
---

## O que é uma coorte :pessoas:

Um grupo de pessoas que fez **o mesmo evento** no **mesmo período**.

É como a turma da escola: todo mundo que entrou em 2019 é a turma de 2019, e dá para acompanhar quantos dela chegaram ao terceiro ano.

```fluxo
Evento + Período = Coorte
```

| Evento | Período | Coorte |
|---|---|---|
| Se cadastrou | Maio de 2019 | Cadastrados em maio de 2019 |
| Fez o 1º pedido | 5 a 11/08/2019 | Primeira compra nessa semana |
| Fechou contrato | 1º trimestre de 2018 | Empresas com contrato no 1T 2018 |

O período decide o grupo: nascidos em 1986 e 1987 são coortes diferentes por ano e a mesma por década. Uma pessoa está em várias coortes ao mesmo tempo, conforme o período da análise.

> [!comp] Coorte × categoria
> "Visitantes que moram em Denver" é só uma **categoria** (segmento): diz quem, mas não o que fizeram nem quando. Teste: dá para dizer **o que** o grupo fez e **quando**? Se os dois, é coorte.

Para que serve: acompanhar o mesmo grupo no tempo ("dos que entraram em março, quantos seguiam ativos em junho?") e gerar hipóteses. A análise é **retrospectiva**: raramente prevê o futuro, que depende de sazonalidade, concorrência e outros fatores externos.

## Montando coortes em pandas

A tabela de pedidos tem uma linha por pedido. A ideia é colocar, ao lado de cada pedido, a data do **primeiro** pedido daquele cliente: essa é a coorte dele.

**1. A primeira compra de cada cliente, ao lado de cada pedido** (rode só um dos dois):

```lado prefira
transform() :: min() + join()
orders['first_order_date'] = (
    orders.groupby('customer_id')
    ['order_date'].transform('min'))
---
first_order = (
    orders.groupby('customer_id')
    ['order_date'].min())
first_order.name = 'first_order_date'
orders = orders.join(first_order,
                     on='customer_id')
===
**Por quê:** o `transform` calcula e já devolve uma linha por pedido. Sem ele, você calcula numa tabela separada, dá nome e cola de volta. O curso ensina o caminho longo.
```

**2. O resto da montagem:**

```python
# Cortar as duas datas no mês
orders['first_order_month'] = orders['first_order_date'].astype('datetime64[M]')
orders['order_month'] = orders['order_date'].astype('datetime64[M]')

# Uma linha por coorte
orders.groupby('first_order_month').agg(
    {'order_id': 'nunique', 'customer_id': 'nunique', 'revenue': 'sum'})
```

O `join` cola na tabela de pedidos a coluna `first_order_date`, casando pelo `customer_id` (como um `merge`). O `transform('min')` faz as duas coisas de uma vez: calcula o mínimo de cada cliente e repete o valor em todas as linhas dele, então o resultado já tem o tamanho da tabela.

> [!dica] Versões do pandas
> `astype('datetime64[M]')` funciona no pandas do curso. Em versões novas, use `dt.to_period('M').dt.to_timestamp()`.

`customer_id · nunique` é o tamanho da coorte (clientes novos daquele mês). Pedidos e receita somam **todos os meses** desde a entrada.

> [!erro] Receita total não compara coortes
> A coorte de dez/2010 teve 12 meses para comprar; a de dez/2011, poucos dias. Receita maior ali é só mais tempo, não clientes melhores.

## Valor absoluto × relativo

- **Absoluto:** contagem ou soma, sem divisão (receita, número de clientes).
- **Relativo:** um absoluto dividido por outro (receita ÷ clientes = receita por usuário). As partes precisam ter ligação: receita ÷ compras faz sentido; tamanho da compra ÷ passos até a loja, não.

> [!relembrando] Some primeiro, divida depois (8.1)
> Valor relativo de um grupo se calcula somando as partes e dividindo de novo, nunca tirando a média das taxas. Detalhes no [8.1](#c8-1).

## Tabela de coortes

```python
orders.pivot_table(index='first_order_month',   # linhas: uma por coorte
                   columns='order_month',        # colunas: mês da compra
                   values='customer_id',
                   aggfunc='nunique')            # clientes ativos naquele mês
```

```desenho coorte-escada
números inventados, só para mostrar a escada
```

Trocando `values` e `aggfunc`, a tabela mede outra coisa: `order_id · nunique` (pedidos), `revenue · sum` (receita).

Como ler: cada **linha** é a vida de uma coorte; a primeira célula é o tamanho dela; células vazias formam uma escada (a coorte ainda não existia). Cada **coluna** é um mês do calendário.

- **Nas linhas:** o normal é cair depois do primeiro mês. Uma coorte que volta a subir chama atenção (promoção?).
- **Nas colunas:** se **todas** caem no mesmo mês, o motivo é o calendário (sazonalidade).

> [!erro] Comparar coortes de idades diferentes
> Em junho, a coorte de jan/2019 tem o menor número. Não prova que é pior: é a mais velha. Compare na **mesma idade**: no 2º mês de vida, jan manteve 86% e fev 85%.

## Receita por usuário e tempo de vida

```python
g = orders.groupby(['first_order_month', 'order_month']).agg(
        {'revenue': 'sum', 'customer_id': 'nunique'})
g['revenue_per_user'] = g['revenue'] / g['customer_id']     # soma primeiro, divide depois
```

Pivotada pelo mês do calendário, a mesma idade fica na diagonal. A solução é o **tempo de vida da coorte**: quantos meses desde o mês de entrada (o mês de entrada é **0**).

```python
import numpy as np
g = g.reset_index()
g['cohort_lifetime'] = (
    (g['order_month'] - g['first_order_month']) / np.timedelta64(1, 'M')
).round().astype('int')

g['first_order_month'] = g['first_order_month'].dt.strftime('%Y-%m')   # só aparência
revenue_per_user_pivot = g.pivot_table(index='first_order_month',
                                       columns='cohort_lifetime',
                                       values='revenue_per_user', aggfunc='mean')
```

Agora cada coluna compara as coortes na mesma idade. A subtração dá dias; dividir pelo mês do numpy (média de 30,44 dias) dá fração, por isso o `round`.

> [!dica] Se der erro no pandas novo
> O `np.timedelta64(1, 'M')` não é mais aceito. A conta que funciona em qualquer versão: `(fim.dt.year - início.dt.year) * 12 + (fim.dt.month - início.dt.month)`. Ex.: de nov/2019 a fev/2020 = 1 × 12 + (2 − 11) = **3** meses.

## Mapa de calor

Pintar as células faz os padrões saltarem aos olhos.

```python
import seaborn as sns
from matplotlib import pyplot as plt

plt.figure(figsize=(13, 9))
plt.title('Volume Médio de Compras dos Clientes')
sns.heatmap(revenue_per_user_pivot, annot=True, fmt='.1f',
            linewidths=1, linecolor='gray')
```

| Parâmetro | Faz |
|---|---|
| `annot=True` | Escreve o número na célula |
| `fmt='.1f'` | 1 casa decimal (`'.1%'` para porcentagem) |
| `linewidths`, `linecolor` | Linha entre as células |

> [!erro] Célula escura isolada
> Pode ser efeito de poucos clientes fazendo pedidos grandes. Confira quantos há antes de concluir.

## Retenção e cancelamento :calendario:

O exemplo é o Minder, um app de encontros: quem continua procurando e quem desistiu. A retenção compara com o **começo** da coorte; o cancelamento (*churn rate*) compara com a **semana anterior**.

```formula
Retenção (%) = ativos na semana n // ativos na semana 0
Razão = ativos na semana n // ativos na semana n−1
Cancelamento (%) = (razão − 1) × 100
```

| Semana | Ativos | Retenção (÷ semana 0) | Cancelamento (÷ semana anterior) |
|---|---|---|---|
| 0 | 1.000 | 100% | |
| 1 | 700 | 70% | −30% |
| 2 | 500 | 50% | −28,6% |
| 3 | 550 | 55% | +10% (alguns voltaram) |

Retenção nunca é negativa. O cancelamento é uma variação: **negativo** quer dizer que a turma encolheu em relação à semana anterior (gente saindo), **positivo** quer dizer que cresceu (gente voltando). Nas frases do dia a dia se diz "o churn foi de 30%", sem o sinal.

```desenho retencao-minder
Mesmos números da tabela: a retenção (verde) compara com a semana 0; o cancelamento (vermelho) compara com a semana anterior.
```

**Coortes semanais** (em app, esperar um mês para decidir é demais). A semana é identificada pela segunda-feira:

```python
user_activity['activity_week'] = (
    user_activity['activity_date']
    - pd.to_timedelta(user_activity['activity_date'].dt.dayofweek, unit='d'))
# dayofweek: segunda = 0 ... domingo = 6

user_activity['cohort_lifetime'] = (
    (user_activity['activity_week'] - user_activity['first_activity_week'])
    / np.timedelta64(1, 'W')).astype('int')
```

**Retenção em Python:**

```python
cohorts = (user_activity.groupby(['first_activity_week', 'cohort_lifetime'])
           .agg({'user_id': 'nunique'}).reset_index())
initial = cohorts[cohorts['cohort_lifetime'] == 0][['first_activity_week', 'user_id']]
initial = initial.rename(columns={'user_id': 'cohort_users'})
cohorts = cohorts.merge(initial, on='first_activity_week')
cohorts['retention'] = cohorts['user_id'] / cohorts['cohort_users']

# atalho
cohorts['retention'] = cohorts['user_id'] / (
    cohorts.groupby('first_activity_week')['user_id'].transform('first'))
```

**Cancelamento em Python:**

```python
cohorts['churn_rate'] = cohorts.groupby('first_activity_week')['user_id'].pct_change()
```

`pct_change()` é "linha atual ÷ linha de cima − 1". O `groupby` impede que a primeira semana de uma coorte seja comparada com a última da coorte anterior. As linhas precisam estar em ordem de semana.

> [!ex] Lendo os dois mapas
> **Retenção, semana 1:** 69,9% na coorte mais antiga, 24,3% na mais nova. Os novos chegam menos interessados (tráfego pior? suporte?).
> **Cancelamento, semana 4:** dispara em várias coortes. Algo nessa fase espanta o usuário.

## Coorte comportamental

Agrupa os usuários pelo que **fizeram** no início (não só quando chegaram) e compara a retenção.

| App | Comportamento | Pergunta |
|---|---|---|
| Neuropicasso | Pediu ajuda mais de 5 vezes na 1ª semana | Quem pede ajuda fica mais? |
| Y.Music | Curtiu ao menos 1 música na 1ª semana | Quem curte volta mais? |
| CoffeeHome | Pediu 5 cafés em 30 dias e ganhou 1 | A promoção segura o cliente? |

```fluxo
Janela (ex.: 7 dias) → Contar a ação por usuário → Rotular yes / no / no_behavior → Comparar a retenção
```

```python
events['time_to_event'] = events['event_datetime'] - events['min_event_datetime']
filtered = events[(events['event_type'] == 'help') & (events['time_to_event'] < '7 days')]

count_by_user = filtered.groupby('user_id').agg({'event_datetime': 'count'}).reset_index()
count_by_user['is_target_behavior'] = count_by_user['event_datetime'] > 5   # 5 = mediana

target = count_by_user['is_target_behavior']
col = 'is_in_behavioral_cohort'
events.loc[events['user_id'].isin(count_by_user[target]['user_id']), col] = 'yes'
events.loc[events['user_id'].isin(count_by_user[~target]['user_id']), col] = 'no'
events[col] = events[col].fillna('no_behavior')
```

O limite pode vir de uma regra do negócio (5 cafés = 1 grátis) ou dos dados (a mediana divide em duas metades).

Para comparar, uma função calcula a retenção média por semana de vida e roda para cada grupo; `plt.subplots(1, 3, sharey=True)` coloca os três gráficos lado a lado **na mesma escala**.

> [!erro] Andar junto não é causar
> Quem pede 5 cafés já era um cliente animado antes da promoção. Grupos pequenos (≈ 50 usuários) oscilam muito. A análise aponta a hipótese; um teste A/B confirma.

> [!teste] Teste rápido
> 1. Em junho, a coorte de janeiro tem 300 clientes ativos e a de maio tem 800. A de maio é melhor?
>
> 2. Semana 0: 1.000 ativos; semana 1: 600. Qual a retenção e qual o cancelamento da semana 1?
>
> *Respostas: 1) Não dá para dizer: em junho, janeiro tem 5 meses de vida e maio só 1. Compare na mesma idade. 2) Retenção 600 ÷ 1.000 = 60%; cancelamento 600 ÷ 1.000 − 1 = −40%.*


# ===== 8.3-unit-economics =====

---
sprint: 8
sprint_title: Métricas de negócio
cap: "8.3"
title: Economia unitária, LTV e CAC
fontes: ["83 Unit Economics"]
---

## O negócio em uma venda

Em vez de olhar o mês inteiro, a economia unitária olha **uma unidade vendida**: quanto ela traz, quanto custa, quanto sobra. Responde: quantas unidades preciso vender para dar lucro?

| | Custo variável | Custo fixo |
|---|---|---|
| Comportamento | Anda junto com as vendas | Igual todo mês, vendendo muito ou pouco |
| Exemplos | Comprar a mercadoria, entrega, marketing, bônus por venda | Aluguel, salários da equipe, energia, internet |

> [!dica] Fixo ou variável?
> Se eu vender o dobro, esse gasto dobra? Sim: variável. Não: fixo.

> [!comp] Marketing: operacional no 8.1, variável aqui
> As duas estão certas; cada uma responde uma pergunta.
>
> **Escada do lucro ([8.1](#c8-1)):** "o gasto existe por causa de cada venda?". A campanha é paga antes, vendendo ou não: **operacional**. Serve para fechar o mês: quanto a empresa lucrou.
>
> **Economia unitária (aqui):** "para vender o dobro, o gasto dobra?". Mais clientes pedem mais anúncio: **variável**. Serve para planejar: quanto investir e quantas vendas pagam a conta.
>
> É o panfleto da pizzaria: no fechamento do mês, um gasto da casa; no planejamento, quem quer o dobro de pedidos imprime o dobro de panfletos.

> [!ex] Loja de bicicletas com prejuízo
> Receita de 50 bicicletas: 10.000. Compra 5.000, entrega 500, marketing 3.000, aluguel 1.000, salários 2.000. Resultado: **−1.500**.
> Primeiro impulso: cortar marketing. Cuidado: marketing é variável. Cortar pode derrubar as vendas e piorar o prejuízo.

## Ponto de equilíbrio :balanca:

Cada unidade paga o que ela mesma custou e deixa uma **sobra** (a **margem de contribuição**). É a sobra que paga os custos fixos.

```formula
Margem de contribuição = preço − custo variável por unidade
Ponto de equilíbrio = custos fixos // margem de contribuição
```

| Passo | Bicicleta | Sopa (500 porções) |
|---|---|---|
| Preço de 1 unidade | 10.000 ÷ 50 = **200** | 1.500 ÷ 500 = **3** |
| Custo variável de 1 unidade | 8.500 ÷ 50 = **170** | 1.000 ÷ 500 = **2** |
| Sobra por unidade | 200 − 170 = **30** | 3 − 2 = **1** |
| Ponto de equilíbrio | 3.000 ÷ 30 = **100** | 800 ÷ 1 = **800** |

Na bicicleta: 50 vendas dão 1.500 de sobra − 3.000 de fixos = −1.500. Com 100, zera. Com 200, +3.000. Acima do equilíbrio, cada venda vira lucro.

```desenho equilibrio-bicicleta
O lucro começa em −3.000 (os custos fixos) e sobe 30 a cada bicicleta vendida. Cruza o zero em 100 vendas: o ponto de equilíbrio.
```

**Diagnóstico em 3 perguntas:**

1. Cada venda dá lucro, olhando só os custos variáveis? Se não, problema grave: corte custos ou suba o preço.
2. Quanto sobra por venda? (a margem de contribuição)
3. Quantas vendas pagam os custos fixos? (o ponto de equilíbrio)

## O modelo: tudo nasce do marketing

```fluxo
Investe (marketing) → Atrai (clientes) → Fatura e gasta → Paga o fixo → Sobra
```

Marketing é a **causa** das vendas (o primeiro contato). COGS (*cost of goods sold*, custo da mercadoria), entrega e servidores são **consequência**: crescem porque o cliente chegou.

```python
items_sold = 50
revenue = 10000
var_costs = pd.Series({'procurement': 5000, 'delivery': 500, 'marketing': 3000})
fixed_costs = pd.Series({'rent': 1000, 'salaries': 2000})

one_unit_revenue = revenue / items_sold         # 200
one_unit_var_costs = var_costs / items_sold     # 100 + 10 + 60 = 170

def unit_economics(marketing):
    items_sold = marketing / one_unit_var_costs['marketing']    # investe → atrai
    revenue = one_unit_revenue * items_sold                     # fatura
    var_costs = one_unit_var_costs * items_sold                 # gasta
    return revenue - sum(var_costs) - sum(fixed_costs)          # paga o fixo → sobra

for m in range(0, 10000, 1000):      # 0, 1000 ... 9000 (o fim não entra)
    print('Profit/loss: {} com um orçamento de {}'.format(unit_economics(m), m))
```

Cada 1.000 a mais de marketing melhora o resultado em 500 (60 de marketing por bicicleta, sobra de 30). O equilíbrio chega com 6.000.

> [!erro] Limite do modelo
> Supõe que cada real a mais em marketing traz sempre os mesmos clientes. Na prática o retorno cai. Serve para a ordem de grandeza, não para o número exato. Na empresa real, cada canal tem seu próprio **CAC**.

## LTV e CAC :balanca:

A economia por venda ignora quem volta a comprar. Empresas compram **clientes**, e um cliente faz vários pedidos.

```desenho ltv-cac-balanca
```

- **LTV** (*lifetime value*): quanto **lucro bruto** um cliente traz, em média, durante todo o tempo em que compra.
- **CAC** (*customer acquisition cost*): quanto custa trazer um cliente novo.

```formula
LTV = lucro bruto da coorte // clientes da coorte
CAC = gasto com marketing // clientes novos
```

> [!relembrando] ROMI por cliente
> Com LTV e CAC dá para calcular o ROMI por cliente: **ROMI = LTV ÷ CAC**. Empata em 1 (o cliente pagou o que custou para ser trazido). As outras fórmulas de ROI, ROMI e ROAS estão na tabela do [8.1](#c8-1).

> [!regra] Regra de ouro
> **LTV > CAC.** O cliente rende mais do que custou para ser atraído.

> [!ex] Loja de impressoras
> 1 impressora de 300 com margem de 20% = 60. Mais 10 cartuchos de 10 com margem de 50% = 50. **LTV = 110**, CAC = 50. Olhando só a impressora (60), o cliente parecia render quase nada além do CAC.
> Jogo de tratores: pacote inicial de 30 + upgrade de 10 por mês a partir do 2º mês; o jogador médio fica 7 meses: 30 + 6 × 10 = **90**.

Por que lucro bruto e não receita? O cliente só "vale" o que sobra depois de pagar a mercadoria.

## Dos pedidos ao ROMI em pandas

```python
# margin_rate: a margem bruta da loja, um número dado pelo negócio (ex.: 0.5 = 50%)
# 1-3. Coortes e tamanho
orders['order_month'] = orders['order_date'].astype('datetime64[M]')
costs['month'] = costs['date'].astype('datetime64[M]')
first_orders = orders.groupby('uid').agg({'order_month': 'min'}).reset_index()
first_orders.columns = ['uid', 'first_order_month']
cohort_sizes = first_orders.groupby('first_order_month').agg({'uid': 'nunique'}).reset_index()
cohort_sizes.columns = ['first_order_month', 'n_buyers']

# 4-7. Receita por coorte e mês, lucro bruto, idade, LTV
orders_ = pd.merge(orders, first_orders, on='uid')
cohorts = orders_.groupby(['first_order_month', 'order_month']).agg({'revenue': 'sum'}).reset_index()
report = pd.merge(cohort_sizes, cohorts, on='first_order_month')
report['gp'] = report['revenue'] * margin_rate
report['age'] = ((report['order_month'] - report['first_order_month'])
                 / np.timedelta64(1, 'M')).round().astype('int')
report['ltv'] = report['gp'] / report['n_buyers']

# 8-9. CAC e ROMI
monthly_costs = costs.groupby('month').agg({'costs': 'sum'})
report_ = pd.merge(report, monthly_costs, left_on='first_order_month', right_on='month')
report_['cac'] = report_['costs'] / report_['n_buyers']
report_['romi'] = report_['ltv'] / report_['cac']

# 10. Acumular e ler
output = report_.pivot_table(index='first_order_month', columns='age',
                             values='romi', aggfunc='mean')
output.cumsum(axis=1).round(2)          # acumula ao longo da linha (no tempo)
output.cumsum(axis=1).mean(axis=0)      # média entre as coortes: a coorte "típica"
```

- `margin_rate` vira receita em lucro bruto (`gp`); `np.timedelta64(1, 'M')` é a idade do [8.2](#c8-2) (no pandas novo, a conta com ano e mês de lá).
- `left_on` / `right_on`: quando a coluna de ligação tem nome diferente em cada tabela.
- `cumsum`: soma o atual com todos os anteriores ([1, 2, 3] → [1, 3, 6]). `axis=1` anda pela linha.
- `mean(axis=0)` anda pela coluna: a média entre as coortes.
- LTV total de uma coorte = soma da linha: `output.loc['2018-03-01'].sum()`.

**Lendo o ROMI acumulado:** abaixo de 1, ainda não recuperou o que custou trazer o cliente; 1 ou mais, pagou. Na média, a coorte se paga no **4º mês** (idade 3; a contagem começa no 0).

**Quanto o marketing pode gastar por cliente?** O LTV acumulado da coorte média na idade 5 é o **CAC máximo** para o anúncio se pagar em 6 meses.

> [!dica] Tabela para exibir × tabela para calcular
> Para exibir, `.round()` e `.fillna('')` ficam bonitos. Para calcular, deixe os números crus e o NaN como estão: texto vazio quebra `cumsum` e `mean`, que já ignoram NaN.

> [!ex] Demitir o marketing?
> Não. Cada coorte se paga em cerca de 4 meses. O caixa está no vermelho porque a loja passou a crescer rápido: muitos clientes novos chegaram nos últimos meses e ainda não tiveram tempo de se pagar. Olhar só o caixa do mês engana em negócio que cresce.

> [!teste] Teste rápido
> 1. Uma caneca custa R$ 30, e cada uma vendida gasta R$ 18 entre produto e entrega. Os fixos são R$ 6.000 por mês. Quantas canecas pagam o mês?
>
> 2. LTV de R$ 90 e CAC de R$ 120. O que isso diz?
>
> *Respostas: 1) Sobra 30 − 18 = 12 por caneca; 6.000 ÷ 12 = **500** canecas. 2) Cada cliente rende menos do que custou para trazer (ROMI = 0,75): quanto mais clientes, maior o prejuízo. Ou o anúncio fica mais barato, ou o cliente precisa comprar mais.*


# ===== 8.4-metricas-de-usuario =====

---
sprint: 8
sprint_title: Métricas de negócio
cap: "8.4"
title: Métricas de usuário, frameworks e anomalias
fontes: ["84 Métricas de Usuário"]
---

## DAU, WAU e MAU :pessoas:

Quantas pessoas **diferentes** usaram o produto num período. Medem o tamanho do público ativo, não quanto ele paga.

| Sigla | Significa |
|---|---|
| DAU | *Daily Active Users*: usuários únicos por dia |
| WAU | *Weekly Active Users*: por semana |
| MAU | *Monthly Active Users*: por mês |

> [!erro] DAU × 7 não dá o WAU
> Uma semana com 4 pessoas que entram em dias diferentes pode somar 9 acessos diários. O WAU é **4**: quem volta em vários dias conta uma vez só na semana.

```desenho dau-wau-semana
Cada bolinha é um dia em que a pessoa usou o app. Somando os DAU da semana dá 9, mas são só 4 pessoas: WAU = 4.
```

São chamadas de **métricas de vaidade**: quase sempre sobem (app mais velho acumula gente) e reagem devagar ao que se faz no produto. Lançou uma função nova hoje? O MAU nem se mexe. Servem para mostrar o tamanho e o crescimento do público, e são a base do fator de grude.

## Fator de grude (sticky factor)

```formula
Sticky (semana) (%) = DAU // WAU
Sticky (mês) (%) = DAU // MAU
```

De quem usou o app na semana, quantos aparecem num dia comum? Perto de 100% é hábito forte. Se cada um vem só 1 dia por semana: 1/7 ≈ 14%. No app de entrega por drone: DAU 1.536, WAU 8.297 → **18,5%**.

`DAU/WAU` para apps de uso frequente (mensagens, redes sociais). `DAU/MAU` para uso espaçado (entrega, banco).

> [!comp] Fator de grude × retenção de coorte
> A retenção acompanha **um mesmo grupo** semana a semana. O fator de grude é uma **foto** do público geral, misturando novos e antigos.

```python
users_data['session_year'] = users_data['session_start_ts'].dt.year
users_data['session_month'] = users_data['session_start_ts'].dt.month
users_data['session_week'] = users_data['session_start_ts'].dt.isocalendar().week   # curso: .dt.week
users_data['session_date'] = users_data['session_start_ts'].dt.date

dau_total = users_data.groupby('session_date').agg({'id': 'nunique'}).mean()
wau_total = users_data.groupby(['session_year', 'session_week']).agg({'id': 'nunique'}).mean()
mau_total = users_data.groupby(['session_year', 'session_month']).agg({'id': 'nunique'}).mean()

sticky_wau = dau_total / wau_total * 100
```

`nunique` conta pessoas, não sessões. `mean()` transforma um número por período em um só. Ano junto com semana e mês: a semana 19 existe todo ano.

## Sessões por usuário

Sessão é tudo que a pessoa faz entre abrir e fechar o app.

```formula
Sessões por usuário = nº de sessões // nº de pessoas diferentes
```

Perto de 1: a maioria abre uma vez e não volta. Quanto maior, mais o app faz parte da rotina.

```python
spu = users_data.groupby(['session_year', 'session_month']).agg({'id': ['count', 'nunique']})
spu.columns = ['n_sessions', 'n_users']
spu['sess_per_user'] = spu['n_sessions'] / spu['n_users']
```

## ASL: duração média da sessão :relogio:

```python
users_data['session_duration_sec'] = (
    users_data['session_end_ts'] - users_data['session_start_ts']).dt.seconds
```

ASL alto é bom em jogos, streaming e redes sociais. Num despertador, sessão curta é o esperado: lá vale mais olhar a retenção. Quando o ASL cai, investigue (as sessões no celular ficaram curtas? a versão mobile está difícil?).

> [!regra] Média, mediana ou moda?
> Olhe o formato antes (`hist(bins=50)`). Em sino, média e mediana dão quase o mesmo. Com pico e cauda longa, a média engana: no app de drones, a maioria das sessões dura 60 s, mas a média dá 454 s. Use a **mediana**, ou a **moda** quando os valores se repetem muito (os horários foram arredondados para o minuto).

## Frameworks de métricas

**HEART** (Google), foco na experiência:

| Letra | Métrica | Pergunta |
|---|---|---|
| H | *Happiness* (felicidade) | Gostam do produto? |
| E | *Engagement* (engajamento) | Com que frequência usam? |
| A | *Adoption* (adoção) | Quantos usuários novos chegam? |
| R | *Retention* (retenção) | Quantos continuam? |
| T | *Task success* (sucesso da tarefa) | A ação objetivo foi concluída? |

Para cada letra: **objetivo** (o que o produto quer) → **sinal** (o que muda no comportamento) → **métrica** (como virar número). Não precisa usar as cinco: escolha as que respondem à pergunta da vez.

> [!ex] HEART no app de entrega por drone
> | Letra | Objetivo | Sinal | Métrica |
> |---|---|---|---|
> | H | Cliente satisfeito com a entrega | Dá nota alta | Nota média depois do pedido |
> | E | Pedir sempre | Volta durante a semana | Fator de grude (DAU ÷ WAU) |
> | A | Gente nova pedindo | Faz o 1º pedido | Novos clientes por semana |
> | R | Não abandonar o app | Pede de novo no mês seguinte | Retenção da coorte no mês 1 |
> | T | Pedir sem travar | Chega até o pagamento | Conversão do funil de pedido |

**AARRR** ("métricas pirata"), foco no caminho até a receita, como um funil:

```fluxo
Aquisição → Ativação → Retenção → Referência → Receita
```

- **Aquisição:** de onde vêm os clientes?
- **Ativação:** fizeram a ação objetivo logo no começo? No app de drones, é fazer o primeiro pedido; abrir o app não conta.
- **Retenção:** quantos continuam?
- **Referência:** recomendam?
- **Receita:** como aumentar o que entra?

**Quando usar qual:** HEART para saber se a **experiência** está boa (o produto agrada?); AARRR para achar **onde o caminho até a receita** perde gente (como um funil).

## Detecção de anomalias :alerta:

Anomalia é um salto ou queda fora do padrão. O dado mostra que algo aconteceu; descobrir o quê exige olhar o negócio.

```fluxo
Coletar e calcular → Visualizar → Isolar a fatia estranha → Procurar o motivo → Concluir
```

> [!erro] A primeira leitura engana
> Atividade disparou? É quase Natal. Sessões ficaram curtas? Uma atualização tirou a tela que explicava o serviço.
> Suspeitos de sempre: sazonalidade, feriados e problemas técnicos. Confira os três antes de qualquer teoria.

**Fatiar para achar onde crescer:** uma conversão geral "boa" pode esconder pedaços muito ruins (noite 2% contra dia 6%; mobile 2% contra app 7%). Ali um ajuste pequeno rende mais.

> [!ex] Anúncio ou busca: quem fica mais?
> Tire as visitas de 0 s, separe por fonte, compare os histogramas e teste: `st.ttest_ind(ad, organic)`. Anúncio: 60 s em média; busca: 637 s; valor-p ≈ 0. Quem chega pela busca veio procurar aquilo. Vale checar se o anúncio está levando a pessoa certa.

## Ferramentas de análise web (Y.Metrica)

O curso usa a Y.Metrica, da Yandex; no mercado, a mais comum é o Google Analytics. Todas fazem o mesmo: um site que registra as visitas e mostra prontas as métricas deste capítulo (visitantes, sessões, origem, conversão), com gráficos de rolagem e de cliques na página. Quando o painel não basta, elas têm uma API que entrega os dados brutos, uma linha por visita, para analisar no pandas. O acesso é por um **token** (uma senha da API): não deixe ele escrito no notebook que vai compartilhar.

## Soft skill: conheça a empresa antes de responder

"Que métrica você usaria para medir engajamento?" → "Duração média da sessão." Mas o app era de relógio de saúde: abre, olha e fecha. Sessão curta é o normal. Pergunte antes como as pessoas usam o app e o que conta como sucesso.

Antes da entrevista: área, produtos que dão mais lucro, se vende para pessoas (B2C) ou empresas (B2B). Nas duas primeiras semanas: metas, KPIs do setor (*key performance indicators*, os indicadores-chave: as métricas que a empresa escolheu para saber se está batendo a meta), com quem vai trabalhar.

## Bônus: deixar o pandas mais leve

Texto (`object`) é o tipo mais pesado.

```python
df = pd.read_csv('visits.csv', nrows=500)      # prova numa amostra
df.info(memory_usage='deep')                   # peso real das colunas de texto

df = pd.read_csv('visits.csv',
                 dtype={'Device': 'category'},               # poucos valores repetidos
                 parse_dates=['Start Ts', 'End Ts'])         # datas já como datetime
```

Em 500 linhas: 109,7 KB → 16,2 KB. `category` não compensa quando quase todo valor é diferente (ids, URLs).

> [!teste] Teste rápido
> 1. Um app tem DAU médio de 2.000 e MAU de 20.000. Qual o fator de grude mensal, e o que ele diz?
>
> 2. As sessões de um app de despertador duram 15 segundos em média. Isso é um problema?
>
> *Respostas: 1) 2.000 ÷ 20.000 = 10%: de quem usa no mês, só 1 em 10 aparece num dia comum (uso espaçado). 2) Não: num despertador, sessão curta é o esperado. Olhe a retenção, não o ASL.*


# ===== 9.1-hipoteses-em-negocios =====

---
sprint: 9
sprint_title: Decisões de negócio
cap: "9.1"
title: Métricas-chave e hipóteses em negócios
fontes: ["91 Intro Testes de Hip em Negócios"]
---

## Qual métrica importa para a empresa? :alvo:

Toda empresa quer receita e lucro, mas ninguém melhora todas as métricas ao mesmo tempo, e às vezes uma atrapalha a outra. O analista primeiro descobre **o objetivo da empresa agora**.

| Fase (Brigadeiro Express, exemplo inventado) | Métrica |
|---|---|
| Começando: quer ganhar clientes, mesmo lucrando pouco | Receita crescendo |
| Pegou empréstimo: precisa pagar os juros | Lucro operacional (é dele que sai o pagamento da dívida) |
| Madura: os donos vivem dos dividendos | Lucro líquido |

> [!erro] Quando as métricas brigam
> Promoção de 30%: vende mais caixas, a **receita sobe**; ganha menos em cada caixa, a **margem cai**. Se a fase é ganhar cliente, vale. Se os donos dependem do lucro, não.

> [!regra] Regra de ouro
> Antes de escolher a métrica, pergunte: "o que essa empresa está tentando conseguir agora?".

## Métrica antecipada × defasada

| | Antecipada (*leading*) | Defasada (*lagging*) |
|---|---|---|
| Quando aparece | **Antes** do resultado; dá tempo de agir | **Depois**; explica o passado |
| Exemplos | CAC, LTV previsto, conversão, 2ª compra em 30 dias | Receita do trimestre fechado |

```desenho chuva-antecipada
A nuvem escura é a métrica antecipada: ainda dá tempo de pegar o guarda-chuva. O chão molhado é a defasada: só confirma que choveu.
```

Na tabela: **CAC** é quanto custa trazer um cliente novo, e **LTV** é quanto um cliente rende enquanto compra (os dois no [8.3](#c8-3)). O LTV completo só se conhece depois, por isso aqui ele entra como **previsto**: estimado pelas primeiras compras, ele avisa antes se a receita vai vir.

Uma métrica antecipada boa anda junto com o resultado: o Facebook viu que quem tinha 10 amigos continuava postando, ajudou os novos a chegar nos 10 e a retenção subiu. Uma furada sobe sozinha: o streaming mediu filmes vistos no mês grátis; o pessoal assistiu muito e não assinou.

> [!dica] Teste antes de confiar
> "Se essa métrica subir, o resultado que eu quero sobe depois?" Se não dá para responder "sim" com dados, não é métrica antecipada.

## Decomposição de métricas

Toda métrica é uma conta. Abrindo a conta, você vê qual pedaço mexer. Uma mesma métrica pode ser aberta de vários jeitos, todos certos.

```formula
Receita = usuários × conversão × ticket médio
RPV = receita // visitantes
Ticket médio = receita // nº de compras
```

> [!ex] Brigadeiro Express
> 2.000 visitantes × conversão de 3% = 60 pedidos. 60 × ticket de R$ 50 = R$ 3.000. RPV = 3.000 ÷ 2.000 = **R$ 1,50** por visitante.
> Frase para decorar: chega gente → parte compra → cada compra vale um tanto → receita.

```desenho receita-brigadeiro
A receita aberta em pedaços: 2.000 visitantes, 3% compram (60 pedidos), cada pedido vale R$ 50, e o total dá R$ 3.000.
```

> [!erro] Mais visitantes sempre dá mais dinheiro?
> Anúncio numa rede nova trouxe 1.000 visitantes com 1% de conversão: 10 pedidos, R$ 500, RPV caiu para R$ 0,50. Abrindo de outro jeito: gastou R$ 800 para 10 clientes, **CAC = R$ 80**, LTV de R$ 50. Cada cliente dessa rede dá R$ 30 de prejuízo.
>
> Aqui o LTV é **receita** por cliente (R$ 500 ÷ 10), e não lucro bruto como no [8.3](#c8-3). Com o lucro bruto, que é menor, o prejuízo seria ainda maior.
>
> Se uma decomposição não explica o problema, abra a métrica de outro jeito.

## Métricas por parte interessada

Parte interessada (*stakeholder*), no sentido do curso, é quem tem interesse financeiro no resultado.

| Quem | Quer | Acompanha |
|---|---|---|
| Donos e investidores | Negócio valendo mais, dividendos | Receita, lucro |
| Diretor executivo | Bater as metas dos donos | Crescimento de receita e lucro |
| Diretor de marketing | Mais receita e mais verba | Verba, ROMI, receita |
| Responsável técnico | Produto estável, custo de TI sob controle | Tempo fora do ar, bugs, orçamento de TI |
| Clientes | Produto fácil, barato e com retorno | ROI do produto, chamados, horas de suporte |

**Outras fontes de métricas-chave:**

- **P&L** (lucros e perdas): relatório com toda a receita e despesa do período, por área. Para perguntas de dinheiro, como margem.
- **Mapa da jornada do cliente (CJM):** o caminho desde a primeira visita, com o que ele quer e sente em cada etapa. Mostra onde trava.
- **Análise de UX:** teste de usabilidade, rastreamento ocular.
- **Entrevistas com usuários.**

## ROI, ROMI e ROAS :moeda:

A mesma pergunta ("quanto voltou do que gastei?") em três níveis de zoom.

ROI olha o negócio inteiro, ROMI só o dinheiro posto em marketing, ROAS uma única campanha de anúncio (*return on ad spend*: quanto a campanha vendeu para cada real gasto nela).

| | ROI | ROMI | ROAS |
|---|---|---|---|
| Exemplo | Receita 100 mil, custos 80 mil: **25%** | Marketing de 10 mil trouxe 40 mil: (40 − 10) ÷ 10 = **300%** | Custou 2 mil, vendeu 5 mil: **250%** |

> [!erro] O ponto de empate muda
> O ROI e o ROMI sobre a verba **subtraem** o custo: empatar é 0%. O ROAS **não** subtrai: empatar é 100%, e um ROAS de 80% já é prejuízo.

> [!relembrando] As fórmulas
> Todas as fórmulas de ROI, ROMI e ROAS, cada uma com a pergunta que responde, um exemplo e onde empata, estão juntas na tabela do [8.1](#c8-1). O caminho da receita até o lucro líquido também está lá, na seção "Curso × vida real".

## Diário de experimentos

Registro de tudo que a equipe já testou: **o que**, **em que condições** e **qual o resultado**. Existe também o diário de hipóteses (ideias que ainda vão ser testadas).

| Quando | Hipótese | Condições externas | Resultado | Conferido por |
|---|---|---|---|---|
| dez/25 | Site com tema de Natal aumenta a conversão | Época de festas | Conversão igual | Ana |
| mar/26 | Frete grátis acima de R$ 80 aumenta o ticket | Mês sem feriado | Ticket +12% | Bruno |
| jun/26 | Pop-up de cupom na entrada aumenta as compras | Dia dos Namorados | Mais gente saiu do site | Ana |

O chefe viu o concorrente com tema de Natal? O diário mostra que já foi testado e não mexeu na conversão. Não é pão-durice, é cuidado com o dinheiro.

Regras para o diário funcionar: **outra pessoa confere** cada linha; **transparência** para adicionar, alterar e excluir; **formato padrão**; **acesso para todo mundo**. Antes de testar, procure no diário; depois, registre, inclusive o que não funcionou.

## Testar ou não testar?

**Checklist antes do experimento:**

1. Já testaram? (a Great Grain repetiu um teste de avaliações no topo do site que já tinha derrubado a conversão em 30%)
2. Tem limite que não dá para mudar? (contrato, regra, limite técnico)
3. Mexe com outra equipe ou com a meta de alguém?
4. Quanto custa em tempo, dinheiro e receita que pode cair durante o teste?

## De onde vêm as hipóteses :lampada:

- **Brainstorm:** nenhuma crítica durante a sessão; até a ideia mais esquisita é anotada.
- **Fontes:** material de estudo, sua experiência de outra área, concorrentes, feedback de clientes (vendas, suporte, avaliações em lojas de apps), análise de UX, os próprios dados, TRIZ (explicado logo abaixo).
- **A rodada do "porém"**, depois do brainstorm: cada pessoa aponta um ponto fraco, teste já feito ou conflito. Durante o brainstorm, o "porém" mata a ideia antes de crescer; depois, filtra o que vale testar.

> [!def] TRIZ em poucas palavras
> Sigla russa para "teoria da resolução de problemas inventivos". Serve para quando **melhorar uma coisa piora outra**. Você escreve esse conflito e procura como outras áreas já resolveram um parecido.
>
> Exemplo: "quero mais informação na página do brigadeiro, mas página cheia espanta o cliente". Solução conhecida: mostrar só quando a pessoa pede, com um botão "ver ingredientes". Isso já é uma ideia para testar. Para o curso, basta saber o que é.

## Da ideia à hipótese

Hipótese é uma afirmação que um experimento pode confirmar ou derrubar, clara o bastante para todos entenderem igual.

```text
Se [mudança exata] em [lugar],
então [métrica] vai [subir/cair],
desde que [limite ou condição].
```

> [!ex] Lapidando
> Ideia: "Botão de WhatsApp aumenta as vendas."
> Hipótese: "Um botão fixo de WhatsApp no canto da página do produto aumenta a conversão de visita em compra, **desde que** o atendimento responda em até 10 minutos e o ticket médio não caia."

Uma boa hipótese é lógica, testável, não contradiz fatos conhecidos, útil, detalhada e sobre uma área específica. Detalhe demais também atrapalha: cor e fonte são decisão do designer.

> [!erro] A hipótese incompleta da Maria
> Passou a ideia de anúncio pago e esqueceu dois limites: não anunciar em buscas genéricas ("iPhone") e o ROI dos clientes novos tem que ser positivo. A receita subiu, mas cada cliente custou caro demais e a campanha deu prejuízo. A parte do "desde que" é a mais esquecida.

> [!teste] Teste rápido
> 1. Uma loja quer saber **antes** do fim do trimestre se a receita vai subir. Qual acompanhar: a receita do trimestre passado ou a 2ª compra em 30 dias?
>
> 2. O que falta nesta hipótese: "Se o frete for grátis, as vendas vão subir"?
>
> *Respostas: 1) A 2ª compra em 30 dias, que é antecipada, desde que os dados mostrem que ela anda junto com a receita. 2) Falta onde e a partir de que valor o frete é grátis, qual métrica exata, e o "desde que" (por exemplo, desde que a margem não caia).*


# ===== 9.2-metodo-experimental =====

---
sprint: 9
sprint_title: Decisões de negócio
cap: "9.2"
title: Escolhendo o método experimental
fontes: ["92 Escolhendo um método experimental"]
---

Com a lista de hipóteses pronta (capítulo [9.1](#c9-1)), o próximo passo é decidir **como testar cada uma**. Cada tipo de método responde a um tipo de pergunta, e usar o errado dá uma resposta que não serve.

## Qualitativo × quantitativo

| | Qualitativo | Quantitativo |
|---|---|---|
| Responde | **O quê? Como? Por quê?** | **Quanto?** |
| Como | Entrevista, observação, rastreamento ocular | Mexe em algo e mede com muita gente |
| Mostra | A motivação do usuário: o que busca e por que age assim | O tamanho do efeito, com precisão |
| Limites | Pouca gente: não generaliza nem mede o tamanho do efeito. Viés: o pesquisador dá mais peso ao que confirma a hipótese, e quem responde diz o que soa bem | Não explica o motivo; interpretar o número pode ser difícil |

> [!ex] No curso: a newsletter da Jessica
> **Qualitativo:** rastreamento ocular com alguns usuários mostrou o que eles leem e por quê, mas não quantos pensam igual (e, observados, eles agem diferente).
>
> **Quantitativo:** trocou o assunto do e-mail e a conversão para o site subiu 20%, mas nunca soube o motivo.
>
> Sozinho, nenhum dos dois conta a história inteira. Juntos se completam.

> [!regra] Regra para escolher
> Tem "porque" na hipótese? **Qualitativo.** Ex.: "os clientes compram porque buscam segurança".
>
> Pede número ou parcela? **Quantitativo.** Ex.: "qual parcela dos usuários quer mais funções?".

## Métodos qualitativos

Cinco jeitos de entender o "por quê", cada um para um tipo de dúvida.

| Método | Como é | Responde |
|---|---|---|
| Entrevista em profundidade | Conversa longa (mais de 30 min), com muita confiança; a pessoa quase não sente que é entrevista. O roteiro é só ponto de partida. Exige preparo e entrevistador experiente | Motivos e necessidades escondidos |
| Entrevista com especialista | Conversa detalhada com um profissional da área: a visão técnica, não a do usuário comum | Quem já resolveu esse problema e como; descarta hipóteses já testadas |
| Entrevista de problema | Descobre se o usuário **tem mesmo** a necessidade que o produto quer resolver | O problema existe? |
| Análise de UX | Mostra onde o usuário trava ao usar a interface | O que atrapalha na tela |
| Grupo focal | Discussão em grupo de **no máximo 10 pessoas**. Monte vários grupos **homogêneos** (mesma idade, profissão, perfil): você vê a opinião de um tipo de usuário e a conversa flui | A opinião de um perfil de usuário |

> [!erro] Entrevista de problema: pergunte sobre o passado
> Errado (futuro): "Você compraria brigadeiro de pistache?", "Quanto pagaria por uma caixa?". Sobre o futuro, todo mundo "compraria".
>
> Certo (presente ou passado): "Da última vez que quis um doce depois do almoço, o que comprou?", "Quanto pagou?".
>
> As pessoas falam do problema com sinceridade até começarem a pensar no preço.

> [!dica] Quali que vira quanti
> Feito com muita gente, o estudo qualitativo também dá números, como a parcela de usuários que deu uma certa opinião.

## Métodos quantitativos

Para responder "quanto?": perguntar para muita gente, olhar os dados que já existem ou fazer um teste A/B.

**Pesquisa.** Muita gente responde às mesmas perguntas, quase sempre escolhendo opções de uma lista (telefone, site, e-mail, mensagem). Anônimas, as pessoas são mais sinceras. O risco é **a pergunta empurrar a resposta**: "Nosso brigadeiro não é o melhor da cidade?" empurra; "Que nota de 1 a 5 você dá para o brigadeiro?" não.

**Dados que já existem.** Às vezes a hipótese já pode ser checada, direta ou indiretamente, com dados da empresa: pedidos ao suporte, comentários e discussões online mostram quais funções os usuários mais querem. Também ajudam a decidir **quais hipóteses testar primeiro**.

**Teste A/B.** O tráfego é dividido em grupos. O **grupo de controle (A)** vê a página original; o **grupo de teste (B)** vê a versão nova. Coletam-se visualizações, cliques e compras, calculam-se as métricas e compara-se B com A. É um dos métodos mais usados e mais precisos.

> [!ex] No curso: o botão "Comprar" do Tom
> | Grupo | Usuários | Inscrições | Conversão |
> |---|---|---|---|
> | A · botão pequeno | 14.000 | 140 | 1% |
> | B · botão grande | 14.000 | 175 | 1,25% |
>
> 1,25 ÷ 1 = 1,25: **25% a mais** de conversão em termos relativos, ou **0,25 ponto percentual** em termos absolutos. O botão grande foi para todo mundo. A lição não mostra o teste, mas a conta fecha: com 14.000 pessoas por grupo, o valor-p da diferença dá cerca de 0,047, logo abaixo de 0,05. Passou do acaso, por pouco.

> [!regra] Qual usar?
> Comparar duas versões de uma página (mudar o desenho de um bloco ou mudar ele de lugar): **teste A/B**.
>
> Medir o quanto os usuários querem algo: **dados que já existem** (suporte, comentários) ou **pesquisa**.

## Teste A/B: prós e contras :balanca:

O método mais preciso, e também o mais caro e o mais fácil de estragar.

**O que dá para comparar:** qualquer métrica em que os grupos possam ser diferentes (conversão, ticket médio, profundidade de acesso, nº de pedidos, nº de cliques, parcela que volta, parcela que desiste em cada etapa). E não só páginas de site: remédios (um teste desse tipo em 1747 achou a cura do escorbuto), scripts de venda, bases de assinantes, técnicas de fabricação.

| Prós | Contras |
|---|---|
| **Preciso:** o método mais preciso da pesquisa de marketing | **Caro e trabalhoso** |
| **Universal:** serve para quase qualquer área | **Demorado** |
| **Aguenta macrodados:** funciona com volumes grandes | **Exige dados bons:** um detalhe esquecido na configuração joga o teste inteiro fora |
| | **Exige muitos dados** |
| | **Sensível ao ambiente:** fatores de fora mexem nos resultados |

**O que o teste precisa para funcionar.** Fora do laboratório, A e B nunca diferem só na mudança testada. O jeito é fazer **os fatores de fora atingirem os dois por igual**:

- **Divisão aleatória** dos usuários entre os grupos;
- **Grupos grandes**, para a lei dos grandes números e o teorema central do limite ([4.3](#c4-3)) funcionarem.

Sem dados suficientes: aceite menos precisão ou use outro método.

```desenho ab-sorteio
Cada visitante é sorteado para A ou B. A Páscoa atinge os dois grupos igual, então a única diferença que sobra é o botão.
```

> [!erro] Divisão errada × divisão certa (Brigadeiro Express)
> **Errada:** A = clientes de São Paulo, B = clientes do Rio. Se B vender mais, foi o botão novo ou foi a cidade?
>
> **Certa:** cada visitante é sorteado para A ou B. Se cair a semana da Páscoa no meio, ela pega os dois grupos igual.

## Teste A/B no pandas: qual grupo converteu mais? :pessoas:

Os dados do teste chegam dia a dia: quantos visitantes e quantos pedidos cada grupo teve em cada data. Para saber qual versão funcionou melhor, **soma tudo por grupo** e calcula a conversão de cada um.

```fluxo
Tira a data → Junta por grupo → Soma tudo → Pedidos ÷ visitantes
```

> [!ex] Brigadeiro Express (números inventados)
> | date | group | visitors | orders |
> |---|---|---|---|
> | 01/03 | A | 500 | 10 |
> | 02/03 | A | 520 | 11 |
> | 01/03 | B | 510 | 14 |
> | 02/03 | B | 490 | 13 |
>
> Somando por grupo: A = 1.020 visitantes e 21 pedidos; B = 1.000 e 27. Conversão: 21 ÷ 1.020 = 0,0206 e 27 ÷ 1.000 = 0,0270. **Na amostra, B converteu mais.**

```python
# 1. junta por grupo
data_new = (
    data.drop(['date'], axis=1)              # joga fora a coluna date (axis=1 = coluna)
    .groupby('group', as_index=False)        # junta por grupo; group continua coluna
    .agg({'visitors': 'sum',                 # soma os visitantes
          'orders': 'sum'})                  # soma os pedidos
)
# 2. conversão com 4 casas
data_new['ordersToVisitorsRatio'] = (
    (data_new['orders'] / data_new['visitors'])   # pedidos ÷ visitantes
    .map(lambda x: "{0:.4f}".format(x))           # vira texto, 4 casas
)
```

> [!erro] Armadilha: o .format vira texto
> Depois do `.format`, a coluna guarda **texto** ("0.0206"), não número. Não dá mais para fazer conta com ela. Se a ideia é só arredondar e continuar calculando, use `.round(4)`.

### B ganhou mesmo?

**Não dá para dizer.** B converteu mais **nesta amostra**, mas a diferença é pequena e os grupos têm só uns mil visitantes. Fazendo o teste estatístico próprio para comparar duas conversões (ele vem mais à frente no curso), o valor-p dá cerca de **0,34**: bem acima de 0,05. Mesmo com A e B iguais, uma diferença desse tamanho ou maior apareceria só por sorte do sorteio em cerca de um a cada três testes. Conclusão: ainda não dá para trocar A por B; o certo é continuar o teste com mais gente.

Compare com o botão do Tom, lá em cima: com 14.000 pessoas por grupo, a diferença passou do acaso.

> [!relembrando] Valor-p (capítulo 4.3)
> O valor-p é a chance de aparecer uma diferença **desse tamanho ou maior** se A e B, no fundo, fossem iguais. O **alpha** é o limite combinado antes do teste (quase sempre 0,05): é o risco que você aceita de achar diferença onde não tem. Regra de bolso: valor-p abaixo do alpha, a diferença é real; acima, **não decida** ainda. Detalhes no [4.3](#c4-3).

## lambda, map e o molde do format

**lambda** é uma função pequena, sem nome, montada na hora. O que ela faz é o que vem depois dos dois pontos: `lambda x: x * 100` vira porcentagem; `lambda x: "boa" if x > 0.025 else "fraca"` classifica.

**map** leva cada valor da coluna, um por um, até a função e põe o resultado no lugar: `pd.Series([1, 2, 3]).map(lambda x: x * 3)` dá 3, 6, 9.

**O molde `"{0:.4f}"`:** o número antes dos dois pontos é a **posição** do valor dentro do `.format()`, contando do zero como nas listas; `.4f` quer dizer 4 casas decimais (f = decimal). `"{0} comprou {1} brigadeiros".format("Ana", 5)` dá "Ana comprou 5 brigadeiros". Com um valor só, `"{:.4f}"` dá no mesmo; em f-string, `f"{x:.4f}"`.

> [!dica] Por que precisa do map ali?
> O `.format` formata **um número por vez** (com a coluna inteira dá `TypeError`), então o `map` entrega um de cada vez. Só para arredondar, `.round(4)` resolve direto na coluna.

> [!comp] map × apply
> Numa coluna, fazem o mesmo. Numa tabela, o `apply` com `axis=1` manda **a linha inteira**: em `lambda x: x['number'] * 3`, o `x` é a linha.

## "B é quase 20% melhor": de onde vem?

Este é um terceiro exemplo, separado do Brigadeiro e do Tom, só para treinar a conta. Na lição do curso, um teste deu A com 1,05% de conversão e B com 1,25% (os números vêm do texto da lição; não há tabela por trás). Dá para medir a diferença de dois jeitos, e os dois estão certos:

```formula
Diferença absoluta (p.p.) = conversão B − conversão A
Razão = conversão B // conversão A
Diferença relativa (%) = (razão − 1) × 100
```

```desenho pp-relativo
A mesma subida medida de dois jeitos. No preço: R$ 1 ou 20%. Na conversão: 0,20 ponto percentual ou 19%.
```

> [!ex] As duas contas
> **Absoluta:** 1,25 − 1,05 = **0,20 ponto percentual**.
>
> **Relativa:** 1,25 ÷ 1,05 = 1,19 → **19% a mais**.
>
> É como o brigadeiro de R$ 5 que foi para R$ 6: subiu R$ 1 ou 20%. Errado seria dizer "20 pontos percentuais", que levaria B a 21,05%.
>
> E os 19% também são **da amostra**: só viram resultado de verdade se a diferença passar no teste (valor-p abaixo do alpha).

> [!teste] Teste rápido
> 1. "Os clientes desistem no carrinho porque o frete assusta." Método qualitativo ou quantitativo?
>
> 2. A conversão foi de 2% para 3%. Quanto subiu em pontos percentuais e em termos relativos?
>
> *Respostas: 1) Qualitativo: tem "porque", você quer o motivo. Para saber quantos desistem, aí é quantitativo. 2) 1 ponto percentual, ou 50% a mais (3 ÷ 2 = 1,5).*
