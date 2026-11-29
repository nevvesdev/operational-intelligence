# Insights gerados por IA

Modelo: Claude Sonnet 5.5. Geração: manual. Fonte: reports/relatorio_gerencial.md.

Verificação: todos os números citados constam no relatório de origem.

---

## Diagnóstico geral

A operação da Nexus não cumpre a meta de SLA. O SLA geral é de 73,3%, abaixo dos 90% esperados, e a taxa de atraso é de 27,4%. Nenhum dos sete departamentos atinge a meta, e cinco deles estão em estado crítico, com SLA abaixo de 80%. O tempo médio de atendimento é de 38,2 h e há 115 solicitações pendentes, das quais 87 já estão vencidas.

## Pontos que mais merecem atenção

1. **Gestão de Ativos é o pior caso.** O SLA do departamento é de 54,7% e a taxa de atraso chega a 46,7%, com tempo médio de 88,2 h. Três dos cinco principais gargalos por tipo pertencem a ele, e Baixa de ativo lidera o ranking com 52,6% de atraso.
2. **Suprimentos e Administrativo também estão em situação crítica.** Suprimentos tem SLA de 63,8% e atraso de 36,6%; Administrativo tem SLA de 65,6% e atraso de 35,5%. Cotação de fornecedor, de Suprimentos, aparece entre os cinco maiores gargalos, com 43,5% de atraso.
3. **O Financeiro concentra o maior número de pendentes vencidas.** São 18 solicitações, mesmo com SLA de 78,0%, melhor que o de vários outros departamentos. O resultado mostra que SLA agregado e fila vencida contam histórias diferentes.

## Recomendações

1. **Priorizar Gestão de Ativos, começando por Baixa de ativo e Manutenção corretiva.** São os dois tipos com mais atraso do ranking, 52,6% e 47,4%, e estão no departamento de pior SLA. Vale revisar o fluxo desses dois tipos antes de qualquer ação ampla.
2. **Tratar a fila vencida do Financeiro separadamente.** As 18 pendentes vencidas pedem uma ação pontual de limpeza, independente da melhoria de processo.
3. **Usar Operações como referência.** É o melhor departamento, com SLA de 84,9%, atraso de 15,5% e tempo médio de 13,8 h. Comparar o fluxo dele com o de Suprimentos e Administrativo pode indicar práticas replicáveis.

## Ressalvas

Novembro de 2026 é mês parcial, com SLA parcial de 73,7%, e não deve ser comparado com meses fechados. A comparação disponível entre meses fechados é a de outubro, com 77,3%, contra setembro, e o relatório não permite concluir se há tendência. Há também 232 registros em quarentena, 2,86% do total, que ficaram fora dos indicadores. O relatório mostra onde estão os atrasos, mas não as causas, e os dados são sintéticos.
