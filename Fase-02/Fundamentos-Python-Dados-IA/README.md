# Fundamentos de Python para Dados e IA

Disciplina da Fase 2 da Pós Tech Data Analytics, da FIAP.

## Objetivo

A disciplina começa pelo uso da inteligência artificial no trabalho de quem analisa dados: um assistente de IA escreve o código em Python, e nós executamos, conferimos e interpretamos os resultados com uma base real. Nas aulas seguintes, estudamos os fundamentos da linguagem, para que você consiga ler, entender e ajustar o código que usa: variáveis, tipos, condicionais e repetição, orientação a objetos, estruturas de dados, funções e módulos.

## Aulas

| Aula | Título | Conteúdo | Materiais |
|---|---|---|---|
| 1 | Uso da IA no mercado de trabalho | IA generativa no trabalho do analista, programação por instruções em linguagem natural (vibe coding), leitura de arquivos CSV, médias, comparações, gráficos de barras e revisão humana dos resultados | [Aula 1](Aula-01/README.md) |
| 2 | Introdução a Python orientado a objetos e fundamentos da programação | Variáveis, tipos, operadores, `None`, condicionais e operadores lógicos; repetição com `for` e `while`; classes, instâncias, atributos e métodos | [Aula 2](Aula-02/README.md) |
| 3 | Estruturas de dados e operações básicas | Listas, dicionários, tuplas e conjuntos; pandas: `Series`, `DataFrame`, seleção, filtros, novas colunas, valores ausentes e duplicados; contadores, acumuladores e indicadores, com o denominador de cada média e percentual | [Aula 3](Aula-03/README.md) |
| 4 | Funções, módulos e boas práticas | Funções com parâmetros, valores padrão e retorno; `map()`, `apply()`, `lambda` e operações vetorizadas na base da Aula 1; `groupby()`, `agg()` e gráficos com Plotly; módulo próprio, docstrings, PEP 8, `requirements.txt` e testes com `assert` | [Aula 4](Aula-04/README.md) |

Na Aula 1, o trabalho é feito no VS Code com um assistente de IA ou em um chat que executa código. Nas aulas 2 a 4, as atividades usam notebooks no Google Colab ou no VS Code; a partir da Aula 3, eles usam também a biblioteca pandas, e na Aula 4 voltam à base de 395 estudantes da Aula 1. Cada uma dessas aulas tem dois notebooks: um de acompanhamento, com as células de prática vazias, e um completo, com o código implementado e os exercícios resolvidos.

## Materiais disponíveis

- [Aula 1: contexto, base de dados e orientações](Aula-01/README.md)
  - [estudantes.csv](Aula-01/dados/estudantes.csv)
  - [Dicionário de dados](Aula-01/dados/dicionario_estudantes.md)
- [Aula 2: fichas de alunos, condicionais, repetição e a classe Aluno](Aula-02/README.md)
  - [Notebook de acompanhamento](Aula-02/Aula-02-Fundamentos-de-Python.ipynb), com as células de prática vazias
  - [Notebook completo](Aula-02/Aula-02-Fundamentos-de-Python-Completo.ipynb), com o código implementado e os exercícios resolvidos

- [Aula 3: estruturas de dados, pandas e indicadores da turma](Aula-03/README.md)
  - [Notebook de acompanhamento](Aula-03/Aula-03-Estruturas-de-Dados-e-Operacoes-Basicas.ipynb), com as células de prática vazias
  - [Notebook completo](Aula-03/Aula-03-Estruturas-de-Dados-e-Operacoes-Basicas-Completo.ipynb), com o código implementado e os exercícios resolvidos

- [Aula 4: funções, módulos, testes e a base da Aula 1](Aula-04/README.md)
  - [Notebook de acompanhamento](Aula-04/Aula-04-Funcoes-Modulos-e-Boas-Praticas.ipynb), com as células de prática vazias
  - [Notebook completo](Aula-04/Aula-04-Funcoes-Modulos-e-Boas-Praticas-Completo.ipynb), com o código implementado e os exercícios resolvidos
  - [Módulo analise_escolar.py](Aula-04/analise_escolar.py), [testes](Aula-04/test_analise_escolar.py) e [requirements.txt](Aula-04/requirements.txt)
