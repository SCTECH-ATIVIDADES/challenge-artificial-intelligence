---

description: "Task list for Hotel Booking Demand analysis and modeling"

---

# Tasks: Análise e Modelagem de Reservas de Hotel

**Input**: Design documents from `/specs/001-hotel-booking-analysis/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: TDD obrigatório pela constituição (Princípio VII) — testes escritos PRIMEIRO, confirmar falha (red), depois implementar (green).

**Organization**: Tasks grouped by user story (US1 import/preparação, US2 AED+visualizações, US3 modelagem). TDD: testes de cada história antes da implementação.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: US1, US2, US3
- Include exact file paths in descriptions

## Path Conventions

- Single project: `src/`, `tests/`, `data/`, `outputs/` at repository root
- Package: `src/booking/`; testes: `tests/unit/`, `tests/integration/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Inicialização do projeto Python + container Docker

- [X] T001 Create project structure: `src/booking/`, `tests/unit/`, `tests/integration/`, `data/raw/`, `data/processed/`, `outputs/figures/`, `outputs/model/`
- [X] T002 [P] Create `pyproject.toml` with deps (pandas, numpy, matplotlib, seaborn, scikit-learn, pytest) and uv config
- [X] T003 [P] Create `requirements.txt` derivado do `uv.lock` (lock compatível com pyproject.toml)
- [X] T004 [P] Create `Dockerfile` with dev stage (uv, pytest) e stage de deploy baseado em `python:3.13-trixie`
- [X] T005 [P] Create `docker-compose.yml` com serviço `app` montando o repo e executando testes/análise no container
- [X] T006 [P] Verify/update `.gitignore` (patterns Python + dados processados + saídas) e create `.dockerignore` (excluir `data/processed/`, `outputs/`, `.git/`, `__pycache__/`)
- [X] T007 Verify dataset `data/raw/hotel_bookings.csv` presente (ou registrar origem Kaggle e comando de download)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Infraestrutura que TODAS as user stories dependem

**⚠️ CRITICAL**: Nenhuma user story começa antes desta fase

- [X] T008 Create `src/booking/__init__.py` e `src/booking/config.py` com caminhos (DATA_RAW, DATA_PROCESSED, FIGURES_DIR, MODEL_DIR), seed global e hiperparâmetros
- [X] T009 Create `tests/conftest.py` com fixtures determinísticas (DataFrame pequeno de reservas baseado em colunas reais do dataset)
- [X] T010 Create `run_analysis.py` com CLI `--stage full|clean|eda|model` (stages lançam NotImplementedError até implementação — testes verificam interface)

**Checkpoint**: Fundação pronta — user stories podem iniciar em paralelo

---

## Phase 3: User Story 1 - Importação e Preparação dos Dados (Priority: P1) 🎯 MVP

**Goal**: Dataset importado, estrutura inspecionada, dados limpos (nulos, duplicados, tipos, outliers) de forma explícita e documentada

**Independent Test**: Rodar `run_analysis.py --stage clean` → `data/processed/` gerado e relatório de tratamento impresso; testes unitários de `src/booking/data.py` passam

### Tests for User Story 1 (TDD) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T011 [P] [US1] Unit test load_csv + estrutura inicial (colunas, shape, tipos) + erro claro em arquivo ausente/corrompido em `tests/unit/test_data.py`
- [X] T012 [P] [US1] Unit test tratamento de nulos (children→0, country→Unknown, agent/company→0) em `tests/unit/test_data.py`
- [X] T013 [P] [US1] Unit test remoção de duplicados exatos em `tests/unit/test_data.py`
- [X] T014 [P] [US1] Unit test conversão de tipos (ints, categorical, mapeamento `arrival_date_month` → mês numérico) em `tests/unit/test_data.py`
- [X] T015 [P] [US1] Unit test outliers de `adr`/`lead_time` (IQR) — identificação e ação (clip/remover/manter) documentada conforme research D3 em `tests/unit/test_data.py`

