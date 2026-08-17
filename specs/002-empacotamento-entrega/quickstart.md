# Quickstart: Validação — Matrizes de Confusão e Amostragem

**Feature**: 002-empacotamento-entrega | **Date**: 2026-08-16

## Pré-requisitos

- Docker + `docker compose` (constituição VI — tudo roda no container)
- Feature 001 implementado (dataset tratado, modelo treinado, figuras AED, `metrics.json`)

## Comandos

```bash
# 1. Subir ambiente + rodar testes (22 existentes + novos desta feature)
docker compose run --rm app

# 2. Pipeline completo do zero (regenera figuras AED + matrizes de confusão + metrics.json)
docker compose run --rm app /bin/sh -c "uv run python run_analysis.py --stage full"

# 3. Gerar amostra do dataset (estratificada, seed fixa)
docker compose run --rm app /bin/sh -c "uv run python run_analysis.py --stage sample"
```

> Empacotamento (.zip/.rar) é responsabilidade do dev (feature 001 — FR-011/SC-001).
> A amostra `data/sampled/hotel_bookings_amostra.csv` entra no pacote; o projeto
> entrega os artefatos completos e prontos para empacotar.

## Cenários de validação

| # | Cenário | Comando | Resultado esperado |
|---|---------|---------|--------------------|
| 1 | Figuras da matriz de confusão | `--stage full` | `outputs/figures/matriz_confusao_decision_tree.png` e `matriz_confusao_random_forest.png` criados (total 8 PNGs) |
| 2 | Amostragem reprodutível | `--stage sample` (2×) | `data/sampled/hotel_bookings_amostra.csv` com 40.000 linhas, proporção `is_canceled` ~37% (±1 p.p.), byte-idêntico nas 2 execuções |
| 3 | Dataset original intacto | após sampling | `data/raw/hotel_bookings.csv` inalterado (119.390 linhas) |
| 4 | Suíte completa | `docker compose run --rm app` | 100% verde (testes existentes + novos) |

## Detalhes de referência

- Amostragem: ver `data-model.md` (entidade Amostra de Reservas) e decisão E1 em `research.md`
- Figura da matriz: entidade Matriz de Confusão em `data-model.md`, decisão E3 em `research.md`

## Resultados observados

> Preenchido na implementação (T016 — verificação em container).

| Verificação | Comando | Resultado observado |
|-------------|---------|---------------------|
| Suíte de testes | `docker compose run --rm app` | **30 passed** (22 existentes + 8 novos: test_visualize_matrix 2, test_sample 4, test_features +1, test_pipeline +1), 23 warnings benignos |
| Matrizes de confusão | `--stage full` | `outputs/figures/matriz_confusao_decision_tree.png` + `matriz_confusao_random_forest.png` gerados (total **8 PNGs**) |
| Amostragem | `--stage sample` | `data/sampled/hotel_bookings_amostra.csv` com **40.000 linhas**, desvio `is_canceled` vs fonte **0.00 p.p.** (≤1 p.p.) |
| Pipeline completo | `--stage full` | clean → eda → model regeneraram todos os artefatos sem falhas críticas; métricas idênticas ao feature 001 (DT 0.814 / RF 0.829) |