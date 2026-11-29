# Camada de inteligência artificial

A IA generativa interpreta o relatório gerencial e escreve diagnóstico, pontos de atenção e recomendações. Ela não calcula nada: todos os números vêm do pipeline em Python e SQL.

## Fluxo

```bash
python -m src.pipeline
export ANTHROPIC_API_KEY="sua-chave"
python -m src.gerar_insights
```

Saída: `reports/insights_ia.md`.

A etapa de IA não faz parte do `src.pipeline`: ela depende de chave de API, tem custo e não precisa rodar na integração contínua.

## Princípios

- **Os números vêm do código, não do modelo.** O prompt entrega o relatório pronto e proíbe valores novos.
- **Verificação automática.** Todo número citado no texto da IA é conferido contra o relatório. Se algum não constar, o documento sai com um aviso no topo.
- **Sem chave, falha clara.** Sem `ANTHROPIC_API_KEY`, o comando encerra com uma mensagem explicando o que falta.
- **Modelo configurável.** A variável `MODELO_IA` troca o modelo sem alterar o código.

## Estrutura

| Módulo | Responsabilidade |
|---|---|
| `src/ia_prompt.py` | Instrução de sistema e montagem da mensagem |
| `src/ia_cliente.py` | Chamada à API e leitura da chave |
| `src/ia_validacao.py` | Extração e conferência dos números |
| `src/gerar_insights.py` | Orquestração e escrita do documento |

## Limitações

- O verificador confere números, não interpretações: uma conclusão errada com números corretos passa.
- Números de um dígito sem casa decimal são ignorados, para não acusar numeração de listas.
- A verificação não detecta números derivados, como somas ou diferenças que o modelo calcule por conta própria. Por isso o prompt os proíbe e o aviso exige revisão.
- O texto gerado deve ser revisado por uma pessoa antes de ser usado.