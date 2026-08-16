# Implementation Plan: Análise e Modelagem de Reservas de Hotel

**Branch**: `001-hotel-booking-analysis` | **Date**: 2026-08-16 | **Spec**: specs/001-hotel-booking-analysis/spec.md

**Input**: Feature specification from `/specs/001-hotel-booking-analysis/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command; its definition describes the execution workflow.

## Summary

Desafio acadêmico: AED + modelo preditivo de classificação sobre o dataset
público "Hotel Booking Demand" (119.390 reservas × 32 colunas). Pipeline em
Python com quatro estágios obrigatórios (importação/tratamento → AED →
visualizações → modelagem com alvo `is_canceled`), documentação e pacote de
entrega ≤ 20 MB.

## Technical Context

**Language/Version**: Python 3.13 (imagem base `python:3.13-trixie`, gerenciado via `uv`)

**Primary Dependencies**: pandas, numpy, matplotlib, seaborn, scikit-learn, pytest

**Storage**: arquivos — `data/raw/hotel_bookings.csv` (dataset), `data/processed/` (dados tratados), `outputs/figures/` (gráficos), `outputs/model/` (artefatos)

**Testing**: pytest (TDD — Red-Green-Refactor estrito)

**Target Platform**: container Docker (dev e deploy), Linux

**Project Type**: pipeline de análise de dados + aprendizado de máquina (pacote Python + script de orquestração)

**Performance Goals**: N/A — dataset de ~119k linhas; execução ponta a ponta em segundos/minutos

**Constraints**: dev e deploy via Docker (paridade); testes 100% verdes no container antes de commit/merge/deploy; entrega única ≤ 20 MB

**Scale/Scope**: 119.390 registros, 32 colunas, alvo binário `is_canceled`

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Gates derivados da constituição v1.2.0 (`.specify/memory/constitution.md`):

| Princípio | Gate | Estado |
|-----------|------|--------|
| I. Reproducibilidade | seeds fixas, dataset versionado, deps declaradas | ✅ |
| II. Higiene de Dados (NN) | nulos/duplicados/tipos/outliers tratados explicitamente e documentados | ✅ |
| III. AED Antes da Modelagem (NN) | nenhum modelo antes de AED completa; `is_canceled` analisado | ✅ |
| IV. Modelagem e Avaliação | alvo `is_canceled`, treino/teste, acurácia + matriz de confusão + relatório | ✅ |
| V. Visualização e Documentação | gráficos salvos; documentação > 800 chars com 5 tópicos | ✅ |
| VI. Containerização | dev/deploy via Docker, deps explícitas | ✅ |
| VII. TDD (NN) | testes primeiro (red), depois implementação (green), refactor | ✅ |

Nenhuma violação; nenhuma justificativa de complexidade necessária.
Complexity Tracking: não preenchido (sem violações).

## Project Structure

### Documentation (this feature)

```text
specs/001-hotel-booking-analysis/
├── plan.md              # Este arquivo (/speckit.plan)
├── research.md          # Fase 0 (/speckit.plan)
├── data-model.md        # Fase 1 (/speckit.plan)
├── quickstart.md        # Fase 1 (/speckit.plan)
├── checklists/          # Checklists de qualidade
└── tasks.md             # Fase 2 (/speckit.tasks - não criado pelo plan)
```

### Source Code (repository root)

```text
data/
├── raw/hotel_bookings.csv     # dataset original (commitado/referenciado)
└── processed/                 # dados tratados (gerado)
outputs/
├── figures/                   # visualizações (PNG)
└── model/                     # artefatos do modelo (gerado)
src/booking/
├── __init__.py
├── config.py                  # caminhos, seeds, hiperparâmetros
├── data.py                    # load_csv, clean (nulos/dup/outliers), tipos
├── features.py                # feature engineering
├── eda.py                     # filtros, groupby, tabelas-resumo
├── visualize.py               # gráficos → outputs/figures
├── model.py                   # treino, avaliação, relatório
└── pipeline.py                # orquestração ponta a ponta
tests/
├── unit/
│   ├── test_data.py
│   ├── test_features.py
│   ├── test_eda.py
│   └── test_model.py
└── integration/
    └── test_pipeline.py
run_analysis.py                # entrypoint CLI: --stage full|clean|eda|model
pyproject.toml                 # deps (uv), config pytest
requirements.txt               # lock compatível
Dockerfile                     # dev (uv, pytest) + stage de deploy
docker-compose.yml             # dev container
README.md                      # documentação do projeto
```

**Structure Decision**: projeto único — pacote Python `src/booking/` com
módulos testáveis (Princípio VII/TDD), dados e saídas em diretórios dedicados,
entrypoint `run_analysis.py` para execução em container. Notebook opcional de
demonstração por cima do pacote.

## Phase 0 Output

Ver `research.md` — decisões D1–D7 (arquitetura modular, stack, tratamento,
leakage, estratificação, encoding, modelo). Nenhuma marca de
[NEEDS CLARIFICATION] permanece.

## Phase 1 Output

- `data-model.md` — entidade Reservation, campos, regras de validação e estado
- `contracts/` — **NÃO aplicável**: pipeline interno de análise, sem interface
  externa (pulado por regra do comando)
- `quickstart.md` — cenários de validação executáveis

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

Nenhuma violação. Tabela vazia intencionalmente.