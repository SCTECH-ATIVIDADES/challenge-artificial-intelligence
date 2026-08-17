# Research: Matrizes de Confusão, Amostragem e Empacotamento

**Feature**: 002-empacotamento-entrega | **Date**: 2026-08-16

Todas as decisões usam stack já presente (pandas, seaborn, scikit-learn) +
stdlib Python. Nenhuma dependência externa nova — logo, nenhuma pesquisa web
necessária; decisões baseadas em padrões estabelecidos.

## Decisões

### E1 — Amostragem estratificada por `is_canceled`
- **Decision**: `amostrar(df, n=40000, seed=config.SEED)` em `src/booking/sample.py`.
  Estratificação: `df.groupby('is_canceled').sample(frac=..., random_state=seed)`
  com fração proporcional à distribuição real do alvo (~37% cancelados),
  seguida de `df.sample(n, random_state=seed)` para embaralhar e fixar o
  tamanho total. Registro do desvio da proporção na saída.
- **Rationale**: preserva a distribuição do alvo (constituição II/IV — modelo
  representativo), é determinístico com seed fixa (constituição I) e usa API
  `groupby.sample` já suportada pelo pandas.
- **Alternatives considered**: `train_test_split(stratify=y)` (treina/teste,
  não amostragem de dataset); `.sample()` sem estratificação (distorce alvo);
  amostragem aleatória simples (não garante proporção).

### E2 — Localização da amostra
- **Decision**: `data/sampled/hotel_bookings_amostra.csv`, gerada a partir de
  `data/processed/hotel_bookings_clean.csv` (dados tratados). Dataset completo
  (`data/raw/`) permanece no repositório.
- **Rationale**: a amostra deve refletir os dados que alimentam o modelo
  (tratados), e o desafio autoriza a simplificação com registro (registrada
  no relatório e no README).
- **Alternatives considered**: amostrar do raw (perderia tratamento);
  sobrescrever o raw (proibido — nunca editar arquivo original).

### E3 — Figura da matriz de confusão
- **Decision**: função `matriz_confusao(cm, nome_modelo, figuras_dir)` em
  `src/booking/visualize.py` usando `seaborn.heatmap(cm, annot=True, fmt='d')`
  com rótulos `Não cancelado`/`Cancelado`; nomes
  `matriz_confusao_decision_tree.png` e `matriz_confusao_random_forest.png`.
  `model.py` expõe a matriz de confusão já computada em `avaliar()`.
- **Rationale**: reutiliza o padrão de visualização existente (matplotlib
  Agg + seaborn), evita duplicar a computação da matriz e satisfaz FR-001/FR-002.
- **Alternatives considered**: `confusion_matrix` plotada no `model.py`
  (quebra separação visualização/modelo); matplotlib puro (heatmap manual,
  mais código que seaborn).

### E4 — Empacotamento com stdlib
- **Decision**: `scripts/package_zip.py` usando apenas `zipfile` + `pathlib`;
  CLI com `argparse`; gera `challenge_ia_wagner_sousa.zip` na raiz do projeto.
  Conteúdo: `run_analysis.py`, `src/booking/*.py`, amostra CSV, 8 PNGs,
  `outputs/model/metrics.json`, `README.md`, `challenge.md`.
- **Rationale**: host sem comando `zip`; `zipfile` é portável e testável em
  container; sem dependências novas (constituição I — deps explícitas).
- **Alternatives considered**: subprocess `zip`/`unzip` (indisponível no host,
  não portável); módulo externo `shutil.make_archive` (não oferece controle
  de seleção + validação CRC).

### E5 — Validação automática do pacote
- **Decision**: dentro de `package_zip.py`: (a) soma do tamanho descomprimido
  dos arquivos `> 20 * 1024 * 1024` → erro claro; (b) `zipfile.ZipFile.testzip()`
  (equivalente a `unzip -t`) → erro se retornar nome de arquivo corrompido.
  Artefatos ausentes → erro listando o que falta (FR-007).
- **Rationale**: o limite conta pelo tamanho descomprimido no zip (instrução
  do usuário); `testzip()` valida CRC sem depender de `unzip` externo.
- **Alternatives considered**: `unzip -t` via subprocess (não portável);
  validar só tamanho (perde checagem de integridade).

### E6 — Integração com o pipeline
- **Decision**: `model_stage()` em `run_analysis.py` passa a também gerar as
  2 figuras da matriz de confusão via `visualize.matriz_confusao()` para cada
  modelo treinado; `--stage full` regenera tudo (figuras + metrics.json +
  amostra via stage dedicado opcional). Amostragem exposta como função
  importável (`src/booking/sample.py`) e opcionalmente como stage CLI
  `--stage sample`.
- **Rationale**: regeneração do zero ao entregável (SC-004/FR-008) sem quebrar
  a interface CLI existente.
- **Alternatives considered**: script isolado para figuras (duplicaria lógica
  de treino); empacotar sem regenerar (arriscaria artefatos obsoletos).

Nenhuma marca de [NEEDS CLARIFICATION] permanece.