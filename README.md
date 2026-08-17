# Análise e Modelagem de Reservas de Hotel

**Projeto**: Desafio extra — Introdução à Inteligência Artificial (Carreira Tech — SCTEC)
**Autor**: Wagner Sousa
**Data**: 2026-08-16
**Dataset**: Hotel Booking Demand (Kaggle) — 119.390 reservas × 32 colunas

## 1. Etapas de Desenvolvimento

Projeto desenvolvido em Python 3.13 com Docker, seguindo Test-Driven Development
(TDD) — cada comportamento implementado teve o teste escrito antes da
implementação (ciclo red-green-refactor). A suíte completa roda no container e
está 100% verde.

1. **Importação e tratamento**: `src/booking/data.py` carrega o CSV, valida a
   integridade do arquivo (detecção de linhas corrompidas), inspeciona a
   estrutura e aplica tratamento de nulos, duplicados, tipos e outliers,
   registrando cada decisão em um relatório JSON.
2. **Análise exploratória**: `src/booking/eda.py` calcula agrupamentos e
   relações (cancelamento por hotel, lead time, sazonalidade, ADR, países,
   tendência temporal); `src/booking/visualize.py` gera 6 figuras PNG.
3. **Modelagem preditiva**: `src/booking/features.py` cria variáveis derivadas
   e codifica categóricas; `src/booking/model.py` divide treino/teste de forma
   estratificada e treina Árvore de Decisão e Random Forest, avaliando com
   acurácia, matriz de confusão e relatório de classificação.
4. **Orquestração**: `run_analysis.py --stage full|clean|eda|model|sample`
   executa o fluxo ponta a ponta dentro do container. O estágio `model` também
   gera as figuras das matrizes de confusão de cada modelo
   (`outputs/figures/matriz_confusao_*.png`), e o estágio `sample` gera a
   amostra estratificada em `data/sampled/hotel_bookings_amostra.csv`.

## 2. Decisões de Tratamento de Dados

| Problema | Decisão | Justificativa |
|----------|---------|---------------|
| Nulos em `children` | Imputação para 0 | Ausência de crianças é o caso mais comum |
| Nulos em `country` | Substituição por `Unknown` | País desconhecido não deve ser descartado |
| Nulos em `agent`/`company` | Imputação para 0 | Ausência de agência/empresa (reserva direta) |
| Duplicados | Remoção de linhas 100% idênticas | Dados redundantes |
| `adr` ≤ 0 | Remoção | Tarifa diária inválida (0 ou negativa) |
| Outliers de `adr`/`lead_time` (IQR) | Mantidos, documentados | IQR captura negócios legítimos (suítes caras, longa antecedência) |
| Tipos | Numéricas → `int64`/`float`; categóricas → `category`; mês → número | Padronização para análise e modelagem |

O arquivo original nunca é editado: os dados tratados são salvos em
`data/processed/hotel_bookings_clean.csv`, reproduzíveis a partir do bruto.

Para fins de empacotamento da entrega (limite de 20 MB), o projeto oferece uma
**amostra reproduzível** de 40.000 registros (`src/booking/sample.py`): amostragem
estratificada por `is_canceled` com seed fixa (42), preservando a proporção de
cancelamento do dataset original (desvio medido: 0.00 p.p.). A remoção de
registros para a entrega é registrada neste documento; o dataset completo
permanece intacto em `data/raw/hotel_bookings.csv` (119.390 linhas).

## 3. Principais Insights da AED

- **Cancelamento por hotel**: taxas de cancelamento distintas entre City Hotel
  e Resort Hotel, evidenciando comportamento diferente por segmento.
- **Lead time**: reservas com maior antecedência apresentam maior propensão ao
  cancelamento — cliente que planeja longe tende a desistir mais.
- **Sazonalidade**: demanda e taxas de cancelamento variam ao longo do ano,
  com picos em meses de alta temporada (verão), acompanhados por tarifas (ADR)
  maiores.
- **País de origem**: pequeno grupo de países concentra a maior parte das
  reservas (mercado altamente concentrado).
- **Tendência temporal**: volume de reservas cresce entre 2015 e 2017, com
  cancelamentos acompanhando o volume de forma proporcional.

Esses insights orientaram o feature engineering (meses numéricos, total de
noites, encoding de país por frequência).

## 4. Análise dos Resultados do Modelo

Modelos treinados com alvo `is_canceled`, divisão estratificada (20% teste,
seed fixa 42) e variáveis com leakage excluídas (`reservation_status*`).

| Modelo | Acurácia | Precisão (cancelado) | Recall (cancelado) | F1 (cancelado) |
|--------|----------|----------------------|--------------------|----------------|
| Decision Tree | 0.814 | 0.691 | 0.598 | 0.641 |
| Random Forest | 0.829 | 0.781 | 0.533 | 0.634 |

O **Random Forest** vence em acurácia (0.829) e precisão de cancelamento
(0.781), enquanto a Árvore de Decisão tem recall levemente maior (0.598). O
modelo é útil para segmentar clientes de alto risco de cancelamento — útil para
políticas de overbooking e ofertas. A precisão mais alta que o recall indica
falsos negativos (cancelamentos não previstos), tolerável nesse contexto.

## 5. Como Executar

```bash
docker compose run --rm app               # uv sync + suíte de testes
docker compose run --rm app /bin/sh -c "uv run python run_analysis.py --stage full"
docker compose run --rm app /bin/sh -c "uv run python run_analysis.py --stage sample"
```

## Estrutura do Projeto

- `src/booking/` — código-fonte (data, eda, visualize, features, model, sample, config)
- `tests/` — suíte pytest (unit + integração)
- `data/raw/` — dataset original | `data/processed/` — dados tratados | `data/sampled/` — amostra da entrega
- `outputs/figures/` — visualizações (6 AED + 2 matrizes de confusão) | `outputs/model/` — métricas do modelo
- `run_analysis.py` — entrypoint CLI