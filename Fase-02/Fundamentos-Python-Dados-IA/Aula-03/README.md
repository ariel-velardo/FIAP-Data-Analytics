# Aula 3: Estruturas de dados e operações básicas

## O problema

As quatro fichas do 8º ano A da Aula 2 (Lia, Bia, Davi e Caio) agora precisam ser tratadas como uma turma. Nesta aula, guardamos a turma nas estruturas de dados do Python, levamos as fichas para uma tabela do pandas e calculamos os indicadores que a coordenação acompanha. As perguntas que guiam a aula são:

- Como guardar a turma inteira e encontrar um aluno pela matrícula?
- Como transformar as fichas em uma tabela?
- Que perguntas a tabela responde, e como conferir a qualidade dos dados antes de responder?
- Que indicadores resumem a turma, e sobre qual total cada um foi calculado?

Ao longo dos notebooks também respondemos à pergunta deixada na Aula 2 sobre dois alunos com o mesmo nome: quem identifica o aluno é a matrícula, e é ela que conferimos.

## Objetivos

- Guardar e consultar dados em listas, dicionários, tuplas e conjuntos, escolhendo a estrutura adequada.
- Montar um `DataFrame` a partir de estruturas do Python e selecionar linhas e colunas com colchetes, `loc` e `iloc`.
- Criar e atualizar colunas, filtrar registros e identificar valores ausentes e matrículas repetidas.
- Calcular contagens, médias e percentuais com contadores, acumuladores e pandas, conferindo o denominador de cada indicador.

## Os notebooks

A aula tem dois notebooks, com as mesmas seções e as mesmas células, na mesma ordem:

