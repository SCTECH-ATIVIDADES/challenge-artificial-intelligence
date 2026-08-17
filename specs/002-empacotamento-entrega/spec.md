# Feature Specification: Matrizes de Confusão, Amostragem e Empacotamento da Entrega

**Feature Branch**: `002-empacotamento-entrega`

**Created**: 2026-08-16

**Status**: Draft

**Input**: Plano de implementação do usuário — (1) gerar figura da matriz de
confusão para cada modelo, (2) amostrar o dataset para entrega preservando
proporções do alvo, (3) script de empacotamento que gera o `.zip` de entrega,
(4) verificação final (testes + pipeline completos no container).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Figura da Matriz de Confusão por Modelo (Priority: P1)

O usuário visualiza, em formato de figura, a matriz de confusão de cada modelo
treinado (Árvore de Decisão e Random Forest) para interpretar os erros de
classificação além das métricas numéricas.

**Why this priority**: Complementa a avaliação obrigatória do desafio
(acurácia, matriz de confusão e relatório de classificação); a matriz de
confusão é exigida como métrica e ganha valor de apresentação como figura.

**Independent Test**: Rodar o pipeline de modelagem → duas figuras
`matriz_confusao_*.png` (uma por modelo) geradas no diretório de
visualizações; uma por modelo com rótulos legíveis.

**Acceptance Scenarios**:

1. **Given** modelo treinado e avaliado, **When** figura da matriz de confusão
   é gerada, **Then** existe uma figura PNG por modelo (Árvore de Decisão e
   Random Forest) no diretório de visualizações
2. **Given** figuras geradas, **When** pipeline completo é executado, **Then**
   as matrizes de confusão são regeneradas junto com as demais visualizações e
   o arquivo de métricas

---

### User Story 2 - Amostra Reproduzível do Dataset (Priority: P2)

O usuário obtém uma amostra do dataset original que (a) cabe no pacote de
entrega, (b) é reprodutível (seed fixa) e (c) preserva a distribuição do alvo
`is_canceled`, para que o modelo permaneça representativo do fenômeno real.

**Why this priority**: Habilita o empacotamento seguro dentro do limite de
20 MB sem distorcer a representatividade dos dados; simplificação
explicitamente autorizada pelo desafio.

**Independent Test**: Executar a amostragem → arquivo CSV amostrado com
40–50 mil linhas (~5–7 MB), proporção de `is_canceled` preservada
(≈37%), e resultado idêntico ao repetir a execução (seed fixa).

**Acceptance Scenarios**:

1. **Given** dataset original de 119.390 reservas, **When** amostragem é
   executada com seed fixa, **Then** gera arquivo com 40–50 mil linhas
   preservando a proporção de `is_canceled`
2. **Given** amostra gerada, **When** amostragem é repetida, **Then** o
   resultado é idêntico (reprodutível)
3. **Given** dataset original íntegro, **When** amostra é criada, **Then** o
   arquivo original permanece intacto no repositório e apenas a amostra entra
   no pacote

---

### User Story 3 - Empacotamento da Entrega (Priority: P3)

O usuário gera, com um único comando, o arquivo `.zip` de entrega do desafio,
completo e validado, contendo código, dataset amostrado, visualizações,
métricas e documentação.

**Why this priority**: Entrega final do desafio; depende da amostra (US2) e
das figuras (US1) para montar um pacote completo dentro do limite de 20 MB.

**Independent Test**: Executar script de empacotamento → arquivo único
`challenge_ia_wagner_sousa.zip` gerado, validado automaticamente (≤ 20 MB e
integrável, via `unzip -t`), contendo todos os artefatos exigidos.

**Acceptance Scenarios**:

1. **Given** artefatos completos (código, amostra CSV, 8 figuras, métricas,
   documentação), **When** empacotamento é executado, **Then** gera
   `challenge_ia_wagner_sousa.zip` com todos esses itens dentro
2. **Given** zip gerado, **When** validação automática é executada, **Then**
   o arquivo passa em verificação de integridade (`unzip -t`) e o tamanho é
   ≤ 20 MB
3. **Given** pacote inválido (ex.: excede 20 MB), **When** validação é
   executada, **Then** falha de forma clara, orientando ajuste da amostra

