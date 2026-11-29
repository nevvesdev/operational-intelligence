import re

PADRAO_NUMERO = re.compile(r"\d+(?:\.\d{3})*(?:,\d+)?")


def normalizar(texto_numero):
    return float(texto_numero.replace(".", "").replace(",", "."))


def extrair_numeros(texto):
    encontrados = set()
    for bruto in PADRAO_NUMERO.findall(texto):
        valor = normalizar(bruto)
        if "," not in bruto and valor < 10:
            continue
        encontrados.add(valor)
    return encontrados


def numeros_nao_sustentados(insight, relatorio):
    permitidos = extrair_numeros(relatorio)
    return sorted(extrair_numeros(insight) - permitidos)