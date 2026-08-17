# Quickstart — Validação de Reservas de Hotel

**Feature**: specs/001-hotel-booking-analysis
**Artefatos de referência**: `data-model.md` (campos/regras), `plan.md` (estrutura)

## Pré-requisitos

- Docker instalado
- Dataset `hotel_bookings.csv` em `data/raw/` (Kaggle — Hotel Booking Demand)

## Setup

```bash
docker compose build
docker compose up -d
docker compose exec app uv sync
```

## Validação ponta a ponta (no container)

```bash
# 1. Testes (TDD) — deve estar 100% verde
docker compose exec app uv run pytest -q

# 2. Pipeline completo — dados → AED → visualizações → modelo
docker compose exec app uv run python run_analysis.py --stage full
```

## Cenários de validação

| Cenário | Comando | Resultado esperado |
|---------|---------|--------------------|
| Limpeza | `run_analysis.py --stage clean` | `data/processed/` gerado; relatório de tratamento impresso |
| AED + gráficos | `run_analysis.py --stage eda` | figuras em `outputs/figures/`; insights no console |
| Modelo | `run_analysis.py --stage model` | métricas (acurácia, matriz de confusão, precisão/recall/F1) |
| Suíte de testes | `uv run pytest -q` | todos os testes passam no container |

## Resultados esperados

- `outputs/figures/*.png`: distribuição/cancelamento por hotel, lead time vs
  cancelamento, sazonalidade, ADR, top países, tendência temporal
- `outputs/model/metrics.json`: acurácia, matriz de confusão e relatório de
  classificação
- Documentação `README.md` com os 5 tópicos obrigatórios (> 800 caracteres)

## Resultados observados (validação T041)

Executado em 2026-08-16 no container (`docker compose run --rm app`):

- Suíte de testes: **22 passed** (US1 ×9, US2 ×6, US3 ×6, integração ×1)
- Pipeline completa `--stage full`: OK
  - `data/processed/hotel_bookings_clean.csv` + relatório de tratamento gerados
  - 6 figuras em `outputs/figures/`
  - `outputs/model/metrics.json` salvo
- Métricas (holdout estratificado 20%, seed 42):
  - Decision Tree: acurácia 0.814, F1(cancelado) 0.641
  - Random Forest: acurácia 0.829, F1(cancelado) 0.634
  - Melhor por acurácia: Random Forest

## Pacote de entrega

Os artefatos do projeto (código-fonte, `data/raw/hotel_bookings.csv`,
`outputs/figures/`, `README.md`) cabem em pacote único ≤ 20 MB (1.52 MB
medidos). O empacotamento `.zip`/`.rar` é responsabilidade do dev — fora do
escopo do projeto (ver spec FR-011 / SC-001 / clarificação). Se o dev
remover registros do dataset para caber, a remoção deve ser registrada.