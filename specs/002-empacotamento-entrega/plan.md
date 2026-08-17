# Implementation Plan: Matrizes de Confusão, Amostragem e Empacotamento da Entrega

**Branch**: `002-empacotamento-entrega` | **Date**: 2026-08-16 | **Spec**: specs/002-empacotamento-entrega/spec.md

**Input**: Feature specification from `/specs/002-empacotamento-entrega/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command; its definition describes the execution workflow.

## Summary

Extensão do projeto `001-hotel-booking-analysis` (já implementado) para finalizar
a entrega do desafio: (1) gerar figura da matriz de confusão por modelo
(Árvore de Decisão + Random Forest), (2) criar amostra reprodutível do dataset
(40–50 mil linhas, seed fixa, preservando proporção de `is_canceled`) e
(3) script de empacotamento que gera `challenge_ia_wagner_sousa.zip` com
validação automática (≤ 20 MB e integridade). Reverte clarificação anterior
("zip feito pelo dev") por instrução explícita do usuário.

## Technical Context

**Language/Version**: Python 3.13 (stack existente do projeto; imagem `python:3.13-trixie` via `uv`)

**Primary Dependencies**: pandas, seaborn, matplotlib, scikit-learn (existentes) + stdlib `zipfile`, `csv`, `argparse`, `pathlib` (empacotamento e amostragem — sem novas libs)

**Storage**: arquivos — `data/sampled/hotel_bookings_amostra.csv` (amostra), `outputs/figures/` (8 PNGs: 6 AED + 2 matrizes), `outputs/model/metrics.json`, zip de entrega na raiz

**Testing**: pytest (TDD — Red-Green-Refactor estrito, constituição VII)

**Target Platform**: container Docker (dev e deploy), Linux

**Project Type**: pipeline de análise de dados + script CLI de empacotamento (aditivo ao pacote `src/booking/`)

**Performance Goals**: N/A — amostra de ~40 mil linhas; empacotamento em segundos

**Constraints**: zip ≤ 20 MB (tamanho descomprimido dentro do zip conta), seed fixa na amostragem, `unzip -t` (equivalente `zipfile.testzip()`) sem erros, tudo executado no container Docker

**Scale/Scope**: dataset 119.390 registros → amostra 40–50 mil; 8 figuras + 1 JSON no pacote

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Gates derivados da constituição v1.2.0 (`.specify/memory/constitution.md`):

| Princípio | Gate | Estado |
|-----------|------|--------|
| I. Reproducibilidade | seed fixa na amostragem; zip e figuras regeneráveis do zero | ✅ |
| II. Higiene de Dados (NN) | amostra preserva distribuição do alvo; dataset original intacto; simplificação registrada | ✅ |
| III. AED Antes da Modelagem (NN) | sem nova modelagem; matrizes de confusão derivam de modelos já avaliados | ✅ |
| IV. Modelagem e Avaliação | matriz de confusão por modelo como figura, além das métricas | ✅ |
| V. Visualização e Documentação | figuras salvas como PNG; README incluído no pacote | ✅ |
| VI. Containerização | todas as etapas (amostragem, figuras, empacotamento, testes) rodam no container | ✅ |
| VII. TDD (NN) | testes primeiro (red) para amostragem, figuras e empacotamento | ✅ |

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
├── sampled/
│   └── hotel_bookings_amostra.csv  # amostra reprodutível (entra no zip)
outputs/
├── figures/
│   ├── *.png                    # 6 figuras AED (existentes)
│   └── matriz_confusao_*.png    # 2 NOVAS (Decision Tree + Random Forest)
└── model/metrics.json           # métricas (existente)
scripts/
└── package_zip.py               # empacotamento da entrega (NOVO)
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
    └── test_pipeline.py         # + assert matrizes/amostra/zip (estendido)
run_analysis.py                  # entrypoint CLI existente (+ stage que regenera figuras)
challenge_ia_wagner_sousa.zip    # artefato de entrega (gerado, gitignored)
```

**Structure Decision**: projeto único aditivo — novas responsabilidades em
módulos dedicados testáveis (`sample.py`, `scripts/package_zip.py`),
figuras da matriz de confusão em `visualize.py` (padrão já existente),
sem alterar o pipeline existente. Zip e amostra gitignored.

## Phase 0 Output

Ver `research.md` — decisões E1–E6 (amostragem estratificada, armazenamento da
amostra, figura da matriz de confusão, empacotamento via stdlib, validação de
tamanho/integridade, integração com pipeline). Nenhuma marca de
[NEEDS CLARIFICATION] permanece.

## Phase 1 Output

- `data-model.md` — entidades Amostra de Reservas, Matriz de Confusão e
  Pacote de Entrega; regras de validação
- `contracts/` — **NÃO aplicável**: script interno de empacotamento e
  pipeline interno, sem interface externa (pulado por regra do comando)
- `quickstart.md` — cenários de validação executáveis

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

Nenhuma violação. Tabela vazia intencionalmente.