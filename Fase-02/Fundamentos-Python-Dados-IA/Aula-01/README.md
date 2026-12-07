# Aula 1: Uso da IA no mercado de trabalho

## O problema

A coordenação de duas escolas quer entender como as notas de Matemática dos estudantes mudaram do 1º para o 2º período. Em uma reunião, alguém comentou que a média geral caiu, e daí surgiu a pergunta que conduz esta aula:

> Se a média geral caiu, significa que todos os estudantes pioraram?

Para responder, vamos pedir a um assistente de IA que escreva código em Python, executar esse código e conferir cada resultado antes de levá-lo à coordenação.

## Objetivos

- Descrever como a IA pode ajudar um analista de dados.
- Pedir à IA que gere código em Python e executá-lo para comparar as notas de Matemática de dois períodos.
- Conferir as contagens e explicar à coordenação o que mudou.

## A base de dados

O arquivo [`dados/estudantes.csv`](dados/estudantes.csv) tem uma linha por estudante e 13 colunas:

- identificação: matrícula e escola;
- perfil: idade e sexo;
- rotina de estudos e apoio: tempo de estudo semanal, reprovações anteriores, apoio escolar extra, apoio familiar, aulas extras pagas de Matemática e acesso à internet em casa;
- frequência: número de faltas;
- desempenho: notas de Matemática do 1º e do 2º período, na escala de 0 a 10.

A descrição de cada coluna, com tipos, valores possíveis e limitações, está no [dicionário de dados](dados/dicionario_estudantes.md). Vale ler o dicionário antes de começar: ele mostra, por exemplo, que a base informa o número de faltas, mas não o total de aulas.

## Ferramentas

Você pode acompanhar a aula de duas formas:

- **VS Code com um assistente de IA**, como um agente de programação (por exemplo, o Codex ou o Claude Code), que lê o arquivo na pasta do projeto, escreve o código e o executa;
- **um chat que executa código**, como o ChatGPT ou o Claude, para onde você envia o arquivo CSV.

O código gerado nas atividades usa Python com as bibliotecas pandas, para ler e analisar a tabela, e Plotly, para os gráficos. Se for trabalhar no seu computador, uma forma de preparar o ambiente no PowerShell é:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pandas plotly
```

## Como baixar e usar o CSV

1. Abra o arquivo [`dados/estudantes.csv`](dados/estudantes.csv) no GitHub e clique em **Download raw file**. Se preferir, baixe o repositório inteiro em **Code > Download ZIP**.
2. Guarde o arquivo na pasta do seu projeto. Uma opção é criar uma subpasta `dados` e salvá-lo ali.
3. No VS Code, abra a pasta do projeto. Em um chat, envie o arquivo na conversa.
4. Ao pedir o código à IA, informe o nome do arquivo e a pasta em que ele está.

O arquivo usa codificação UTF-8, vírgula como separador de colunas e ponto como separador decimal: uma nota dois e meio aparece como `2.5`.

## Fonte, licença e adaptações

A base vem do conjunto **Student Performance**, de Paulo Cortez e Alice Silva, da Universidade do Minho, publicado no [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/320/student+performance). Os dados são de duas escolas públicas de Portugal, no ano letivo de 2005-2006, e usamos as notas de Matemática.

O conjunto é distribuído sob a licença [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

Citação: CORTEZ, P. Student Performance. UCI Machine Learning Repository, 2008. Disponível em: <https://doi.org/10.24432/C5TG7T>.

Para a aula, a base foi adaptada:

- nomes das colunas e categorias traduzidos para o português;
- escolas renomeadas para Escola A e Escola B;
- matrícula artificial criada para cada estudante;
- notas divididas por 2, passando da escala de 0 a 20 para a de 0 a 10;
- seleção de 12 variáveis da base original, além da matrícula.

Nenhuma linha foi excluída e nenhum valor foi corrigido. Os detalhes estão no [dicionário de dados](dados/dicionario_estudantes.md).
