"""Amostragem estratificada e reprodutível do dataset tratado (feature 002, US2)."""

import numpy as np
import pandas as pd

from booking import config


def amostrar(df: pd.DataFrame, n: int = 40000, seed: int = config.SEED):
    """Amostra estratificada por `is_canceled` preservando a proporção do alvo.

    `n` deve ficar no range 40–50 mil registros definido no spec. A amostragem
    usa `random_state` fixo (constituição I) e o dataset de entrada nunca é
    alterado (constituição II). Retorna ``(amostra, desvio_pp)``, em que
    ``desvio_pp`` é o desvio da proporção de cancelamento em pontos
    percentuais.
    """
    total = len(df)
    if n >= total:
        raise ValueError(
            f"n ({n}) deve ser menor que o total de registros ({total})"
        )

    alvo = df["is_canceled"].astype(int)
    proporcao = alvo.value_counts(normalize=True)

    partes = []
    for classe, frac in proporcao.items():
        n_classe = int(round(frac * n))
        grupo = df[alvo == classe]
        partes.append(grupo.sample(n=n_classe, random_state=seed))

    amostra = (
        pd.concat(partes).sample(frac=1, random_state=seed).reset_index(drop=True)
    )

    if len(amostra) != n:
        faltam = n - len(amostra)
        if faltam > 0:
            extras = df.sample(n=faltam, random_state=seed)
            amostra = (
                pd.concat([amostra, extras]).sample(frac=1, random_state=seed).reset_index(drop=True)
            )
        else:
            amostra = amostra.head(n)

    desvio_pp = abs(amostra["is_canceled"].mean() - alvo.mean()) * 100
    return amostra, desvio_pp