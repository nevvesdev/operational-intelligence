import argparse
import sys
from pathlib import Path

from src import config
from src.gerar_insights import SEPARADOR, formatar_numeros, montar_documento
from src.ia_validacao import numeros_nao_sustentados

CABECALHO = "# Insights gerados por IA"


def extrair_insight(texto):
    texto = texto.strip()
    if texto.startswith(CABECALHO) and SEPARADOR in texto:
        return texto.split(SEPARADOR, 1)[1].strip()
    return texto


def verificar(caminho_insight, caminho_relatorio, nome_modelo):
    insight = extrair_insight(caminho_insight.read_text(encoding="utf-8"))
    relatorio = caminho_relatorio.read_text(encoding="utf-8")
    nao_sustentados = numeros_nao_sustentados(insight, relatorio)
    documento = montar_documento(insight, nao_sustentados, nome_modelo, geracao="manual")
    caminho_insight.write_text(documento, encoding="utf-8")
    return nao_sustentados


def main():
    parser = argparse.ArgumentParser(description="Verifica os números de um texto de IA colado manualmente")
    parser.add_argument("--modelo", default="não informado")
    parser.add_argument("--insight", default=str(config.RAIZ / "reports" / "insights_ia.md"))
    parser.add_argument("--relatorio", default=str(config.RAIZ / "reports" / "relatorio_gerencial.md"))
    argumentos = parser.parse_args()

    caminho_insight, caminho_relatorio = Path(argumentos.insight), Path(argumentos.relatorio)
    for caminho in (caminho_insight, caminho_relatorio):
        if not caminho.exists():
            print(f"Arquivo não encontrado: {caminho}", file=sys.stderr)
            sys.exit(1)

    nao_sustentados = verificar(caminho_insight, caminho_relatorio, argumentos.modelo)
    if nao_sustentados:
        print(f"Números não sustentados pelo relatório: {formatar_numeros(nao_sustentados)}")
        sys.exit(1)
    print("Verificação concluída: todos os números constam no relatório")


if __name__ == "__main__":
    main()