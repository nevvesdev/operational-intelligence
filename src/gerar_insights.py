import sys

from src import config
from src.ia_cliente import ChaveAusente, gerar_texto, modelo
from src.ia_prompt import SISTEMA, montar_mensagem
from src.ia_validacao import numeros_nao_sustentados

SEPARADOR = "\n\n---\n\n"


def formatar_numeros(valores):
    return ", ".join(f"{v:g}" for v in valores)


def montar_documento(insight, nao_sustentados, nome_modelo, geracao="API"):
    cabecalho = [
        "# Insights gerados por IA",
        f"Modelo: {nome_modelo}. Geração: {geracao}. Fonte: reports/relatorio_gerencial.md.",
    ]
    if nao_sustentados:
        cabecalho.append(
            "**Atenção:** o texto cita números que não aparecem no relatório de origem: "
            f"{formatar_numeros(nao_sustentados)}. Revise antes de usar."
        )
    else:
        cabecalho.append("Verificação: todos os números citados constam no relatório de origem.")
    return "\n\n".join(cabecalho) + SEPARADOR + insight.strip() + "\n"


def main():
    origem = config.RAIZ / "reports" / "relatorio_gerencial.md"
    if not origem.exists():
        print("Relatório não encontrado. Rode antes: python -m src.pipeline", file=sys.stderr)
        sys.exit(1)
    relatorio = origem.read_text(encoding="utf-8")
    try:
        insight = gerar_texto(SISTEMA, montar_mensagem(relatorio))
    except ChaveAusente as erro:
        print(erro, file=sys.stderr)
        sys.exit(1)
    nao_sustentados = numeros_nao_sustentados(insight, relatorio)
    destino = config.RAIZ / "reports" / "insights_ia.md"
    destino.write_text(montar_documento(insight, nao_sustentados, modelo()), encoding="utf-8")
    print(f"Insights gerados: {destino.relative_to(config.RAIZ)}")
    if nao_sustentados:
        print(f"Números não sustentados pelo relatório: {formatar_numeros(nao_sustentados)}")


if __name__ == "__main__":
    main()