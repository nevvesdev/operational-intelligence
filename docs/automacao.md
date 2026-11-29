# Automação de relatórios

Um único comando executa todo o fluxo, da geração da base ao relatório gerencial.

```bash
python -m src.pipeline
```

## Etapas

| Etapa | Módulo | Saída |
|---|---|---|
| 1. Geração da base sintética | `src.gerar_base` | `data/raw/` |
| 2. Qualidade e tratamento | `src.processar_base` | `data/processed/` |
| 3. Indicadores operacionais | `src.gerar_indicadores` | `data/processed/indicadores/` e `reports/indicadores_operacionais.xlsx` |
| 4. Relatório gerencial | `src.gerar_relatorio` | `reports/relatorio_gerencial.md` |

Cada etapa também roda isoladamente, com `python -m src.<módulo>`.

## Relatório gerencial

O relatório em Markdown reúne:

- resumo executivo com SLA, taxa de atraso, tempo médio e pendentes;
- desempenho por departamento, ordenado do pior para o melhor SLA;
- alertas, com departamentos críticos e os cinco principais gargalos;
- evolução mensal, comparando apenas meses fechados;
- qualidade dos dados, com o total e os motivos da quarentena.

O texto é montado a partir das mesmas tabelas de indicadores usadas no dashboard, então os números são sempre os mesmos.

## Integração contínua

O fluxo `.github/workflows/pipeline.yml` roda os testes e o pipeline completo:

- a cada push na `main` e em pull requests;
- toda segunda-feira às 8h (horário de Brasília);
- sob demanda, pela aba Actions.

O relatório gerado fica disponível como artefato de cada execução.

## Reprodutibilidade

A base usa semente fixa. Rodar o pipeline duas vezes produz exatamente os mesmos números.