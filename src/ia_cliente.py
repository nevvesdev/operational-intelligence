import os

MODELO_PADRAO = "claude-sonnet-5-5"
LIMITE_TOKENS = 1500


class ChaveAusente(RuntimeError):
    pass


def modelo():
    return os.environ.get("MODELO_IA", MODELO_PADRAO)


def criar_cliente():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise ChaveAusente("Defina a variável de ambiente ANTHROPIC_API_KEY")
    import anthropic

    return anthropic.Anthropic()


def gerar_texto(sistema, mensagem, cliente=None):
    cliente = cliente or criar_cliente()
    resposta = cliente.messages.create(
        model=modelo(),
        max_tokens=LIMITE_TOKENS,
        system=sistema,
        messages=[{"role": "user", "content": mensagem}],
    )
    return "".join(bloco.text for bloco in resposta.content if getattr(bloco, "type", "") == "text")