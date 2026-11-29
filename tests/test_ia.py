from types import SimpleNamespace

import pytest

from src import ia_cliente
from src.gerar_insights import montar_documento
from src.ia_cliente import ChaveAusente, criar_cliente, gerar_texto
from src.ia_prompt import SISTEMA, montar_mensagem
from src.ia_validacao import extrair_numeros, numeros_nao_sustentados

RELATORIO = "SLA geral de 73,3% com 7.888 solicitações, 87 pendentes vencidas e 232 em quarentena em 26/11/2026."


class ClienteFalso:
    def __init__(self, texto):
        self.chamadas = []
        self.messages = SimpleNamespace(create=self.criar)
        self.texto = texto

    def criar(self, **kwargs):
        self.chamadas.append(kwargs)
        return SimpleNamespace(content=[SimpleNamespace(type="text", text=self.texto)])


def test_extrai_numeros_no_formato_brasileiro():
    numeros = extrair_numeros("SLA de 73,3% em 7.888 solicitações, 87 vencidas")
    assert numeros == {73.3, 7888.0, 87.0}


def test_ignora_inteiros_de_um_digito():
    assert extrair_numeros("1. Primeiro ponto, 3 recomendações") == set()


def test_texto_fiel_ao_relatorio_nao_gera_alerta():
    insight = "O SLA de 73,3% preocupa. São 87 pendentes vencidas em 7.888 solicitações."
    assert numeros_nao_sustentados(insight, RELATORIO) == []


def test_numero_inventado_e_detectado():
    insight = "O SLA chegou a 91,5% e há 87 pendentes."
    assert numeros_nao_sustentados(insight, RELATORIO) == [91.5]


def test_mensagem_inclui_o_relatorio():
    assert RELATORIO in montar_mensagem(RELATORIO)
    assert "exclusivamente os números" in SISTEMA


def test_gerar_texto_envia_sistema_e_relatorio():
    cliente = ClienteFalso("resposta")
    resultado = gerar_texto(SISTEMA, montar_mensagem(RELATORIO), cliente)
    assert resultado == "resposta"
    chamada = cliente.chamadas[0]
    assert chamada["system"] == SISTEMA
    assert RELATORIO in chamada["messages"][0]["content"]
    assert chamada["model"] == ia_cliente.modelo()


def test_modelo_pode_ser_trocado_por_variavel_de_ambiente(monkeypatch):
    monkeypatch.setenv("MODELO_IA", "outro-modelo")
    assert ia_cliente.modelo() == "outro-modelo"


def test_sem_chave_falha_com_mensagem_clara(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    with pytest.raises(ChaveAusente):
        criar_cliente()


def test_documento_avisa_quando_ha_numero_nao_sustentado():
    documento = montar_documento("texto", [91.5], "modelo-x")
    assert "Atenção" in documento
    assert "91.5" in documento


def test_documento_confirma_quando_tudo_e_sustentado():
    documento = montar_documento("texto", [], "modelo-x")
    assert "todos os números citados constam" in documento