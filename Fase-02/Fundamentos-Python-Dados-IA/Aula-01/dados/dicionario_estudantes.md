# Dicionário de dados: estudantes.csv

Arquivo usado na Aula 1 de Fundamentos de Python para Dados e IA. Tem 395 linhas (uma por estudante) e 13 colunas, sem valores ausentes. Codificação UTF-8, separador vírgula e ponto como separador decimal (no arquivo, a nota aparece como `2.5`).

## Colunas

| Variável | Descrição | Tipo de dado | Valores possíveis ou unidade | Limitações |
|---|---|---|---|---|
| `matricula` | Identificador do estudante | Texto | EST001 a EST395, um por linha, sem repetição | Criado para a aula, na ordem das linhas do arquivo original; a fonte não tem identificador |
| `escola` | Escola em que o estudante estuda | Texto (categoria) | Escola A (349 estudantes); Escola B (46) | Nomes trocados para A e B; as duas escolas têm tamanhos muito diferentes |
| `idade` | Idade do estudante | Número inteiro | Anos; de 15 a 22 nos dados | Só 5 estudantes têm 20 anos ou mais |
| `sexo` | Sexo do estudante | Texto (categoria) | Feminino (208); Masculino (187) | Registrado como na fonte, com duas categorias |
| `tempo_estudo_semanal` | Tempo semanal de estudo, informado pelo estudante | Texto (categoria ordenada) | Menos de 2 horas; 2 a 5 horas; 5 a 10 horas; Mais de 10 horas | Faixas, não horas exatas. Em ordem alfabética as faixas saem fora da ordem natural; use a ordem desta tabela |
| `reprovacoes_anteriores` | Número de reprovações anteriores em disciplinas | Número inteiro | De 0 a 3 | A fonte descreve o valor máximo de forma ambígua; o significado exato do 3 não está documentado |
| `apoio_escolar_extra` | Recebe apoio educacional extra da escola | Texto (sim ou não) | Sim; Não | Não informa o tipo nem a intensidade do apoio |
| `apoio_familiar_estudos` | Recebe apoio da família nos estudos | Texto (sim ou não) | Sim; Não | Informado pelo estudante, sem detalhamento |
| `aulas_extras_pagas` | Faz aulas extras pagas de Matemática | Texto (sim ou não) | Sim; Não | Não informa a quantidade de aulas nem o período |
| `internet_em_casa` | Tem acesso à internet em casa | Texto (sim ou não) | Sim; Não | Não informa a qualidade nem o uso da conexão |
| `faltas` | Número de faltas escolares | Número inteiro | Faltas; de 0 a 75 nos dados | Sem o total de aulas, não é possível calcular frequência |
| `nota_primeiro_periodo` | Nota de Matemática no 1º período | Número decimal | Escala de 0 a 10, com valores terminados em ,0 ou ,5; de 1,5 a 9,5 nos dados | Nota original de 0 a 20 dividida por 2 |
| `nota_segundo_periodo` | Nota de Matemática no 2º período | Número decimal | Escala de 0 a 10, com valores terminados em ,0 ou ,5; de 0,0 a 9,5 nos dados | Nota original de 0 a 20 dividida por 2. Há 13 notas zero, e a fonte não explica o que elas significam; nenhuma foi alterada ou excluída |

## Origem e licença

- Base: Student Performance, UCI Machine Learning Repository (id 320), arquivo `student-mat.csv`, com as notas de Matemática.
- Autoria: Paulo Cortez e Alice Silva, Universidade do Minho.
- Dados: duas escolas públicas da região do Alentejo, em Portugal, no ano letivo de 2005-2006, coletados em boletins escolares e em um questionário respondido pelos estudantes.
- Licença: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/
- Citação: CORTEZ, P. Student Performance. UCI Machine Learning Repository, 2008. Disponível em: https://doi.org/10.24432/C5TG7T.

## Adaptações feitas para a aula

1. Nomes das colunas e categorias traduzidos para o português.
2. Escolas renomeadas: o código GP da fonte passou a Escola A e o código MS passou a Escola B.
3. Matrícula artificial criada para cada estudante.
4. Notas divididas por 2, passando da escala de 0 a 20 para a escala de 0 a 10. Na fonte, a aprovação na nota final corresponde a 10 de 20, ou 5 nesta escala.
5. Seleção de 12 das 33 variáveis da base original, mais a matrícula artificial criada para a aula, totalizando 13 colunas. As demais variáveis, incluindo a nota final do ano, estão descritas na página da base no UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/320/student+performance
6. Nenhuma linha foi excluída ou reordenada, e nenhum valor foi corrigido, imputado ou removido, inclusive as notas zero.