| Notebook | Para que serve | Abrir |
|---|---|---|
| [`Aula-03-Estruturas-de-Dados-e-Operacoes-Basicas.ipynb`](Aula-03-Estruturas-de-Dados-e-Operacoes-Basicas.ipynb) | Notebook de acompanhamento. Traz as explicações e as células de prática vazias, para você programar junto com a aula e resolver os exercícios. | [Abrir no Colab](https://colab.research.google.com/github/ariel-velardo/FIAP-Data-Analytics/blob/main/Fase-02/Fundamentos-Python-Dados-IA/Aula-03/Aula-03-Estruturas-de-Dados-e-Operacoes-Basicas.ipynb) |
| [`Aula-03-Estruturas-de-Dados-e-Operacoes-Basicas-Completo.ipynb`](Aula-03-Estruturas-de-Dados-e-Operacoes-Basicas-Completo.ipynb) | Notebook completo. Traz o mesmo conteúdo com todo o código implementado, as saídas e os exercícios resolvidos, para consulta e conferência. | [Abrir no Colab](https://colab.research.google.com/github/ariel-velardo/FIAP-Data-Analytics/blob/main/Fase-02/Fundamentos-Python-Dados-IA/Aula-03/Aula-03-Estruturas-de-Dados-e-Operacoes-Basicas-Completo.ipynb) |

Cada célula vazia do notebook de acompanhamento tem, na mesma posição do notebook completo, a implementação correspondente. Tente resolver antes de consultar.

Os dois seguem a ordem da aula:

| Tema | Seção | Assunto |
|---|---|---|
| Estruturas de dados em Python | 1 | Listas: índice, `len()`, `append()` e `in` |
| Estruturas de dados em Python | 2 | Dicionários: chaves, valores e a matrícula repetida |
| Estruturas de dados em Python | 3 | Tuplas, desempacotamento e conjuntos |
| Introdução ao pandas | 4 | Por que usar o pandas? |
| Introdução ao pandas | 5 | `Series`: uma coluna com índice |
| Introdução ao pandas | 6 | `DataFrame`: a tabela da turma |
| Introdução ao pandas | 7 | Selecionando colunas: `Series` ou `DataFrame` |
| Introdução ao pandas | 8 | Índice e matrícula |
| Manipulação e exploração | 9 | Primeira olhada na tabela: `head()`, `shape`, `columns`, `dtypes` e `info()` |
| Manipulação e exploração | 10 | Selecionando linhas com `loc` e `iloc` |
| Manipulação e exploração | 11 | Filtros condicionais |
| Manipulação e exploração | 12 | Criando e atualizando colunas: `media` e `situacao` |
| Manipulação e exploração | 13 | Ordenando com `sort_values()` |
| Manipulação e exploração | 14 | Valores ausentes: zero não é nota em branco |
| Manipulação e exploração | 15 | Registros e matrículas duplicados |
| Consolidação e indicadores | 16 | Contadores e acumuladores com Python puro |
| Consolidação e indicadores | 17 | Os mesmos indicadores com pandas |
| Consolidação e indicadores | 18 | Simulação: a segunda nota de Bia, em uma cópia |
| Consolidação e indicadores | 19 | Tabela consolidada e resumo da turma |
| Consolidação e indicadores | 20 | Exercícios, com os erros mais comuns |
| Consolidação e indicadores | 21 | Referências |

## As fichas da aula

Todos os dados são fictícios e são os mesmos da Aula 2. Nos notebooks, a matrícula repetida e a segunda nota de Bia (6.0) são testadas em cópias da turma; a tabela `boletim` mantém sempre os valores abaixo.

| Matrícula | Nome | Idade | Ano | Turma | 1ª nota | 2ª nota |
|---|---|---|---|---|---|---|
| 001 | Lia | 13 | 8 | A | 8.0 | 6.0 |
| 002 | Bia | 13 | 8 | A | 8.0 | ainda não lançada |
| 003 | Davi | 14 | 8 | A | 5.0 | 6.0 |
| 004 | Caio | 13 | 8 | A | 0.0 | 8.0 |

A regra de situação do boletim também é a da Aula 2: com as duas notas lançadas, média maior ou igual a 7 atinge a média e média abaixo de 7 vai para recuperação; com alguma nota ausente, o boletim fica pendente.

## Como abrir os notebooks

Os notebooks usam Python 3 e a biblioteca pandas, sem arquivos de dados. As saídas do notebook completo foram geradas com Python 3.13 e pandas 2.2.3, a combinação instalada no Google Colab em dezembro de 2026. O código também foi testado com Python 3.10 e pandas 2.2.3 e com Python 3.13 e pandas 3.1.2. No pandas 3, as colunas de texto aparecem com o tipo `str` em vez de `object`; as seções 7 e 9 explicam essa diferença.

**No Google Colab:** use os links **Abrir no Colab** da tabela acima. O pandas já vem instalado. Outra opção é baixar o arquivo `.ipynb` e enviá-lo pelo menu **Arquivo** do Colab. Para guardar o que você programou, salve uma cópia no seu Google Drive (**Arquivo > Salvar uma cópia no Drive**).

**No VS Code:** baixe o arquivo, abra-o no VS Code com as extensões Python e Jupyter instaladas e escolha um kernel Python quando o editor pedir. Se aparecer `ModuleNotFoundError: No module named 'pandas'`, instale o pandas uma vez no ambiente desse kernel, pelo terminal:

```bash
pip install pandas
```

Execute as células de cima para baixo. Se algo sair diferente do esperado, reinicie o kernel (no Colab, o ambiente de execução) e execute todas as células de novo.

## Referências principais

- Python Software Foundation. [Estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html). O tutorial do Python, capítulo 5.
- McKinney, W. [Python for Data Analysis](https://wesmckinney.com/book/), 3. ed. (2022), capítulo 5.
- McKinney, W. [Data structures for statistical computing in Python](https://doi.org/10.25080/Majora-92bf1922-00a). Proceedings of the 9th Python in Science Conference (2010).
- pandas Development Team. [Guia do usuário do pandas](https://pandas.pydata.org/docs/user_guide/index.html): estruturas de dados, seleção e dados ausentes.
- Downey, A. B. [Think Python](https://greenteapress.com/thinkpython2/html/), 2. ed. (2015), capítulos 10 a 12.

A lista completa, com as datas de acesso, está no final dos dois notebooks.
