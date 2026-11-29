import pandas as pd

from src.amostra import TAMANHO_AMOSTRA, montar_amostra


def base_exemplo(linhas):
    return pd.DataFrame({"id_solicitacao": [f"SOL-{i:06d}" for i in range(linhas)], "valor": range(linhas)})


def test_amostra_tem_o_tamanho_pedido():
    assert len(montar_amostra(base_exemplo(1000))) == TAMANHO_AMOSTRA


def test_amostra_e_reproduzivel():
    base = base_exemplo(1000)
    assert montar_amostra(base).equals(montar_amostra(base))


def test_amostra_mantem_a_ordem_original():
    amostra = montar_amostra(base_exemplo(1000))
    assert amostra.index.is_monotonic_increasing


def test_base_menor_que_a_amostra_volta_inteira():
    assert len(montar_amostra(base_exemplo(50))) == 50