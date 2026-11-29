import pandas as pd

from src.indicadores import LIMITE_ATENCAO, META_SLA

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]

ROTULOS_MOTIVO = {
    "duplicata": "duplicatas",
    "status_inconsistente": "status inconsistente",
    "conclusao_anterior_abertura": "conclusão anterior à abertura",
}


def formatar_numero(valor, casas=1):
    if pd.isna(valor):
        return "-"
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "§").replace(".", ",").replace("§", ".")


def formatar_inteiro(valor):
    return formatar_numero(valor, 0)


def nome_mes(data):
    data = pd.Timestamp(data)
    return f"{MESES[data.month - 1]}/{data.year}"


def tabela_markdown(cabecalho, linhas):
    saida = ["| " + " | ".join(cabecalho) + " |", "|" + "|".join("---" for _ in cabecalho) + "|"]
    saida += ["| " + " | ".join(str(c) for c in linha) + " |" for linha in linhas]
    return "\n".join(saida)


def resumo_executivo(geral):
    distancia = round(META_SLA - geral["pct_sla"], 1)
    situacao = "abaixo" if distancia > 0 else "acima"
    return "\n".join([
        f"- SLA geral: **{formatar_numero(geral['pct_sla'])}%** ({geral['status_sla']}), "
        f"{formatar_numero(abs(distancia))} p.p. {situacao} da meta de {formatar_numero(META_SLA, 0)}%",
        f"- Taxa de atraso: **{formatar_numero(geral['taxa_atraso'])}%**",
        f"- Tempo médio de atendimento: **{formatar_numero(geral['tempo_medio_horas'])} h**",
        f"- Solicitações tratadas: **{formatar_inteiro(geral['solicitacoes'])}**",
        f"- Pendentes: **{formatar_inteiro(geral['pendentes'])}**, "
        f"sendo **{formatar_inteiro(geral['pendentes_atrasadas'])}** já vencidas",
    ])


def secao_departamentos(departamento):
    ordenado = departamento.sort_values("pct_sla").reset_index(drop=True)
    linhas = [
        [r.departamento, formatar_inteiro(r.solicitacoes), formatar_numero(r.pct_sla),
         formatar_numero(r.taxa_atraso), formatar_numero(r.tempo_medio_horas),
         formatar_inteiro(r.pendentes_atrasadas), r.status_sla]
        for r in ordenado.itertuples()
    ]
    return tabela_markdown(
        ["Departamento", "Solicitações", "SLA %", "Atraso %", "Tempo médio (h)", "Pendentes atrasadas", "Status"],
        linhas,
    )


def secao_alertas(departamento, tipo, limite_gargalos=5):
    criticos = departamento[departamento["status_sla"] == "Crítico"].sort_values("pct_sla")
    linhas = []
    if len(criticos):
        nomes = ", ".join(criticos["departamento"])
        linhas.append(
            f"- {len(criticos)} de {len(departamento)} departamentos estão em estado crítico "
            f"(SLA abaixo de {formatar_numero(LIMITE_ATENCAO, 0)}%): {nomes}"
        )
    dentro = departamento[departamento["pct_sla"] >= META_SLA]
    if dentro.empty:
        linhas.append(f"- Nenhum departamento atinge a meta de {formatar_numero(META_SLA, 0)}%")
    pior = departamento.sort_values("pct_sla").iloc[0]
    linhas.append(f"- Pior desempenho: **{pior['departamento']}** com SLA de {formatar_numero(pior['pct_sla'])}%")
    top = tipo.sort_values(["posicao_gargalo", "tipo_solicitacao"]).head(limite_gargalos)
    gargalos = [
        [r.posicao_gargalo, r.tipo_solicitacao, r.departamento, formatar_numero(r.taxa_atraso),
         formatar_numero(r.pct_sla)]
        for r in top.itertuples()
    ]
    tabela = tabela_markdown(["#", "Tipo de solicitação", "Departamento", "Atraso %", "SLA %"], gargalos)
    return "\n".join(linhas) + f"\n\n**Principais gargalos**\n\n{tabela}"


def secao_evolucao(mensal):
    fechados = mensal[~mensal["mes_parcial"].astype(bool)].sort_values("mes_abertura")
    parciais = mensal[mensal["mes_parcial"].astype(bool)]
    linhas = []
    if len(fechados) >= 2:
        ultimo, anterior = fechados.iloc[-1], fechados.iloc[-2]
        delta = round(ultimo["pct_sla"] - anterior["pct_sla"], 1)
        sinal = "+" if delta > 0 else ""
        linhas.append(
            f"- Último mês fechado ({nome_mes(ultimo['mes_abertura'])}): SLA de "
            f"{formatar_numero(ultimo['pct_sla'])}%, variação de {sinal}{formatar_numero(delta)} p.p. "
            f"sobre {nome_mes(anterior['mes_abertura'])}"
        )
        melhor = fechados.sort_values("pct_sla").iloc[-1]
        pior = fechados.sort_values("pct_sla").iloc[0]
        linhas.append(
            f"- Melhor mês: {nome_mes(melhor['mes_abertura'])} ({formatar_numero(melhor['pct_sla'])}%); "
            f"pior mês: {nome_mes(pior['mes_abertura'])} ({formatar_numero(pior['pct_sla'])}%)"
        )
    if len(parciais):
        parcial = parciais.iloc[0]
        linhas.append(
            f"- {nome_mes(parcial['mes_abertura']).capitalize()} é mês parcial e não entra nas comparações "
            f"(SLA parcial de {formatar_numero(parcial['pct_sla'])}%)"
        )
    return "\n".join(linhas)


def secao_qualidade(qualidade):
    valores = qualidade.set_index("indicador")["valor"]
    linhas = [
        f"- Registros brutos: {formatar_inteiro(valores['registros_brutos'])}",
        f"- Registros tratados: {formatar_inteiro(valores['registros_tratados'])}",
        f"- Em quarentena: {formatar_inteiro(valores['registros_em_quarentena'])} "
        f"({formatar_numero(valores['pct_quarentena'], 2)}%)",
    ]
    motivos = [i for i in valores.index if i.startswith("quarentena_")]
    for motivo in motivos:
        chave = motivo.replace("quarentena_", "")
        nome = ROTULOS_MOTIVO.get(chave, chave.replace("_", " "))
        linhas.append(f"  - {nome}: {formatar_inteiro(valores[motivo])}")
    return "\n".join(linhas)


def montar_relatorio(indicadores, referencia):
    mensal = indicadores["mensal"]
    inicio = nome_mes(mensal["mes_abertura"].min())
    fim = nome_mes(mensal["mes_abertura"].max())
    geral = indicadores["geral"].iloc[0]
    partes = [
        "# Relatório gerencial – Nexus Serviços Corporativos",
        f"Período analisado: {inicio} a {fim}. Data de referência: {pd.Timestamp(referencia):%d/%m/%Y}.",
        "## Resumo executivo",
        resumo_executivo(geral),
        "## Desempenho por departamento",
        secao_departamentos(indicadores["departamento"]),
        "## Alertas e gargalos",
        secao_alertas(indicadores["departamento"], indicadores["tipo"]),
        "## Evolução mensal",
        secao_evolucao(mensal),
        "## Qualidade dos dados",
        secao_qualidade(indicadores["qualidade"]),
        "Dados sintéticos gerados com semente fixa. Metas: SLA de "
        f"{formatar_numero(META_SLA, 0)}%, atenção abaixo de {formatar_numero(LIMITE_ATENCAO, 0)}%.",
    ]
    return "\n\n".join(partes) + "\n"