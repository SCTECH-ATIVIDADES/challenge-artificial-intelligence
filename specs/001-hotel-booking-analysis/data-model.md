# Data Model: Reservas de Hotel

**Feature**: specs/001-hotel-booking-analysis

## Entidade: Reservation (Reserva)

Representa uma reserva individual de hotel (City ou Resort). Fonte: arquivo
CSV "Hotel Booking Demand" (uma linha = uma reserva).

### Campos

| Campo | Tipo | Descrição | Validação |
|-------|------|-----------|-----------|
| hotel | cat | City Hotel / Resort Hotel | ∈ {City Hotel, Resort Hotel} |
| is_canceled | num (alvo) | 0/1 | binário {0, 1} |
| lead_time | num | dias entre reserva e chegada | >= 0 |
| arrival_date_year | num | ano de chegada | inteiro 2015–2017 |
| arrival_date_month | cat | mês de chegada | nome de mês válido |
| arrival_date_week_number | num | semana do ano | 1–53 |
| arrival_date_day_of_month | num | dia do mês | 1–31 |
| stays_in_weekend_nights | num | noites de fim de semana | >= 0, inteiro |
| stays_in_week_nights | num | noites em dias úteis | >= 0, inteiro |
| adults | num | adultos | >= 0, inteiro |
| children | num | crianças | >= 0, inteiro; nulo → 0 |
| babies | num | bebês | >= 0, inteiro |
| meal | cat | tipo de refeição | categórico conhecido |
| country | cat | país de origem | texto; nulo → "Unknown" |
| market_segment | cat | segmento de mercado | categórico |
| distribution_channel | cat | canal de distribuição | categórico |
| is_repeated_guest | num | hóspede repetido | binário {0, 1} |
| previous_cancellations | num | cancelamentos anteriores | >= 0, inteiro |
| previous_bookings_not_canceled | num | reservas anteriores não canceladas | >= 0, inteiro |
| reserved_room_type | cat | tipo de quarto reservado | categórico |
| assigned_room_type | cat | tipo de quarto atribuído | categórico |
| booking_changes | num | alterações na reserva | >= 0, inteiro |
| deposit_type | cat | tipo de depósito | categórico |
| agent | num | ID da agência | nulo → 0 |
| company | num | ID da empresa | nulo → 0 |
| days_in_waiting_list | num | dias em fila de espera | >= 0, inteiro |
| customer_type | cat | tipo de cliente | categórico |
| adr | num | tarifa média diária | >= 0 |
| required_car_parking_spaces | num | vagas de estacionamento | >= 0, inteiro |
| total_of_special_requests | num | pedidos especiais | >= 0, inteiro |
| reservation_status | cat | status final (NÃO entra no modelo) | usado só na EDA |
| reservation_status_date | num | data do status (NÃO entra no modelo) | usado só na EDA |

### Regras de tratamento (Princípio II — Higiene de Dados)

1. **Nulos**: `children` → 0; `country` → "Unknown"; `agent`/`company` → 0.
   Demais nulos → avaliação caso a caso, decisão registrada.
2. **Duplicados**: remover linhas totalmente duplicadas; quantidade registrada.
3. **Tipos**: `is_canceled`, `is_repeated_guest`, `booking_changes` etc. →
   inteiro; categóricas → `category`/str; `arrival_date_month` → ordem
   temporal quando usada em tendências.
4. **Outliers**: `adr` e `lead_time` inspecionados via IQR; outliers avaliados
   (ex.: `adr` = 0 ou valores extremos) e decisão documentada, sem exclusão
   silenciosa.

### Regras de modelagem (Princípio IV)

- Alvo: `is_canceled`.
- Excluir do treino: `reservation_status`, `reservation_status_date`
  (vazamento — codificam o cancelamento; ver research.md D4).
- Divisão estratificada por `is_canceled`, `random_state` fixo.
- Codificação: OneHot para categóricas de baixa cardinalidade; `country` com
  agrupamento de raras/codificação de frequência.

### Estados (reserva)

```
RESERVADO → CANCELADA (is_canceled = 1)
RESERVADO → CONCLUÍDA  (is_canceled = 0)
```

Observação: o dataset contém reservas efetivadas e canceladas no momento da
coleta; não há modelagem de transição temporal no escopo do desafio.