### Implementation for User Story 1

- [X] T016 [US1] Implement `load_csv()` com erro claro em arquivo ausente/corrompido e inspeção de estrutura em `src/booking/data.py` (depends T011)
- [X] T017 [US1] Implement tratamento de nulos em `src/booking/data.py` (depends T012)
- [X] T018 [US1] Implement remoção de duplicados em `src/booking/data.py` (depends T013)
- [X] T019 [US1] Implement conversão/padronização de tipos em `src/booking/data.py` (depends T014)
- [X] T020 [US1] Implement detecção/tratamento de outliers (IQR) em `src/booking/data.py` (depends T015)
- [X] T021 [US1] Implement `clean()` ponta a ponta salvando `data/processed/hotel_bookings_clean.csv` + relatório de tratamento (contagens de nulos/dup/outliers)

**Checkpoint**: US1 funcional e testável isoladamente

---

## Phase 4: User Story 2 - Análise Exploratória com Visualizações (Priority: P2)

**Goal**: Filtros, ordenações e agrupamentos (GroupBy); gráficos salvos; insights sobre cancelamento, lead time, sazonalidade, ADR, país e tendência temporal

**Independent Test**: Rodar `run_analysis.py --stage eda` → figuras em `outputs/figures/`; testes unitários de `src/booking/eda.py`/`visualize.py` passam

### Tests for User Story 2 (TDD) ⚠️

- [x] T022 [P] [US2] Unit test agrupamentos (cancelamento por hotel, taxa por hotel) em `tests/unit/test_eda.py`
- [x] T023 [P] [US2] Unit test lead time vs cancelamento (média/buckets) em `tests/unit/test_eda.py`
- [x] T024 [P] [US2] Unit test sazonalidade (cancelamento/ADR por mês) e país de origem (top N) em `tests/unit/test_eda.py`
- [x] T025 [P] [US2] Unit test tendência temporal (reservas/cancelamentos por mês/ano) em `tests/unit/test_eda.py`
- [x] T026 [P] [US2] Unit test que `visualize.py` gera arquivos PNG em `outputs/figures/` para cada gráfico em `tests/unit/test_eda.py`

### Implementation for User Story 2

- [x] T027 [US2] Implement filtros/ordenações/agrupamentos (GroupBy) e tabelas-resumo em `src/booking/eda.py` (depends T022–T025)
- [x] T028 [US2] Implement análises: cancelamento por hotel, lead time vs cancelamento, sazonalidade, ADR, país, tendência temporal em `src/booking/eda.py`
- [x] T029 [US2] Implement gráficos (matplotlib/seaborn) salvando PNGs nomeados em `outputs/figures/` em `src/booking/visualize.py` (depends T026)
- [x] T030 [US2] Implement `eda_stage()` conectando `data.py` → `eda.py` → `visualize.py` e imprimindo insights no console

**Checkpoint**: US1 + US2 funcionais independentemente

---

## Phase 5: User Story 3 - Modelagem Preditiva de Cancelamento (Priority: P3)

**Goal**: Feature engineering, divisão treino/teste estratificada, modelo de classificação com alvo `is_canceled`, avaliação com acurácia, matriz de confusão e relatório de classificação

**Independent Test**: Rodar `run_analysis.py --stage model` → métricas em `outputs/model/metrics.json`; testes unitários de `src/booking/features.py`/`model.py` passam

### Tests for User Story 3 (TDD) ⚠️

- [x] T031 [P] [US3] Unit test feature engineering (datas → total_noites, mes numérico; encoding categóricas; exclusão de `reservation_status*`) em `tests/unit/test_features.py`
- [x] T032 [P] [US3] Unit test divisão estratificada por `is_canceled` (proporção preservada, seed fixa) em `tests/unit/test_features.py`
- [x] T033 [P] [US3] Unit test treino Random Forest/Árvore e métricas de saída (acurácia, matriz de confusão, precisão/recall/F1) em `tests/unit/test_features.py`

