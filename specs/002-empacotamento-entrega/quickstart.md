# Quickstart: Validação — Matrizes de Confusão, Amostragem e Empacotamento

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

# 4. Empacotar a entrega (gera + valida o zip)
docker compose run --rm app /bin/sh -c "uv run python scripts/package_zip.py"

# 5. Validar zip manualmente (fora do container, opcional)
python3 -c "import zipfile; z=zipfile.ZipFile('challenge_ia_wagner_sousa.zip'); print(z.testzip())"
```

## Cenários de validação

| # | Cenário | Comando | Resultado esperado |
|---|---------|---------|--------------------|
| 1 | Figuras da matriz de confusão | `--stage full` | `outputs/figures/matriz_confusao_decision_tree.png` e `matriz_confusao_random_forest.png` criados (total 8 PNGs) |
| 2 | Amostragem reprodutível | `--stage sample` (2×) | `data/sampled/hotel_bookings_amostra.csv` com 40.000 linhas, proporção `is_canceled` ~37% (±1 p.p.), byte-idêntico nas 2 execuções |
| 3 | Dataset original intacto | após sampling | `data/raw/hotel_bookings.csv` inalterado (119.390 linhas) |
| 4 | Empacotamento | `scripts/package_zip.py` | `challenge_ia_wagner_sousa.zip` gerado; script imprime validação OK (≤ 20 MB, `testzip()` = None) |
| 5 | Conteúdo do zip | unzip/listar | contém `run_analysis.py`, `src/booking/*.py`, amostra CSV, 8 PNGs, `metrics.json`, `README.md`, `challenge.md` |
| 6 | Pacote excede 20 MB | reduzir amostra / adicionar peso | script falha com erro claro orientando ajuste |
| 7 | Artefato ausente | deletar `metrics.json` | script falha listando o que falta |
| 8 | Suíte completa | `docker compose run --rm app` | 100% verde (testes existentes + novos) |

## Detalhes de referência

- Amostragem: ver `data-model.md` (entidade Amostra de Reservas) e decisão E1 em `research.md`
- Figura da matriz: entidade Matriz de Confusão em `data-model.md`, decisão E3 em `research.md`
- Empacotamento/validação: entidade Pacote de Entrega em `data-model.md`, decisões E4–E5 em `research.md`

## Resultados observados

> Preenchido na implementação (T0XX — verificação em container).