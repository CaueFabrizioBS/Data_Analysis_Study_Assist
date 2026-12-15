# Assistente de estudos · Análise de Dados (TripleTen)

Três partes:

1. **Guia em PDF** (`Guia_de_Estudos_DA.pdf`): índice de tarefas "Quero..." (`data/tarefas.yaml`), sumário clicável, botão "↑ Sumário" em todas as páginas, capítulos por sprint, dicionários de fórmulas, siglas e métodos (A–Z) e de SQL (por tarefa).
2. **Treino de código** (`treino/`): exercícios curtos de programação tirados dos capítulos, feitos no VS Code e conferidos na hora, sem internet e sem Claude.

   ```powershell
   python treino/novo.py
   ```

   Sorteia um exercício e abre no VS Code. Quando terminar, `python treino/checar.py` confere (`--dica` dá uma ajuda, `--solucao` mostra uma resposta). `python treino/novo.py 3.3` sorteia de um capítulo; `--lista` mostra tudo e a sequência de dias. Os exercícios ficam em `treino/exercicios.py`; capítulo novo ganha exercício novo lá.
3. **Dúvida de colega**: o robô "Colega DA" no Telegram manda uma dúvida em dias úteis (~10:37 e ~15:37) e você explica com as suas palavras. O carteiro é `desk/telegram.py`; o token fica em `desk/.telegram.env`, fora do Git. Para conversar pelo app do Claude, o projeto "Colega DA" usa `desk/colega-da/instrucoes.md` e `desk/colega-da/guia-texto.md`.

## Como atualizar o guia

1. Novo capítulo no Drive (`G:\My Drive\Triple Ten`) → peça ao Claude para transcrever para `content/sN/N.M-nome.md`.
2. Fórmulas e siglas novas vão em `data/formulas.yaml` e `data/siglas.yaml`.
3. Gere o PDF:

```powershell
python build/build_pdf.py
```

O build também copia o PDF para `G:\My Drive\Triple Ten\Guia de Estudos\` (Drive sincronizado). Essa subpasta não é material de estudo: não transcrever.

Erros encontrados nas anotações ficam registrados em `REVISAO.md`.
