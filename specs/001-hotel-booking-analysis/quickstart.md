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

## Pacote de entrega

Compactar em `.zip`/`.rar` ≤ 20 MB: código-fonte, `data/raw/hotel_bookings.csv`,
`outputs/figures/`, `README.md`. Se exceder 20 MB, remover registros do dataset
e registrar a remoção (ver spec FR-011 / edge cases).