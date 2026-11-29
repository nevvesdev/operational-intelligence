import pandas as pd

from src import config
from src.indicadores import calcular_todos
from src.leitura import ler_processada
from src.relatorio import montar_relatorio


def main():
    tratada = ler_processada(config.DIR_PROCESSED / "solicitacoes_tratadas.csv")
    quarentena = ler_processada(config.DIR_PROCESSED / "solicitacoes_quarentena.csv")
    indicadores = calcular_todos(tratada, quarentena)
    texto = montar_relatorio(indicadores, pd.Timestamp(config.DATA_REFERENCIA))

    destino = config.RAIZ / "reports" / "relatorio_gerencial.md"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8")
    print(f"Relatório gerado: {destino.relative_to(config.RAIZ)}")


if __name__ == "__main__":
    main()