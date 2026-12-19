"""Testes simples das funções de analise_escolar.py, escritos com assert.

Cada teste é uma função cujo nome começa com test_. Um assert verdadeiro não
mostra nada; um assert falso interrompe o teste com AssertionError.

Para executar, na pasta da aula:

    python test_analise_escolar.py

No notebook:

    import test_analise_escolar as testes
    testes.executar_testes()

Os mesmos testes também podem ser executados com o pytest, se ele estiver
instalado (pytest test_analise_escolar.py), mas ele não é necessário.
"""

import pandas as pd

import analise_escolar as ae


def test_classificar_nota_fronteira():
    assert ae.classificar_nota(5.0) == "Atingiu", "igual ao corte atinge"
    assert ae.classificar_nota(4.5) == "Abaixo"
    assert ae.classificar_nota(7.0, nota_corte=7.0) == "Atingiu", "igual ao corte atinge"
    assert ae.classificar_nota(6.5, nota_corte=7.0) == "Abaixo"


def test_classificar_nota_zero_e_ausente():
    assert ae.classificar_nota(0.0) == "Abaixo", "zero é uma nota válida"
    assert ae.classificar_nota(None) == "Sem nota"
    assert ae.classificar_nota(float("nan")) == "Sem nota"
    assert ae.classificar_nota(pd.NA) == "Sem nota"


def test_classificar_evolucao():
    assert ae.classificar_evolucao(2.5, 3.0) == "Melhorou"
    assert ae.classificar_evolucao(2.5, 2.5) == "Manteve"
    assert ae.classificar_evolucao(7.5, 7.0) == "Piorou"
    assert ae.classificar_evolucao(6.0, 0.0) == "Piorou", "zero é uma nota válida"
    assert ae.classificar_evolucao(6.0, None) == "Sem nota"
    assert ae.classificar_evolucao(pd.NA, 5.0) == "Sem nota"


def test_faixa_faltas_fronteiras():
    assert ae.faixa_faltas(0) == "0 faltas"
    assert ae.faixa_faltas(1) == "1 a 5 faltas"
    assert ae.faixa_faltas(5) == "1 a 5 faltas"
    assert ae.faixa_faltas(6) == "6 a 10 faltas"
    assert ae.faixa_faltas(10) == "6 a 10 faltas"
    assert ae.faixa_faltas(11) == "Mais de 10 faltas"


def _base_exemplo():
    """Quatro estudantes inventados, com um zero e uma nota ausente."""
    return pd.DataFrame({
        "matricula": ["T1", "T2", "T3", "T4"],
        "escola": ["Escola A", "Escola A", "Escola B", "Escola B"],
        "faltas": [0, 4, 12, 6],
        ae.NOTA_1: [6.0, 5.0, 7.0, 8.0],
        ae.NOTA_2: [0.0, 5.0, 6.0, None],
    })


def test_verificar_base():
    resultado = ae.verificar_base(_base_exemplo())
    assert resultado["linhas"] == 4
    assert resultado["matriculas_repetidas"] == 0
    assert resultado["valores_ausentes"] == 1
    assert resultado["notas_zero"] == 1


def test_preparar_base_preserva_original():
    original = _base_exemplo()
    copia_antes = original.copy()
    base = ae.preparar_base(original)
    assert original.equals(copia_antes), "a base original não pode mudar"
    evolucao_esperada = ["Piorou", "Manteve", "Piorou", "Sem nota"]
    assert list(base["evolucao"]) == evolucao_esperada, "evolucao incorreta"
    situacao_esperada = ["Abaixo", "Atingiu", "Atingiu", "Sem nota"]
    assert list(base["situacao_2"]) == situacao_esperada, "situacao_2 incorreta"


def test_resumo_por_grupo():
    base = ae.preparar_base(_base_exemplo())
    resumo = ae.resumo_por_grupo(base, "escola")
    assert list(resumo["estudantes"]) == [2, 2]
    assert resumo.loc["Escola A", "pct_piorou"] == 50.0
    assert resumo.loc["Escola B", "pct_piorou"] == 100.0, "denominador sem o Sem nota"
    assert resumo.loc["Escola B", "media_2"] == 6.0, "a média ignora a nota ausente"
    so_ausente = ae.resumo_por_grupo(base[base["matricula"] == "T4"], "escola")
    assert pd.isna(so_ausente.loc["Escola B", "pct_piorou"]), "grupo sem notas válidas"


def executar_testes():
    """Executa todos os testes e mostra quais passaram e quais falharam."""
    testes = [
        test_classificar_nota_fronteira,
        test_classificar_nota_zero_e_ausente,
        test_classificar_evolucao,
        test_faixa_faltas_fronteiras,
        test_verificar_base,
        test_preparar_base_preserva_original,
        test_resumo_por_grupo,
    ]
    falhas = 0
    for teste in testes:
        # try/except captura a falha de um teste para que os seguintes também rodem
        try:
            teste()
            print("OK      ", teste.__name__)
        except AssertionError as erro:
            falhas += 1
            print("FALHOU  ", teste.__name__, erro)
    print(f"{len(testes) - falhas} de {len(testes)} testes passaram")


if __name__ == "__main__":
    executar_testes()
