import sys
import time

from src import gerar_base, gerar_indicadores, gerar_relatorio, processar_base

ETAPAS = [
    ("Geração da base sintética", gerar_base.main),
    ("Qualidade e tratamento", processar_base.main),
    ("Indicadores operacionais", gerar_indicadores.main),
    ("Relatório gerencial", gerar_relatorio.main),
]


def executar(etapas=ETAPAS):
    for indice, (nome, funcao) in enumerate(etapas, start=1):
        print(f"\n[{indice}/{len(etapas)}] {nome}")
        inicio = time.perf_counter()
        funcao()
        print(f"Concluída em {time.perf_counter() - inicio:.1f}s")


def main():
    try:
        executar()
    except Exception as erro:
        print(f"\nPipeline interrompido: {type(erro).__name__}: {erro}", file=sys.stderr)
        sys.exit(1)
    print("\nPipeline concluído")


if __name__ == "__main__":
    main()