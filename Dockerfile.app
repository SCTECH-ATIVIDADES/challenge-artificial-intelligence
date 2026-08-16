# Dockerfile.app — imagem de desenvolvimento e deploy da análise (constituição VI)
# Base fixada python:3.13-trixie (paridade dev/prod)

# ---------- Stage dev ----------
FROM python:3.13-trixie AS dev

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN pip install --no-cache-dir uv

WORKDIR /app

# Dependências sincronizadas em runtime via `uv sync` (volume montado mascara build)

# ---------- Stage deploy ----------
FROM dev AS deploy

COPY pyproject.toml requirements.txt ./
RUN uv sync --no-dev

COPY . .

WORKDIR /app

ENTRYPOINT ["uv", "run", "run_analysis.py"]