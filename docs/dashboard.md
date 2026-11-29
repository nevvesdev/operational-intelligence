# Dashboard gerencial

Painel gerencial da Nexus Serviços Corporativos, construído sobre as tabelas da camada gold. Os dados vêm de `reports/indicadores_operacionais.xlsx`, gerado por `python -m src.gerar_indicadores`.

As imagens abaixo são uma prévia do painel, geradas a partir dos mesmos CSVs de indicadores.

## Fontes de dados

| Aba | Origem | Uso |
|---|---|---|
| geral | gold_kpi_geral | Cartões da visão geral |
| departamento | gold_kpi_departamento | Barras, tabela e semáforo por departamento |
| tipo | gold_kpi_tipo | Ranking de gargalos |
| mensal | gold_kpi_mensal | Evolução de SLA e volume |
| qualidade | gold_qualidade | Registros tratados e em quarentena |

## Páginas

### 1. Visão geral

Cinco indicadores no topo: SLA, taxa de atraso, tempo médio, solicitações tratadas e pendentes atrasadas. Abaixo, o SLA por departamento em ordem crescente, com linha de meta em 90%.

![Visão geral](img/dashboard-visao-geral.png)

### 2. Departamentos e gargalos

Tabela com semáforo por departamento, taxa de atraso em barras e o ranking dos 10 tipos de solicitação que mais travam a operação.

![Departamentos e gargalos](img/dashboard-departamentos.png)

### 3. Evolução e qualidade

Série mensal de SLA e de volume, com novembro/2026 sinalizado como mês parcial, e o resumo do tratamento da base: brutos, tratados e em quarentena.

![Evolução e qualidade](img/dashboard-evolucao.png)

## Regras de cor

| Indicador | Verde | Amarelo | Vermelho |
|---|---|---|---|
| SLA | 90% ou mais | 80% a 89,9% | Abaixo de 80% |
| Taxa de atraso | Abaixo de 20% | 20% a 30% | Acima de 30% |

## Leituras principais

- O SLA geral é de 73,3%, abaixo da meta de 90%, e nenhum departamento a atinge.
- Gestão de Ativos tem o pior resultado: SLA de 54,7% e taxa de atraso de 46,7%.
- Baixa de ativo é o tipo que mais trava a operação, com 52,6% de atraso.
- Operações é o melhor departamento, com SLA de 84,9%.

## Limitações

- Novembro/2026 é mês parcial, com dados até 26/11, e não deve ser comparado com meses fechados.
- A quarentena subestima as pendentes: 115 contadas contra 147 reais na base de origem.
- Os dados são sintéticos, gerados com semente fixa para reprodutibilidade.