# Aula 4: Funções, módulos e boas práticas

## O problema

Na Aula 1, um assistente de IA escreveu o código que comparou as notas de Matemática de 395 estudantes de duas escolas públicas de Portugal, e a pergunta da aula foi: *se a média geral caiu, significa que todos os estudantes pioraram?* Nas Aulas 2 e 3, aprendemos a ler esse código. Nesta aula, escrevemos as regras da análise como funções, aplicamos essas funções à mesma base, calculamos indicadores por grupo e reunimos tudo em um módulo testado. As perguntas que guiam a aula são:

- Como as notas evoluíram entre o 1º e o 2º período?
- Existem diferenças entre as escolas?
- Como o desempenho varia conforme as faltas?
- Como organizar o código para que outra pessoa reproduza a análise e saiba quando uma regra foi alterada?

## Objetivos

- Definir e chamar funções com parâmetros, valores padrão e `return`, entendendo a diferença entre `return` e `print()` e o escopo local.
- Aplicar funções a colunas e linhas de um `DataFrame` com `map()`, `apply()` e funções `lambda`, e reconhecer quando uma operação vetorizada resolve melhor.
- Calcular contagens, médias e percentuais por grupo com `groupby()` e `agg()`, conferindo os denominadores, e mostrar os resultados com Plotly.
- Organizar as funções em um módulo, documentá-las, testá-las com `assert` e registrar as dependências em `requirements.txt`.

## Arquivos da aula

