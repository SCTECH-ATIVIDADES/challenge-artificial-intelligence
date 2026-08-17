# Feature Specification: Matrizes de Confusão e Amostragem do Dataset

**Feature Branch**: `002-empacotamento-entrega`

**Created**: 2026-08-16

**Status**: Draft

**Input**: Plano de implementação do usuário — (1) gerar figura da matriz de
confusão para cada modelo, (2) amostrar o dataset para entrega preservando
proporções do alvo, (3) verificação final (testes + pipeline completos no
container). O empacotamento (.zip) é responsabilidade do dev e fica fora do
escopo do projeto.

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
   no pacote de entrega

---

### Edge Cases

- Amostragem sem seed fixa → quebra reprodutibilidade; seed MUST ser fixa e
  registrada
- Mudança na proporção de `is_canceled` na amostra → validação deve garantir
  preservação da distribuição do alvo (desvio ≤ 1 p.p.)
- Arquivo amostrado ausente ou corrompido → operação falha de forma clara e
  direciona correção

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
- **FR-004**: O dataset completo MUST permanecer no repositório; a amostra é a
  opção recomendada para o pacote de entrega (empacotado pelo dev), que também
  pode usar o dataset completo desde que respeite o limite de 20 MB
- **FR-005**: O pipeline MUST regenerar todas as figuras (incluindo matrizes
  de confusão) e o `metrics.json` de ponta a ponta, sem falhas críticas

### Key Entities *(include if feature involves data)*

- **Amostra de Reservas**: subconjunto reprodutível do dataset de reservas
  (40–50 mil registros) que preserva a distribuição do alvo `is_canceled`;
  usada no pacote de entrega
- **Matriz de Confusão**: figura gerada por modelo, usada para interpretar
  erros de classificação; acompanha `metrics.json`

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 8 figuras PNG disponíveis (6 da AED + 2 matrizes de confusão),
  todas legíveis e regeneráveis
- **SC-002**: Amostra com 40–50 mil registros e proporção de `is_canceled`
  preservada (desvio ≤ 1 ponto percentual vs dataset original)
- **SC-003**: Suíte de testes 100% verde no container e pipeline completo
  (`--stage full`) executando do zero aos artefatos finais sem falhas críticas

## Assumptions

- **Empacotamento fora do escopo**: o arquivo `.zip`/`.rar` de entrega é
  responsabilidade do dev (per clarificação do feature 001 — FR-011/SC-001);
  o projeto entrega os artefatos completos e prontos para empacotar (código,
  dataset amostrado, visualizações, métricas e documentação)
- Amostra padrão de 40 mil linhas (~5–6 MB) é suficiente e segura para o
  limite de 20 MB (escolha explícita do usuário); dataset completo pode ser
  usado se preferir correr o risco de estourar o limite
- Tamanho relevante para o limite é o tamanho do arquivo compactado
  (descomprimido dentro do zip)
- Ambiente de execução continua sendo o container Docker (constituição VI);
  todas as validações rodam dentro do container
- TDD continua obrigatório (constituição VII): testes escritos antes das
  implementações
- Python 3.13 + bibliotecas já presentes no projeto (pandas, seaborn,
  matplotlib, scikit-learn, pytest)