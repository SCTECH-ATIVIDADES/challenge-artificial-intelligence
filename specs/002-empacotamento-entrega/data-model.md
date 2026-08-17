# Data Model: Matrizes de Confusão e Amostragem

**Feature**: 002-empacotamento-entrega | **Date**: 2026-08-16

## Entidades

### Amostra de Reservas

Subconjunto reprodutível do dataset de reservas tratadas, usado no pacote de
entrega.

| Campo | Tipo | Validação |
|-------|------|-----------|
| linhas | int | 40.000–50.000 (padrão 40.000) |
| is_canceled | float (proporção) | desvio ≤ 1 p.p. vs dataset original (~37%) |
| seed | int | fixa (`config.SEED` = 42) |
| origem | path | `data/processed/hotel_bookings_clean.csv` |
| destino | path | `data/sampled/hotel_bookings_amostra.csv` |

Regra de amostragem: estratificada por `is_canceled` via
`groupby('is_canceled').sample(frac, random_state=seed)` + shuffle final
determinístico. Dataset original (`data/raw/`) nunca é editado.

### Matriz de Confusão

Figura gerada por modelo treinado, complemento visual do `metrics.json`.

| Campo | Tipo | Validação |
|-------|------|-----------|
| modelo | str | `decision_tree` \| `random_forest` |
| arquivo | path | `outputs/figures/matriz_confusao_<modelo>.png` |
| rótulos | list[str] | `["Não cancelado", "Cancelado"]` |
| origem | função | matriz de confusão retornada por `model.avaliar()` |

### Pacote de Entrega

> Removido do escopo: empacotamento (.zip/.rar) é responsabilidade do dev
> (per clarificação do feature 001). A amostra entra no pacote; o projeto
> entrega os artefatos completos e prontos para empacotar.

## Relações

- Amostra de Reservas ← deriva de dataset tratado (feature 001)
- Matriz de Confusão ← deriva de avaliação do modelo (feature 001)