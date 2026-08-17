---

description: "Task list for confusion matrix figures and reproducible dataset sampling"

---

# Tasks: Matrizes de Confusão e Amostragem do Dataset

**Input**: Design documents from `/specs/002-empacotamento-entrega/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: TDD obrigatório pela constituição (Princípio VII) — testes escritos PRIMEIRO, confirmar falha (red), depois implementar (green).

**Organization**: Tasks grouped by user story (US1 figura da matriz de confusão, US2 amostra reprodutível). TDD: testes de cada história antes da implementação. Feature é ADITIVA ao feature 001 já implementado — nenhuma infraestrutura nova.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: US1, US2
- Include exact file paths in descriptions

## Path Conventions

- Extensão do projeto existente: `src/booking/`, `tests/`, `data/`, `outputs/` na raiz
- Novos arquivos: `src/booking/sample.py`, `tests/unit/test_sample.py`, `tests/unit/test_visualize_matrix.py`

---

## Phase 1: Setup (Baseline do Feature 001)

**Purpose**: Confirmar que os pré-requisitos do feature 001 estão prontos antes de estender

- [X] T001 Verify baseline feature 001: `data/processed/hotel_bookings_clean.csv`, `outputs/figures/` (6 PNGs AED), `outputs/model/metrics.json` existem e `run_analysis.py --stage full` executa sem falhas
- [X] T002 [P] Add `data/sampled/` ao `.gitignore` (+ `challenge_ia_wagner_sousa.zip` — artefato futuro do dev, fora do escopo do projeto)

---

## Phase 2: User Story 1 - Figura da Matriz de Confusão por Modelo (Priority: P1) 🎯 MVP

**Goal**: Figura heatmap da matriz de confusão por modelo (Árvore de Decisão + Random Forest), salva como PNG com nome distinto, regenerada pelo pipeline

**Independent Test**: Rodar `run_analysis.py --stage model` → `outputs/figures/matriz_confusao_decision_tree.png` e `matriz_confusao_random_forest.png` gerados (total 8 PNGs); testes unitários de `test_visualize_matrix.py` passam

### Tests for User Story 1 (TDD) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T003 [P] [US1] Unit test `matriz_confusao(cm, nome_modelo, figuras_dir)` gera arquivo PNG em `tests/unit/test_visualize_matrix.py`
- [X] T004 [P] [US1] Unit test PNGs com nomes distintos por modelo (`matriz_confusao_decision_tree` / `matriz_confusao_random_forest`) em `tests/unit/test_visualize_matrix.py`
- [X] T005 [P] [US1] Unit test `model.avaliar()` retorna `confusion_matrix` acessível para a figura (estrutura 2x2, valores int) em `tests/unit/test_features.py`

### Implementation for User Story 1

- [X] T006 [US1] Implement `matriz_confusao(cm, nome_modelo, figuras_dir)` em `src/booking/visualize.py` — `seaborn.heatmap` annot=True fmt='d', rótulos `Não cancelado`/`Cancelado`, salva PNG (depends T003)
- [X] T007 [US1] Garantir que `avaliar()` em `src/booking/model.py` expõe a `confusion_matrix` no resultado (sem duplicar computação) (depends T005)
- [X] T008 [US1] Integrar geração das 2 figuras da matriz de confusão em `model_stage()` de `run_analysis.py` — chama `visualize.matriz_confusao()` por modelo treinado (depends T006)

**Checkpoint**: US1 funcional — `--stage model` gera 2 PNGs novos + 6 AED = 8 figuras

---

## Phase 3: User Story 2 - Amostra Reproduzível do Dataset (Priority: P2)

**Goal**: Amostra estratificada de 40–50 mil registros, seed fixa, preservando proporção de `is_canceled` (desvio ≤ 1 p.p.); dataset original intacto; amostra pronta para o dev empacotar

**Independent Test**: Rodar `--stage sample` → `data/sampled/hotel_bookings_amostra.csv` com 40.000 linhas, ~37% cancelados (±1 p.p.), byte-idêntico ao repetir; testes unitários de `test_sample.py` passam

### Tests for User Story 2 (TDD) ⚠️

- [X] T009 [P] [US2] Unit test `amostrar(df, n, seed)` retorna `n` linhas em `tests/unit/test_sample.py`
- [X] T010 [P] [US2] Unit test `amostrar()` preserva proporção de `is_canceled` (desvio ≤ 1 p.p. vs entrada) em `tests/unit/test_sample.py`
- [X] T011 [P] [US2] Unit test `amostrar()` determinístico — mesma seed → resultado byte-idêntico em `tests/unit/test_sample.py`
- [X] T012 [P] [US2] Unit test amostra vem de `data/processed/hotel_bookings_clean.csv`, dataset raw permanece intacto e fonte ausente/corrompida → erro claro em `tests/unit/test_sample.py`

### Implementation for User Story 2

- [X] T013 [US2] Implement `amostrar(df, n=40000, seed=config.SEED)` em `src/booking/sample.py` — estratificação `groupby('is_canceled').sample(frac, random_state=seed)` + shuffle determinístico; `n=40000` dentro do range 40–50 mil do spec; retorna desvio da proporção (depends T009–T011)
- [X] T014 [US2] Adicionar stage `sample` ao CLI `run_analysis.py` salvando `data/sampled/hotel_bookings_amostra.csv` a partir de `config.DATA_PROCESSED`, com erro claro se a fonte estiver ausente/corrompida (depends T013)

**Checkpoint**: US2 funcional — amostra gerada, reprodutível e com proporção preservada

---

## Phase 4: Integração e Verificação no Container

**Purpose**: Pipeline ponta a ponta regenera todos os artefatos + validação final

- [X] T015 Integration test: pipeline completo (clean → eda → model) gera matrizes de confusão; amostra gerada preserva proporção em `tests/integration/test_pipeline.py`
- [X] T016 Verificar no container: `docker compose run --rm app /bin/sh -c "uv run python run_analysis.py --stage full"` + `--stage sample` → 8 PNGs + `data/sampled/hotel_bookings_amostra.csv` gerados; registrar resultados em `specs/002-empacotamento-entrega/quickstart.md`
- [X] T017 Rodar suíte completa no container (`docker compose run --rm app`) — 100% verde (existentes + novos)

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Documentação e alinhamento com constituição

- [X] T018 Registrar simplificação da amostragem no `README.md` (remoção de registros para entrega, desvio de proporção medido, seed fixa) — constituição II
- [X] T019 Documentar no `README.md` novos comandos (`--stage sample`) e figuras de matriz de confusão geradas
- [X] T020 Verify outputs finais: `outputs/figures/` (8 PNGs: 6 AED + 2 matrizes), `data/sampled/hotel_bookings_amostra.csv`, `outputs/model/metrics.json`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — começa imediatamente
- **US1 (Phase 2)**: Depende de Setup (baseline feature 001)
- **US2 (Phase 3)**: Depende de Setup — independente de US1
- **Integração (Phase 4)**: Depende de US1 e US2
- **Polish (Phase 5)**: Depende de tudo

### User Story Dependencies

- **US1 (P1)**: após Setup — independente de US2
- **US2 (P2)**: após Setup — independente de US1

### Within Each User Story

- Testes (TDD) MUST ser escritos e FALHAR antes da implementação
- Implementação segue na ordem dos testes de cada história

### Parallel Opportunities

- Setup (T002): paralelo
- Testes de cada história marcados [P]: paralelo entre si
- US1 e US2 podem avançar em paralelo depois do Setup

---

## Implementation Strategy

### MVP First (User Story 1)

1. Complete Phase 1: Setup
2. Complete Phase 2: US1 (testes red → implementação green)
3. **STOP and VALIDATE**: `run_analysis.py --stage model` + testes US1 verdes
4. Continuar para US2 / integração

### Incremental Delivery

1. Setup → baseline confirmado
2. US1 → matrizes de confusão como figuras (MVP)
3. US2 → amostra reprodutível
4. Phase 4–5 → integração, documentação e validação final

---

## Notes

- TDD estrito (constituição VII): teste falha (red) antes da implementação (green)
- Todos os comandos rodam no container Docker (constituição VI)
- Seed fixa via `config.SEED` (constituição I)
- Amostragem preserva distribuição do alvo; dataset original intacto (constituição II)
- Empacotamento (.zip/.rar) é responsabilidade do dev — fora do escopo (spec FR-011/SC-001 feature 001)
- Evitar: tarefas vagas, conflitos de arquivo, dependências cruzadas que quebrem independência