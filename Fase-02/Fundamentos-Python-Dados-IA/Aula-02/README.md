# Aula 2: Introdução a Python orientado a objetos e fundamentos da programação

## O problema

A secretaria de uma escola mantém uma ficha para cada aluno do 8º ano A, com matrícula, nome, idade, ano, turma e as notas das duas provas do bimestre. Nesta aula, vamos levar essas fichas para o Python e responder a cinco perguntas, uma por tema:

- Como representar a ficha de um aluno em Python?
- Uma nota em branco vale zero?
- Como repetir uma ação sem copiar o código?
- Como criar várias fichas com a mesma estrutura?
- Como montar o boletim da turma?

Ao longo dos notebooks também discutimos o que acontece com o cadastro quando dois alunos têm o mesmo nome.

## Objetivos

- Cadastrar um aluno com matrícula, nome, idade e turma.
- Calcular a média de duas notas e aplicar a regra da escola, reconhecendo um lançamento pendente.
- Repetir operações com `for` e `while`, sabendo quando a repetição termina.
- Criar alunos como objetos e consultar os dados de cada um.

## Os notebooks

A aula tem dois notebooks, com as mesmas seções e as mesmas células, na mesma ordem:

| Notebook | Para que serve | Abrir |
|---|---|---|
| [`Aula-02-Fundamentos-de-Python.ipynb`](Aula-02-Fundamentos-de-Python.ipynb) | Notebook de acompanhamento. Traz as explicações e as células de prática vazias, para você programar junto com a aula e resolver os exercícios. | [Abrir no Colab](https://colab.research.google.com/github/ariel-velardo/FIAP-Data-Analytics/blob/main/Fase-02/Fundamentos-Python-Dados-IA/Aula-02/Aula-02-Fundamentos-de-Python.ipynb) |
| [`Aula-02-Fundamentos-de-Python-Completo.ipynb`](Aula-02-Fundamentos-de-Python-Completo.ipynb) | Notebook completo. Traz o mesmo conteúdo com todo o código implementado, as saídas e os exercícios resolvidos, para consulta e conferência. | [Abrir no Colab](https://colab.research.google.com/github/ariel-velardo/FIAP-Data-Analytics/blob/main/Fase-02/Fundamentos-Python-Dados-IA/Aula-02/Aula-02-Fundamentos-de-Python-Completo.ipynb) |

Cada célula vazia do notebook de acompanhamento tem, na mesma posição do notebook completo, a implementação correspondente. Tente resolver antes de consultar.

Os dois seguem a ordem da aula:

| Tema | Seção | Assunto |
|---|---|---|
| Primeiros passos | 1 | Como usar o notebook: células, execução e estado |
| Primeiros passos | 2 | Primeiros passos: algoritmo, `print()`, comentários e erros de sintaxe |
| Primeiros passos | 3 | A ficha de Lia: variáveis, atribuição e nomes |
| Primeiros passos | 4 | Tipos de dados: `str`, `int`, `float` e `bool`, o valor `None` e conversões |
| Primeiros passos | 5 | Operadores aritméticos e de comparação |
| Condicionais e operadores lógicos | 6 | Estruturas condicionais: `if`, `elif` e `else` com a regra da escola |
| Condicionais e operadores lógicos | 7 | Operadores lógicos: `and`, `or` e `not` |
| Condicionais e operadores lógicos | 8 | Notas ausentes: zero, `None` e a verificação antes da conta |
| Repetição | 9 | Repetição com `for` e `range()` |
| Repetição | 10 | Repetição com `while`, condição de parada e laço infinito |
| Orientação a objetos | 11 | Por que objetos? |
| Orientação a objetos | 12 | A classe `Aluno`: `__init__`, `self`, atributos e métodos |
| Orientação a objetos | 13 | Objetos independentes |
| Aplicação prática | 14 | O boletim do 8º A: objetos, `for`, `if` e `while` juntos |
| Aplicação prática | 15 | Exercícios, um por tema, com os erros mais comuns |
| Aplicação prática | 16 | Referências |

## As fichas da aula

Todos os dados são fictícios. Estes são os valores definitivos das fichas, retomados na próxima aula. Nos notebooks, a segunda nota de Bia é lançada (6.0) só para demonstrar que os objetos são independentes, e a simulação é desfeita em seguida; a seção 14 cria as quatro fichas com os valores abaixo.

| Matrícula | Nome | Idade | Ano | Turma | 1ª nota | 2ª nota |
|---|---|---|---|---|---|---|
| 001 | Lia | 13 | 8 | A | 8.0 | 6.0 |
| 002 | Bia | 13 | 8 | A | 8.0 | ainda não lançada |
| 003 | Davi | 14 | 8 | A | 5.0 | 6.0 |
| 004 | Caio | 13 | 8 | A | 0.0 | 8.0 |

A regra de situação do boletim também foi criada para a aula: com as duas notas lançadas, média maior ou igual a 7 atinge a média e média abaixo de 7 vai para recuperação; com alguma nota ausente, o boletim fica pendente.

## Como abrir os notebooks

Os notebooks usam apenas Python 3, sem bibliotecas externas e sem arquivos de dados. Recomendamos Python 3.10 ou mais recente, porque as mensagens de erro citadas no texto seguem o formato dessas versões.

**No Google Colab:** use os links **Abrir no Colab** da tabela acima. Outra opção é baixar o arquivo `.ipynb` e enviá-lo pelo menu **Arquivo** do Colab. Para guardar o que você programou, salve uma cópia no seu Google Drive (**Arquivo > Salvar uma cópia no Drive**).

**No VS Code:** baixe o arquivo, abra-o no VS Code com as extensões Python e Jupyter instaladas e escolha um kernel Python quando o editor pedir.

Execute as células de cima para baixo. Se algo sair diferente do esperado, reinicie o kernel (no Colab, o ambiente de execução) e execute todas as células de novo.

## Referências principais

- Python Software Foundation. [O tutorial do Python](https://docs.python.org/pt-br/3/tutorial/), capítulos 3, 4 e 9.
- Downey, A. B. [Think Python](https://greenteapress.com/thinkpython2/html/), 2. ed. (2015).
- Van Rossum, G.; Warsaw, B.; Coghlan, A. [PEP 8: Style Guide for Python Code](https://peps.python.org/pep-0008/).
- Ramalho, L. [Python Fluente](https://pythonfluente.com/2/), 2. ed. (2023), seção 6.2.

A lista completa, com as datas de acesso, está no final dos dois notebooks.