| Arquivo | Para que serve |
|---|---|
| [`Aula-04-Funcoes-Modulos-e-Boas-Praticas.ipynb`](Aula-04-Funcoes-Modulos-e-Boas-Praticas.ipynb) | Notebook de acompanhamento: explicações e células de prática vazias, para programar junto com a aula e resolver os exercícios. [Abrir no Colab](https://colab.research.google.com/github/ariel-velardo/FIAP-Data-Analytics/blob/main/Fase-02/Fundamentos-Python-Dados-IA/Aula-04/Aula-04-Funcoes-Modulos-e-Boas-Praticas.ipynb) |
| [`Aula-04-Funcoes-Modulos-e-Boas-Praticas-Completo.ipynb`](Aula-04-Funcoes-Modulos-e-Boas-Praticas-Completo.ipynb) | Notebook completo: o mesmo conteúdo com todo o código, as saídas e os exercícios resolvidos. [Abrir no Colab](https://colab.research.google.com/github/ariel-velardo/FIAP-Data-Analytics/blob/main/Fase-02/Fundamentos-Python-Dados-IA/Aula-04/Aula-04-Funcoes-Modulos-e-Boas-Praticas-Completo.ipynb) |
| [`analise_escolar.py`](analise_escolar.py) | Módulo com as funções construídas na aula, documentadas com docstrings. |
| [`test_analise_escolar.py`](test_analise_escolar.py) | Sete testes simples, escritos com `assert`, para as funções do módulo, incluindo fronteiras, zero, notas ausentes e denominadores. |
| [`requirements.txt`](requirements.txt) | Dependências do projeto: pandas, Plotly e nbformat. |
| [`dados/estudantes.csv`](dados/estudantes.csv) | A base da Aula 1, sem nenhuma alteração (cópia idêntica de `Aula-01/dados/estudantes.csv`). |

Os dois notebooks têm as mesmas seções e as mesmas células, na mesma ordem. Cada célula vazia do notebook de acompanhamento tem, na mesma posição do notebook completo, a implementação correspondente. Tente resolver antes de consultar.

| Tema | Seções do notebook |
|---|---|
| Introdução a funções em Python | 1. Por que escrever funções · 2. Parâmetros, argumentos e retorno · 3. Valores padrão · 4. Escopo local · 5. Reutilização |
| Funções aplicadas aos dados com pandas | 6. Preparando o ambiente · 7. Lendo e conferindo a base · 8. `map()` · 9. Operações vetorizadas e `apply()` · 10. Uma função que recebe e devolve um DataFrame |
| Indicadores, agrupamentos e visualizações | 11. Como as notas evoluíram? · 12. `groupby()` e `agg()` · 13. Uma função para resumir grupos · 14. Gráficos com Plotly · 15. Notas e faltas |
| Módulos, testes e boas práticas | 16. Funções, métodos, módulos, pacotes e bibliotecas · 17. A análise inteira com o módulo · 18. Boas práticas · 19. Testes com `assert` · 20. Dependências e reprodutibilidade · 21. De volta à Aula 1 · 22. Exercícios · 23. Referências |

## A base de dados

`dados/estudantes.csv` é a mesma base da Aula 1: 395 estudantes, 13 colunas, notas de Matemática do 1º e do 2º período na escala de 0 a 10 e nenhum valor ausente. As 13 notas zero do 2º período são registros da base original, sem explicação na fonte, e não foram alteradas: na aula, uma nota zero é tratada como nota válida, e uma nota ausente (`None`, `NaN` ou `pd.NA`) é tratada à parte, como "Sem nota". Como os 13 zeros pesam nas médias, a seção 15 faz uma análise de sensibilidade: a análise principal usa todos os registros, e um cenário sem os zeros aparece só como alternativa de investigação. A descrição de cada coluna está no [dicionário de dados da Aula 1](../Aula-01/dados/dicionario_estudantes.md).

Fonte: base **Student Performance**, de Paulo Cortez e Alice Silva (Universidade do Minho), publicada no [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/320/student+performance) sob a licença [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Citação: CORTEZ, P. Student Performance. UCI Machine Learning Repository, 2008. Disponível em: <https://doi.org/10.24432/C5TG7T>. A adaptação para a aula (colunas em português, notas divididas por 2, escolas renomeadas e matrícula criada) está descrita no dicionário.

## Como abrir e executar

**No Google Colab:** use os links **Abrir no Colab** da tabela acima. A célula da seção 6 baixa a base, o módulo, os testes e o `requirements.txt` do repositório para o ambiente do Colab; pandas e Plotly já vêm instalados. Se o download falhar, envie os arquivos pelo painel **Arquivos**, à esquerda, mantendo `estudantes.csv` dentro de uma pasta `dados`. Para guardar o que você programou, use **Arquivo > Salvar uma cópia no Drive**.

**No VS Code:** baixe a pasta `Aula-04` inteira (ou o repositório, em **Code > Download ZIP**) e abra a pasta no VS Code, com as extensões Python e Jupyter instaladas. No terminal, na pasta da aula, crie um ambiente virtual e instale as dependências uma vez:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows; no macOS e no Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Abra o notebook e escolha o Python do ambiente `.venv` como kernel. O notebook encontra a base e o módulo na própria pasta, com caminhos relativos.

**Testes:** com o ambiente ativado, na pasta da aula, execute `python test_analise_escolar.py`. O resultado esperado é `7 de 7 testes passaram`.

Execute as células de cima para baixo. Se algo sair diferente do esperado, reinicie o kernel e execute todas as células de novo. O notebook exige Python 3.10 ou mais recente.

## Versões testadas

As saídas do notebook completo foram geradas com Python 3.13, pandas 2.2.3 e Plotly 5.24.1, as versões do Google Colab em dezembro de 2026. O notebook e os testes também foram executados sem erros com Python 3.10 (pandas 2.2.3 e Plotly 5.24.1) e com Python 3.13, pandas 3.1.2 e Plotly 7.2.0. No pandas 3, as colunas de texto aparecem com o tipo `str` em vez de `object`; os resultados numéricos são os mesmos.

Os gráficos do Plotly aparecem no Colab e no VS Code, mas não na visualização de notebooks do próprio GitHub.

## Referências principais

- Python Software Foundation. [Mais ferramentas de controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html) (funções) e [Módulos](https://docs.python.org/pt-br/3/tutorial/modules.html). O tutorial do Python, capítulos 4 e 6.
- van Rossum, G.; Warsaw, B.; Coghlan, A. [PEP 8 – Style guide for Python code](https://peps.python.org/pep-0008/). Goodger, D.; van Rossum, G. [PEP 257 – Docstring conventions](https://peps.python.org/pep-0257/).
- McKinney, W. [Python for Data Analysis](https://wesmckinney.com/book/), 3. ed. (2022), capítulos 5, 7 e 10.
- pandas Development Team. [Documentação do pandas](https://pandas.pydata.org/docs/): `Series.map`, `DataFrame.apply`, `value_counts`, dados ausentes e `groupby`.
- Plotly. [Plotly Express in Python](https://plotly.com/python/plotly-express/).
- Wilson, G. et al. [Good enough practices in scientific computing](https://doi.org/10.1371/journal.pcbi.1005510). PLOS Computational Biology (2017).

A lista completa, com as datas de acesso, está no final dos dois notebooks.
