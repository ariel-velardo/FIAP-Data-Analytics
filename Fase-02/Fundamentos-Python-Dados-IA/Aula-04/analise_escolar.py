"""Funções da Aula 4 para analisar as notas de Matemática de estudantes.csv.

As funções foram construídas no notebook da aula e reunidas neste módulo para
serem importadas em outros notebooks e scripts:

    import analise_escolar as ae

    estudantes = pd.read_csv("dados/estudantes.csv")
    base = ae.preparar_base(estudantes)
    ae.tabela_frequencias(base["evolucao"])

As notas estão na escala de 0 a 10. Uma nota igual a zero é uma nota válida;
uma nota ausente (None, NaN ou pd.NA) é tratada à parte, como "Sem nota".
"""

import pandas as pd

NOTA_1 = "nota_primeiro_periodo"
NOTA_2 = "nota_segundo_periodo"
COLUNAS_NOTAS = [NOTA_1, NOTA_2]


def verificar_base(df: pd.DataFrame) -> dict[str, int]:
    """Resume a qualidade dos dados antes da análise.

    Devolve um dicionário com o número de linhas e colunas, de matrículas
    repetidas, de valores ausentes, de notas fora da escala de 0 a 10 e de
    notas iguais a zero. Notas zero são válidas e aparecem aqui só para que
    sejam conferidas.
    """
    notas = df[COLUNAS_NOTAS]
    return {
        "linhas": len(df),
        "colunas": df.shape[1],
        "matriculas_repetidas": int(df["matricula"].duplicated().sum()),
        "valores_ausentes": int(df.isna().sum().sum()),
        "notas_fora_da_escala": int(((notas < 0) | (notas > 10)).sum().sum()),
        "notas_zero": int((notas == 0).sum().sum()),
    }


def classificar_nota(nota: float | None, nota_corte: float = 5.0) -> str:
    """Classifica uma nota em relação à nota de corte.

    Devolve "Atingiu" quando a nota é maior ou igual ao corte, "Abaixo"
    quando é menor e "Sem nota" quando a nota está ausente (None, NaN ou
    pd.NA, todos reconhecidos por pd.isna).
    Uma nota igual a zero é classificada como "Abaixo".
    """
    if pd.isna(nota):
        return "Sem nota"
    if nota >= nota_corte:
        return "Atingiu"
    return "Abaixo"


def classificar_evolucao(nota_1: float | None, nota_2: float | None) -> str:
    """Compara a nota do 2º período com a do 1º.

    Devolve "Melhorou", "Manteve" ou "Piorou". Se alguma das notas estiver
    ausente, devolve "Sem nota".
    """
    if pd.isna(nota_1) or pd.isna(nota_2):
        return "Sem nota"
    diferenca = nota_2 - nota_1
    if diferenca > 0:
        return "Melhorou"
    if diferenca == 0:
        return "Manteve"
    return "Piorou"


def faixa_faltas(faltas: int | None) -> str:
    """Agrupa o número de faltas em quatro faixas.

    0 faltas; 1 a 5 faltas; 6 a 10 faltas; Mais de 10 faltas. Um registro
    ausente vira "Sem registro". Os rótulos começam por números ou por "M"
    para que a ordem alfabética coincida com a ordem das faixas.
    """
    if pd.isna(faltas):
        return "Sem registro"
    if faltas == 0:
        return "0 faltas"
    if faltas <= 5:
        return "1 a 5 faltas"
    if faltas <= 10:
        return "6 a 10 faltas"
    return "Mais de 10 faltas"


def preparar_base(df: pd.DataFrame) -> pd.DataFrame:
    """Devolve uma cópia da base com as colunas usadas na análise.

    Acrescenta variacao (nota do 2º período menos a do 1º), evolucao,
    situacao_2 (classificação da nota do 2º período, com corte 5) e
    faixa_faltas. O DataFrame recebido não é alterado.
    """
    base = df.copy()
    base["variacao"] = base[NOTA_2] - base[NOTA_1]
    base["evolucao"] = base.apply(
        lambda linha: classificar_evolucao(linha[NOTA_1], linha[NOTA_2]), axis=1
    )
    base["situacao_2"] = base[NOTA_2].map(classificar_nota)
    base["faixa_faltas"] = base["faltas"].map(faixa_faltas)
    return base


def tabela_frequencias(serie: pd.Series) -> pd.DataFrame:
    """Conta os valores de uma coluna e calcula o percentual de cada um.

    O percentual usa como denominador o total de valores não ausentes da
    coluna e é arredondado para uma casa decimal.
    """
    contagem = serie.value_counts()
    percentual = serie.value_counts(normalize=True) * 100
    return pd.DataFrame({"estudantes": contagem, "percentual": percentual.round(1)})


def resumo_por_grupo(df: pd.DataFrame, coluna_grupo: str) -> pd.DataFrame:
    """Resume as notas por grupo, a partir de uma base criada por preparar_base.

    Denominadores de cada coluna, dentro de cada grupo:
    - estudantes: todas as linhas do grupo;
    - media_1 e media_2: estudantes com a nota daquele período (a média
      ignora notas ausentes);
    - pct_piorou: estudantes com as duas notas (evolucao diferente de
      "Sem nota"). Se o grupo não tiver nenhum, o resultado é NaN.
    variacao_media é a diferença entre media_2 e media_1. Com notas
    ausentes, as duas médias podem usar estudantes diferentes, e essa
    diferença pode não coincidir com a média das variações individuais.
    Valores arredondados para duas casas decimais.
    """
    resumo = df.groupby(coluna_grupo).agg(
        estudantes=("matricula", "count"),
        media_1=(NOTA_1, "mean"),
        media_2=(NOTA_2, "mean"),
        pct_piorou=(
            "evolucao",
            lambda serie: (serie[serie != "Sem nota"] == "Piorou").mean() * 100,
        ),
    )
    resumo["variacao_media"] = resumo["media_2"] - resumo["media_1"]
    colunas = ["estudantes", "media_1", "media_2", "variacao_media", "pct_piorou"]
    return resumo[colunas].round(2)
