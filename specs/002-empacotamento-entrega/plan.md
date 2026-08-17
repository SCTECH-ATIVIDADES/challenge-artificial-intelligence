# Implementation Plan: Matrizes de Confusão e Amostragem do Dataset

**Branch**: `002-empacotamento-entrega` | **Date**: 2026-08-16 | **Spec**: specs/002-empacotamento-entrega/spec.md

**Input**: Feature specification from `/specs/002-empacotamento-entrega/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command; its definition describes the execution workflow.

## Summary

Extensão do projeto `001-hotel-booking-analysis` (já implementado) para
finalizar os artefatos de entrega do desafio: (1) gerar figura da matriz de
confusão por modelo (Árvore de Decisão + Random Forest), (2) criar amostra
reprodutível do dataset (40–50 mil linhas, seed fixa, preservando proporção de
`is_canceled`). O empacotamento (.zip/.rar) é responsabilidade do dev (per
clarificação do feature 001 — FR-011/SC-001) e fica fora do escopo do projeto.

## Technical Context

**Language/Version**: Python 3.13 (stack existente do projeto; imagem `python:3.13-trixie` via `uv`)

**Primary Dependencies**: pandas, seaborn, matplotlib, scikit-learn (existentes) + stdlib `csv`, `argparse`, `pathlib` (amostragem — sem novas libs)

**Storage**: arquivos — `data/sampled/hotel_bookings_amostra.csv` (amostra), `outputs/figures/` (8 PNGs: 6 AED + 2 matrizes), `outputs/model/metrics.json`

**Testing**: pytest (TDD — Red-Green-Refactor estrito, constituição VII)

**Target Platform**: container Docker (dev e deploy), Linux

**Project Type**: pipeline de análise de dados + módulo de amostragem (aditivo ao pacote `src/booking/`)

**Performance Goals**: N/A — amostra de ~40 mil linhas; execução em segundos

**Constraints**: seed fixa na amostragem, dev e deploy via Docker (paridade), tudo executado no container Docker

**Scale/Scope**: dataset 119.390 registros → amostra 40–50 mil; 8 figuras + 1 JSON como artefatos finais

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Gates derivados da constituição v1.2.0 (`.specify/memory/constitution.md`):

| Princípio | Gate | Estado |
|-----------|------|--------|
| I. Reproducibilidade | seed fixa na amostragem; figuras e amostra regeneráveis do zero | ✅ |
| II. Higiene de Dados (NN) | amostra preserva distribuição do alvo; dataset original intacto; simplificação registrada | ✅ |
| III. AED Antes da Modelagem (NN) | sem nova modelagem; matrizes de confusão derivam de modelos já avaliados | ✅ |
| IV. Modelagem e Avaliação | matriz de confusão por modelo como figura, além das métricas | ✅ |
| V. Visualização e Documentação | figuras salvas como PNG; documentação já entregue no feature 001 | ✅ |
| VI. Containerização | todas as etapas (amostragem, figuras, testes) rodam no container | ✅ |
| VII. TDD (NN) | testes primeiro (red) para amostragem e figuras | ✅ |

Nenhuma violação; nenhuma justificativa de complexidade necessária.
Complexity Tracking: não preenchido (sem violações).

## Project Structure

### Documentation (this feature)

```text
specs/002-empacotamento-entrega/
├── plan.md              # Este arquivo (/speckit.plan)
├── research.md          # Fase 0 (/speckit.plan)
├── data-model.md        # Fase 1 (/speckit.plan)
├── quickstart.md        # Fase 1 (/speckit.plan)
├── checklists/          # Checklists de qualidade
└── tasks.md             # Fase 2 (/speckit.tasks - não criado pelo plan)
```

### Source Code (repository root)

```text
# Extensão do projeto existente (feature 001 já implementado)
data/
├── raw/hotel_bookings.csv      # dataset completo (inalterado, fica no repo)
├── processed/                  # dados tratados (existentes)
└── sampled/
    └── hotel_bookings_amostra.csv  # amostra reprodutível (entra no pacote do dev)
outputs/
├── figures/
│   ├── *.png                    # 6 figuras AED (existentes)
│   └── matriz_confusao_*.png    # 2 NOVAS (Decision Tree + Random Forest)
└── model/metrics.json           # métricas (existente)
src/booking/
├── sample.py                    # amostragem estratificada (NOVO)
├── visualize.py                 # + matriz_confusao() (estendido)
├── model.py                     # + expor confusion_matrix p/ figura (estendido)
└── (demais módulos existentes: data, eda, features, config, __init__)
tests/
├── unit/
│   ├── test_sample.py           # NOVO
│   ├── test_visualize_matrix.py # NOVO (figura da matriz de confusão)
│   └── (test_data, test_eda, test_features existentes)
└── integration/
    └── test_pipeline.py         # + assert matrizes/amostra (estendido)
run_analysis.py                  # entrypoint CLI existente (+ stage que regenera figuras)
```

**Structure Decision**: projeto único aditivo — novas responsabilidades em
módulos dedicados testáveis (`sample.py`), figuras da matriz de confusão em
`visualize.py` (padrão já existente), sem alterar o pipeline existente.
Amostra gitignored.

## Phase 0 Output

Ver `research.md` — decisões E1–E4 (amostragem estratificada, armazenamento da
amostra, figura da matriz de confusão, integração com pipeline). Nenhuma marca
de [NEEDS CLARIFICATION] permanece.

## Phase 1 Output

- `data-model.md` — entidades Amostra de Reservas e Matriz de Confusão;
  regras de validação
- `contracts/` — **NÃO aplicável**: pipeline interno, sem interface externa
  (pulado por regra do comando)
- `quickstart.md` — cenários de validação executáveis

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

Nenhuma violação. Tabela vazia intencionalmente.