### Implementation for User Story 3

- [x] T034 [US3] Implement feature engineering em `src/booking/features.py` registrando decisões de encoding (depends T031)
- [x] T035 [US3] Implement divisão treino/teste estratificada com `random_state` fixo em `src/booking/model.py` (depends T032)
- [x] T036 [US3] Implement treino de classificação (Árvore de Decisão e Random Forest) em `src/booking/model.py` (depends T033)
- [x] T037 [US3] Implement avaliação: acurácia, matriz de confusão e relatório de classificação em `src/booking/model.py`
- [x] T038 [US3] Implement `model_stage()` salvando `outputs/model/metrics.json` + interpretação dos resultados no console

---

## Phase 6: Pipeline Completo e Integração

**Purpose**: Orquestração ponta a ponta + integração no container

- [x] T039 Integration test ponta a ponta (dados → limpeza → AED → modelo) com dataset pequeno em `tests/integration/test_pipeline.py`
- [x] T040 Implement `full` stage em `run_analysis.py` encadeando clean → eda → model
- [x] T041 Verificar pipeline completa rodando no container (`docker compose exec app uv run python run_analysis.py --stage full`) e registar resultado no quickstart

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Documentação, entrega e validação final

- [x] T042 Write `README.md` com: identificação do projeto e autor, descrição das etapas, decisões de tratamento, principais insights da AED, análise dos resultados do modelo (documentação > 800 caracteres)
- [x] T043 Verify outputs: `outputs/figures/*.png` e `outputs/model/metrics.json` gerados pela pipeline completa
- [x] T044 Run full test suite no container (`uv run pytest -q`) — 100% verde
- [x] T045 Validar pacote de entrega: compactar projeto em `.zip` ≤ 20 MB contendo código, dataset `data/raw/hotel_bookings.csv`, visualizações e README (remover registros do dataset se exceder, registrando a remoção)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — começa imediatamente
- **Foundational (Phase 2)**: Depende de Setup — BLOQUEIA todas as user stories
- **US1 (Phase 3)**: Depende de Phases 1–2
- **US2 (Phase 4)**: Depende de US1 (dados limpos); independente de US3
- **US3 (Phase 5)**: Depende de US1 (dados limpos) e insumos de US2 (insights → feature engineering)
- **Integração (Phase 6)**: Depende de US1–US3
- **Polish (Phase 7)**: Depende de tudo

### User Story Dependencies

- **US1 (P1)**: pode iniciar após Foundational — sem dependência de outras stories
- **US2 (P2)**: após US1 — independente de US3
- **US3 (P3)**: após US1 — insights de US2 informam feature engineering sem bloquear início

### Within Each User Story

- Testes (TDD) MUST ser escritos e FALHAR antes da implementação
- Implementação segue na ordem dos testes de cada história

### Parallel Opportunities

- Setup (T002–T006): paralelo
- Testes de cada história marcados [P]: paralelo entre si
- US2 e US3 podem avançar em paralelo depois de US1, respeitando que US3 usa insights de US2

---

## Implementation Strategy

### MVP First (User Story 1)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: US1 (testes red → implementação green)
4. **STOP and VALIDATE**: `run_analysis.py --stage clean` + testes US1 verdes
5. Continuar para US2/US3

### Incremental Delivery

1. Setup + Foundational → fundação pronta
2. US1 → dados limpos e validados (MVP)
3. US2 → AED + visualizações + insights
4. US3 → modelo avaliado
5. Phase 6–7 → integração, documentação e pacote de entrega

---

## Notes

- TDD estrito (constituição VII): teste falha (red) antes da implementação (green)
- Todos os comandos rodam no container Docker (constituição VI)
- Seeds fixas via `config.py` (constituição I)
- Tratamento de dados explícito e documentado (constituição II)
- AED antes de modelagem (constituição III)
- Evitar: tarefas vagas, conflitos de arquivo, dependências cruzadas que quebrem independência