---

### Edge Cases

- Pacote compactado excede 20 MB → validação falha de forma clara; amostra
  pode ser reduzida (dev), com a remoção registrada (autorizado pelo desafio)
- `unzip -t` reporta arquivo corrompido → empacotamento falha e orienta a
  correção antes da entrega
- Artefatos ausentes (figuras, `metrics.json`, README, amostra) → script de
  empacotamento falha de forma clara, listando o que falta
- Amostragem sem seed fixa → quebra reprodutibilidade; seed MUST ser fixa e
  registrada
- Mudança na proporção de `is_canceled` na amostra → validação deve garantir
  preservação da distribuição do alvo

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: O projeto MUST gerar uma figura (heatmap) da matriz de confusão
  para cada modelo de classificação treinado (Árvore de Decisão e Random
  Forest)
- **FR-002**: As figuras MUST ser salvas como arquivos PNG no diretório de
  visualizações, com nome distinto por modelo
- **FR-003**: O projeto MUST gerar uma amostra reprodutível do dataset com
  seed fixa, contendo 40–50 mil registros (~5–7 MB), preservando a proporção
  de `is_canceled`
- **FR-004**: O dataset completo MUST permanecer no repositório; apenas a
  amostra entra no pacote de entrega
- **FR-005**: O projeto MUST gerar um arquivo único de entrega
  (`challenge_ia_wagner_sousa.zip`) via script de empacotamento
- **FR-006**: O pacote MUST conter: código (`run_analysis.py` + pacote
  `src/booking/`), dataset CSV amostrado, visualizações (6 AED + 2 matrizes
  de confusão), `metrics.json`, `README.md` e `challenge.md` como referência
- **FR-007**: O pacote MUST ser validado automaticamente: tamanho ≤ 20 MB e
  integridade verificável (`unzip -t`)
- **FR-008**: O pipeline MUST regenerar todas as figuras (incluindo matrizes
  de confusão) e o `metrics.json` de ponta a ponta, sem falhas críticas

### Key Entities *(include if feature involves data)*

- **Amostra de Reservas**: subconjunto reprodutível do dataset de reservas
  (40–50 mil registros) que preserva a distribuição do alvo `is_canceled`;
  usada no pacote de entrega
- **Matriz de Confusão**: figura gerada por modelo, usada para interpretar
  erros de classificação; acompanha `metrics.json`
- **Pacote de Entrega**: arquivo único compactado com todos os artefatos do
  desafio, dentro do limite de 20 MB

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 8 figuras PNG no pacote (6 da AED + 2 matrizes de confusão),
  todas legíveis e regeneráveis
- **SC-002**: Amostra com 40–50 mil registros e proporção de `is_canceled`
  preservada (desvio ≤ 1 ponto percentual vs dataset original)
- **SC-003**: Pacote de entrega único com tamanho ≤ 20 MB e integridade
  validada (`unzip -t` sem erros)
- **SC-004**: Suíte de testes 100% verde no container e pipeline completo
  (`--stage full`) executando do zero ao entregável sem falhas críticas

## Assumptions

- **REVERSÃO DE CLARIFICAÇÃO ANTERIOR**: o feature 001 (FR-011/SC-001)
  registrava que o empacotamento `.zip` era responsabilidade do dev; esta
  especificação, por instrução explícita e posterior do usuário, passa a
  gerar o `.zip` no próprio projeto — a instrução mais recente prevalece
- Amostra padrão de 40 mil linhas (~5–6 MB) é suficiente e segura para o
  limite de 20 MB (escolha explícita do usuário); dataset completo pode ser
  usado se preferir correr o risco de estourar o limite
- Nome do arquivo de entrega fixo: `challenge_ia_wagner_sousa.zip`
- Tamanho relevante para o limite é o tamanho do arquivo compactado
  (descomprimido dentro do zip)
- Ambiente de execução continua sendo o container Docker (constituição VI);
  todas as validações rodam dentro do container
- TDD continua obrigatório (constituição VII): testes escritos antes das
  implementações
- Python 3.13 + bibliotecas já presentes no projeto (pandas, seaborn,
  matplotlib, scikit-learn, pytest)