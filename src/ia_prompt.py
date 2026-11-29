SISTEMA = (
    "Você é um analista de operações que escreve para a gestão da Nexus Serviços Corporativos. "
    "Use exclusivamente os números presentes no relatório fornecido. "
    "Não calcule valores novos, não arredonde de outra forma e não invente causas que o relatório não sustente. "
    "Quando algo não puder ser concluído a partir do relatório, diga isso. "
    "Escreva em português do Brasil, de forma objetiva."
)

INSTRUCAO = (
    "A partir do relatório gerencial abaixo, escreva:\n"
    "1. Um parágrafo de diagnóstico geral.\n"
    "2. Os três pontos que mais merecem atenção, com o número que os sustenta.\n"
    "3. Três recomendações práticas, cada uma ligada a um ponto do diagnóstico.\n"
    "4. Uma ressalva sobre as limitações dos dados.\n\n"
    "Relatório:\n\n"
)


def montar_mensagem(relatorio):
    return INSTRUCAO + relatorio