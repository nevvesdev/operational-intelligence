import pandas as pd

from src import config

TAMANHO_AMOSTRA = 200


def montar_amostra(base, tamanho=TAMANHO_AMOSTRA, semente=config.SEMENTE):
    tamanho = min(tamanho, len(base))
    return base.sample(n=tamanho, random_state=semente).sort_index()


def gerar():
    origem = config.DIR_RAW / "solicitacoes_raw.csv"
    base = pd.read_csv(origem, sep=";", dtype=str, keep_default_na=False, encoding="utf-8-sig")
    amostra = montar_amostra(base)
    destino = config.RAIZ / "data" / "sample" / "solicitacoes_amostra.csv"
    destino.parent.mkdir(parents=True, exist_ok=True)
    amostra.to_csv(destino, index=False, sep=";", encoding="utf-8-sig")
    return destino, len(amostra)


def main():
    destino, total = gerar()
    print(f"Amostra com {total} registros: {destino.relative_to(config.RAIZ)}")


if __name__ == "__main__":
    main()