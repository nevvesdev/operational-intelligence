import pytest

from src.verificar_insights import CABECALHO, extrair_insight, verificar

RELATORIO = "SLA geral de 73,3% com 7.888 solicitações e 87 pendentes vencidas."


@pytest.fixture
def arquivos(tmp_path):
    relatorio = tmp_path / "relatorio.md"
    relatorio.write_text(RELATORIO, encoding="utf-8")
    return tmp_path / "insights.md", relatorio


def test_texto_fiel_nao_gera_alerta(arquivos):
    insight, relatorio = arquivos
    insight.write_text("O SLA de 73,3% preocupa, com 87 pendentes vencidas.", encoding="utf-8")
    assert verificar(insight, relatorio, "modelo-x") == []
    conteudo = insight.read_text(encoding="utf-8")
    assert conteudo.startswith(CABECALHO)
    assert "Geração: manual" in conteudo
    assert "todos os números citados constam" in conteudo


def test_numero_inventado_vira_alerta(arquivos):
    insight, relatorio = arquivos
    insight.write_text("O SLA subiu para 91,5%.", encoding="utf-8")
    assert verificar(insight, relatorio, "modelo-x") == [91.5]
    assert "Atenção" in insight.read_text(encoding="utf-8")


def test_verificar_duas_vezes_nao_duplica_o_cabecalho(arquivos):
    insight, relatorio = arquivos
    insight.write_text("O SLA de 73,3% preocupa.", encoding="utf-8")
    verificar(insight, relatorio, "modelo-x")
    verificar(insight, relatorio, "modelo-x")
    assert insight.read_text(encoding="utf-8").count(CABECALHO) == 1


def test_extrai_texto_sem_cabecalho():
    assert extrair_insight("  texto puro  ") == "texto puro"