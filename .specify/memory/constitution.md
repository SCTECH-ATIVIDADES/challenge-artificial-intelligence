<!--
SYNC IMPACT REPORT — 2026-08-16
- Version: 1.1.0 → 1.2.0 (MINOR — new principle + expanded guidance)
- Modified principles: none renamed
- Added sections: Core Principle VII (Test-Driven Development); gate de
  testes no "Fluxo de Desenvolvimento"
- Removed sections: none
- Templates: plan-template.md ✅ aligned (Constitution Check gate generic);
  spec-template.md ✅; tasks-template.md ✅ (já prevê testes antes da
  implementação); checklist-template.md ✅
- Deferred items: none
- TODOs: none
-->

# Hotel Booking Demand Challenge Constitution

## Core Principles

### I. Reproducibilidade
O fluxo completo — importação dos dados, limpeza, AED, modelagem e avaliação —
deve ser executável de ponta a ponta a partir de um único notebook ou script
Python. Seeds aleatórias (`random_state`) MUST ser fixadas para divisão
treino/teste e treinamento do modelo. Versões de Python e das bibliotecas
usadas SHOULD ser registradas (`requirements.txt` ou equivalente). O dataset
original MUST permanecer disponível dentro do projeto (ou seu caminho de
origem registrado), sem download implícito em tempo de execução.

### II. Higiene de Dados (NON-NEGOTIABLE)
Valores nulos, duplicados, tipos de variáveis e outliers MUST ser verificados
e tratados explicitamente antes de qualquer análise ou modelagem. Nenhum
tratamento pode ser silencioso: toda decisão de imputação, remoção ou conversão
MUST ser justificada e documentada. A conversão entre variáveis categóricas e
numéricas SHOULD ser explícita (encoding) e registrada. Dados tratados MUST
ser reproduzíveis a partir dos dados brutos (nunca editar o arquivo original).

### III. AED Antes da Modelagem (NON-NEGOTIABLE)
Nenhum modelo MUST ser treinado antes da conclusão da análise exploratória.
A AED MUST incluir: aplicação de filtros, ordenações e agrupamentos
(`groupby`), análise das variáveis relevantes e investigação de relações entre
variáveis (ex.: lead time vs cancelamento, sazonalidade, tarifa diária, país
de origem, tendência temporal). A variável-alvo `is_canceled` MUST ser
analisada (distribuição de reservas e cancelamentos por tipo de hotel).
Insights obtidos na AED MUST ser documentados e orientar o feature engineering.

### IV. Padrão de Modelagem e Avaliação
A variável-alvo MUST ser `is_canceled`. O projeto MUST criar variáveis
derivadas (feature engineering), separar os dados em treino e teste e treinar
um modelo de classificação (ex.: Árvore de Decisão, Random Forest). A
avaliação MUST incluir acurácia, matriz de confusão e relatório de
classificação com precisão, recall e F1-score. Resultados do modelo MUST ser
interpretados, não apenas reportados numericamente.

### V. Visualização e Documentação
Gráficos MUST ser gerados para apoiar a interpretação dos dados e salvos como
arquivos de saída (imagens/relatórios). A documentação MUST conter:
identificação do projeto e autor, descrição das etapas de desenvolvimento,
principais decisões de tratamento dos dados, principais insights da AED e
breve análise dos resultados do modelo. Para pontuação máxima no critério de
documentação, o texto MUST ultrapassar 800 caracteres.

### VI. Containerização (Docker)
O desenvolvimento e o deploy MUST ocorrer via Docker. O ambiente de
desenvolvimento MUST ser reproduzível a partir de um `Dockerfile` (imagem
base Python com versão fixada) e `docker-compose.yml`, com dependências
declaradas explicitamente (`requirements.txt`, `uv.lock` ou equivalente).
Todo comando de análise, treino e avaliação MUST executar dentro do
container, garantindo paridade entre desenvolvimento e produção. O deploy
MUST usar a mesma imagem container, sem diferenças de ambiente entre
desenvolvimento e produção.

### VII. Test-Driven Development (TDD) (NON-NEGOTIABLE)
Todo comportamento implementável MUST seguir TDD: escrever o teste primeiro,
confirmar que falha (red), implementar o mínimo para passar (green) e então
refatorar (refactor). O ciclo Red-Green-Refactor MUST ser estrito — nenhuma
implementação sem teste prévio escrito e reprovado. Testes MUST cobrir as
funções de tratamento de dados, feature engineering e avaliação do modelo
(ex.: `pytest`), e MUST rodar e passar dentro do container Docker antes de
qualquer merge ou deploy. Funcionalidade sem teste MUST ser considerada
incompleta.

## Requisitos de Entrega e Avaliação

A entrega MUST ser um único arquivo compactado (.zip ou .rar) com no máximo
20 MB, contendo: código-fonte (notebook ou script em Python), dataset em CSV,
visualizações geradas e arquivo de documentação (.md, .txt, .doc, .docx ou
.pdf). Caso o pacote exceda 20 MB, o dataset MAY ser simplificado com remoção
de registros, desde que a remoção seja registrada. Submissão corrompida,
inexecutável ou fora do escopo do desafio recebe nota 0, sem aplicação dos
demais critérios.

Os pesos da avaliação são: Documentação 30%, Linguagens e arquivos utilizados
30%, Desenvolvimento e codificação 40%. O critério de codificação avalia:
importação e tratamento dos dados, AED, visualizações, modelagem preditiva,
geração de insights e boas práticas gerais (código organizado, estrutura
clara, ausência de erros de execução).

## Fluxo de Desenvolvimento e Gate de Qualidade

As etapas MUST ser seguidas na ordem: importação e compreensão dos dados →
tratamento e preparação → análise exploratória com visualizações → feature
engineering → modelagem preditiva → avaliação → documentação. O código MUST
executar sem falhas críticas do início ao fim. Boas práticas: código
organizado e legível, nomes claros de variáveis e funções, comentários em
PT-BR quando presentes. Versionamento no GitHub MAY ser utilizado, desde que
o pacote entregue contenha todos os arquivos necessários para avaliação.

O fluxo de desenvolvimento MUST ser executado dentro do container Docker
(`docker compose up` ou equivalente), e o pipeline de análise/treino MUST
rodar integralmente no container antes de ser considerado concluído. O deploy
MUST ser feito a partir da imagem Docker construída pelo `Dockerfile`, e a
execução de produção MUST usar exatamente essa imagem, sem configuração de
ambiente divergente.

Gate de qualidade: a suíte de testes (`pytest` ou equivalente) MUST ser
executada dentro do container e MUST estar 100% verde antes de qualquer
commit, merge ou deploy. Testes escritos antes da implementação (TDD) são
pré-requisito para cada etapa do fluxo.

## Governance

Esta constituição prevalece sobre todas as outras práticas de desenvolvimento
no projeto. Emendas MUST ser documentadas, aprovadas e acompanhadas de plano
de migração, respeitando o versionamento semântico: MAJOR para redefinição ou
remoção de princípios, MINOR para adição ou expansão material de orientação,
PATCH para esclarecimentos e correções de redação. Todo PR, revisão e gate de
verificação MUST checar conformidade com os princípios desta constituição;
violações de princípios MUST (NON-NEGOTIABLE) são críticas e bloqueiam merge,
exigindo correção do artefato — não diluição do princípio. Mudanças nos
princípios ocorrem apenas via atualização explícita desta constituição, fora
dos fluxos de especificação e verificação.

**Version**: 1.2.0 | **Ratified**: 2026-08-16 | **Last Amended**: 2026-08-16