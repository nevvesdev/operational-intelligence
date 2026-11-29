import numpy as np
import pandas as pd
import pytest

from src import config
from src.gerador import gerar_base_limpa, montar_catalogo
from src.imperfeicoes import aplicar_imperfeicoes
from src.indicadores import calcular_todos
from src.pipeline import executar
from src.relatorio import (
    formatar_inteiro,
    formatar_numero,
    montar_relatorio,
    nome_mes,
    secao_evolucao,
    tabela_markdown,
)
from src.tratamento import tratar


@pytest.fixture(scope="module")
def indicadores():
    catalogo_completo = montar_catalogo()
    catalogo = catalogo_completo[["tipo_solicitacao", "departamento", "sla_horas"]]
    base = gerar_base_limpa(np.random.default_rng(config.SEMENTE), catalogo_completo)
    raw, _ = aplicar_imperfeicoes(base, np.random.default_rng(config.SEMENTE + 1))
    tratada, quarentena = tratar(raw, catalogo, pd.Timestamp(config.DATA_REFERENCIA))
    return calcular_todos(tratada, quarentena)


@pytest.fixture(scope="module")
def relatorio(indicadores):
    return montar_relatorio(indicadores, pd.Timestamp(config.DATA_REFERENCIA))


def test_formatacao_brasileira():
    assert formatar_numero(1234.56) == "1.234,6"
    assert formatar_numero(73.3) == "73,3"
    assert formatar_inteiro(7888) == "7.888"
    assert formatar_numero(float("nan")) == "-"


def test_nome_do_mes_em_portugues():
    assert nome_mes("2026-03-01") == "março/2026"


def test_tabela_markdown_tem_cabecalho_e_linhas():
    texto = tabela_markdown(["A", "B"], [[1, 2], [3, 4]])
    assert texto.splitlines() == ["| A | B |", "|---|---|", "| 1 | 2 |", "| 3 | 4 |"]


def test_relatorio_contem_todas_as_secoes(relatorio):
    for secao in ["Resumo executivo", "Desempenho por departamento", "Alertas e gargalos",
                  "Evolução mensal", "Qualidade dos dados"]:
        assert f"## {secao}" in relatorio


def test_relatorio_cita_os_sete_departamentos(relatorio, indicadores):
    for departamento in indicadores["departamento"]["departamento"]:
        assert departamento in relatorio


def test_relatorio_reflete_o_sla_geral(relatorio, indicadores):
    pct = indicadores["geral"].iloc[0]["pct_sla"]
    assert f"**{formatar_numero(pct)}%**" in relatorio


def test_relatorio_reflete_a_quarentena(relatorio, indicadores):
    valores = indicadores["qualidade"].set_index("indicador")["valor"]
    assert formatar_inteiro(valores["registros_em_quarentena"]) in relatorio


def test_mes_parcial_fica_fora_da_comparacao(indicadores):
    mensal = indicadores["mensal"]
    parcial = mensal[mensal["mes_parcial"].astype(bool)]
    texto = secao_evolucao(mensal)
    comparacao = texto.split("mês parcial")[0].split("Último mês fechado")[1]
    assert "mês parcial" in texto
    assert nome_mes(parcial.iloc[0]["mes_abertura"]) not in comparacao


def test_pipeline_executa_as_etapas_na_ordem(capsys):
    ordem = []
    etapas = [("primeira", lambda: ordem.append(1)), ("segunda", lambda: ordem.append(2))]
    executar(etapas)
    assert ordem == [1, 2]
    assert "[2/2] segunda" in capsys.readouterr().out