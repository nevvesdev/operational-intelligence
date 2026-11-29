# Camada de inteligência artificial

A IA generativa interpreta o relatório gerencial e escreve diagnóstico, pontos de atenção e recomendações. Ela não calcula nada: todos os números vêm do pipeline em Python e SQL.

## Dois modos de uso

### Automático, com chave de API

```bash
python -m src.pipeline
export ANTHROPIC_API_KEY="sua-chave"
python -m src.gerar_insights
```

### Manual, sem chave

1. Rode `python -m src.pipeline` para gerar `reports/relatorio_gerencial.md`.
2. Cole num chat de IA a instrução de `src/ia_prompt.py` seguida do conteúdo do relatório.
3. Salve a resposta em `reports/insights_ia.md`.
4. Rode a verificação:

```bash
python -m src.verificar_insights --modelo "nome do modelo usado"
```

Os dois modos terminam no mesmo arquivo, `reports/insights_ia.md`, com um cabeçalho que informa o modelo, o modo de geração e o resultado da verificação.

O exemplo versionado no repositório foi gerado no modo manual.

## Princípios

- **Os números vêm do código, não do modelo.** O prompt entrega o relatório pronto e proíbe valores novos.
- **Verificação automática.** Todo número citado no texto da IA é conferido contra o relatório. Se algum não constar, o documento sai com um aviso no topo e o comando de verificação encerra com erro.
- **Modo automático falha com clareza.** Sem `ANTHROPIC_API_KEY`, o comando explica o que falta.
- **Modelo configurável.** No modo automático, a variável `MODELO_IA` troca o modelo sem alterar o código.

## Estrutura

| Módulo | Responsabilidade |
|---|---|
| `src/ia_prompt.py` | Instrução de sistema e montagem da mensagem |
| `src/ia_cliente.py` | Chamada à API e leitura da chave |
| `src/ia_validacao.py` | Extração e conferência dos números |
| `src/gerar_insights.py` | Geração automática e escrita do documento |
| `src/verificar_insights.py` | Verificação de um texto colado manualmente |

## Limitações

- O verificador confere números, não interpretações: uma conclusão errada com números corretos passa.
- Números de um dígito sem casa decimal são ignorados, para não acusar numeração de listas.
- Números derivados, como somas ou diferenças calculadas pelo modelo, não constam no relatório e são sinalizados. O prompt os proíbe.
- A chamada automática à API foi coberta por testes com cliente simulado e não foi executada contra o serviço real neste repositório.
- O texto gerado deve ser revisado por uma pessoa antes de ser usado.