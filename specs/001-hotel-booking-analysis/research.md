# Research Notes: Análise e Modelagem de Reservas de Hotel

**Feature**: specs/001-hotel-booking-analysis

## Dataset — Hotel Booking Demand

- **Origem**: Kaggle — https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- **Tamanho**: 119.390 linhas × 32 colunas (20 categóricas, 12 numéricas)
- **Período**: reservas com chegada entre jul/2015 e ago/2017
- **Composição**: City Hotel (~79.330) e Resort Hotel (~40.060), hotéis em Portugal
- **Sem dados pessoais** de hóspedes

### Colunas (32)

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| hotel | cat | City Hotel ou Resort Hotel |
| is_canceled | cat (alvo) | 1 = cancelada, 0 = não cancelada |
| lead_time | num | dias entre reserva e chegada |
| arrival_date_year / month / week_number / day_of_month | cat/num | datas de chegada |
| stays_in_weekend_nights / stays_in_week_nights | num | noites de estadia |
| adults / children / babies | num | composição do grupo |
| meal | cat | tipo de refeição |
| country | cat | país de origem do hóspede (~150 valores) |
| market_segment / distribution_channel | cat | canal e segmento da reserva |
| is_repeated_guest | num | hóspede repetido |
| previous_cancellations / previous_bookings_not_canceled | num | histórico do hóspede |
| reserved_room_type / assigned_room_type | cat | tipo de quarto |
| booking_changes | num | alterações na reserva |
| deposit_type | cat | tipo de depósito |
| agent / company | num | agência/empresa (nulos frequentes) |
| days_in_waiting_list | num | dias na fila de espera |
| customer_type | cat | tipo de cliente |
| adr | num | tarifa média diária |
| required_car_parking_spaces | num | vagas de estacionamento |
| total_of_special_requests | num | pedidos especiais |
| reservation_status / reservation_status_date | cat/num | status final da reserva |

## Decisões

### D1 — Arquitetura modular com TDD
- **Decision**: Pacote Python `src/booking/` com módulos separados (data, features,
  eda, visualize, model, pipeline) + suíte `pytest`; notebook/script de
  orquestração por cima.
- **Rationale**: Constituição exige TDD (Red-Green-Refactor) e testes executando
  no container; módulos puros (DataFrame in → DataFrame out) são diretamente
  testáveis.
- **Alternatives considered**: notebook único monolítico — rejeitado por
  dificultar testes e reprodutibilidade.

### D2 — Stack
- **Decision**: Python 3.13, pandas, numpy, matplotlib, seaborn, scikit-learn,
  pytest. Gerenciado via `uv` (já presente no Dockerfile base).
- **Rationale**: bibliotecas padrão do mercado para AED/ML; imagem base
  `python:3.13-trixie` já disponível.
- **Alternatives considered**: PySpark (desnecessário para 119k linhas).

### D3 — Tratamento de valores
- **Decision**: nulos tratados por coluna: `children` (maioria nulo = 0),
  `country` (nulo → "Unknown" ou descartado em análises), `agent`/`company`
  (nulos → 0 / classe "none"). Duplicados exatos removidos. Outliers em
  `adr`/`lead_time` identificados por IQR e avaliados caso a caso.
- **Rationale**: decisões explícitas e documentadas por coluna, sem tratamento
  silencioso (Princípio II).

### D4 — Vazamento de dados (leakage)
- **Decision**: `reservation_status` e `reservation_status_date` NÃO entram na
  modelagem — codificam diretamente o cancelamento (Canceled/Check-Out).
  Usados apenas na verificação de consistência do alvo na EDA.
- **Rationale**: uso dessas colunas inflaria artificialmente as métricas;
  documentado como insight de modelagem.

### D5 — Desbalanceamento do alvo
- **Decision**: divisão treino/teste estratificada por `is_canceled`
  (`stratify`), seeds fixas; relatório de classificação (precisão/recall/F1)
  além de acurácia.
- **Rationale**: ~37% de cancelamentos — desbalanceamento moderado; acurácia
  isolada é enganosa.
- **Alternatives considered**: SMOTE/class_weight — não exigido pelo desafio;
  stratify + métricas por classe é suficiente no nível introdutório.

### D6 — Codificação de variáveis categóricas
- **Decision**: OneHotEncoding nas categóricas de baixa cardinalidade;
  `country` (alta cardinalidade) tratado com agrupamento de categorias raras
  ou codificação de frequência; decisão final no data-model.
- **Rationale**: balanceia simplicidade vs cardinalidade; `country` usado
  plenamente na EDA (insight exigido pelo desafio), com estratégia simples no
  modelo.

### D7 — Modelo
- **Decision**: comparar Árvore de Decisão e Random Forest com
  `random_state` fixo; seleção por acurácia + relatório de classificação.
- **Rationale**: modelos introdutórios exigidos pelo desafio, interpretáveis e
  baratos para 119k linhas.

## Práticas para TDD em data science
- Funções puras DataFrame-in/DataFrame-out facilitam teste unitário.
- Testar invariantes dos dados (sem nulos após limpeza, tipos corretos,
  alvo binário 0/1, divisão estratificada preserva proporção).
- Fixtures com amostras pequenas determinísticas do dataset.
- Pipeline completa testada ponta a ponta (dados → modelo → métricas) no
  container, antes de merge/deploy (Princípios VI e VII).