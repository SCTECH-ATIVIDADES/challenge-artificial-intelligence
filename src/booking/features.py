"""Feature engineering — variáveis derivadas e encoding para modelagem."""

import pandas as pd

COLUNAS_EXCLUIDAS = ["reservation_status", "reservation_status_date", "is_canceled"]

COLUNAS_DROP = ["arrival_date_month"]  # representado por arrival_date_month_num

COLUNAS_ONEHOT = [
    "hotel",
    "meal",
    "market_segment",
    "distribution_channel",
    "reserved_room_type",
    "assigned_room_type",
    "deposit_type",
    "customer_type",
]


def _encoding_country(df: pd.DataFrame) -> pd.DataFrame:
    """País de origem (alta cardinalidade) via encoding de frequência."""
    res = df.copy()
    freq = res["country"].value_counts(normalize=True)
    res["country_freq"] = res["country"].map(freq).fillna(0.0)
    res = res.drop(columns=["country"])
    return res


def criar_features(df: pd.DataFrame):
    """Constrói matriz de features X e alvo y, sem leakage.

    Regras (research D6): OneHot para categóricas de baixa cardinalidade,
    frequência para `country`; `reservation_status*` excluídos (leakage D4);
    `total_noites` derivado de estadia.
    """
    X = df.drop(columns=[c for c in COLUNAS_EXCLUIDAS if c in df.columns]).copy()
    X = X.drop(columns=[c for c in COLUNAS_DROP if c in X.columns])

    X["total_noites"] = X["stays_in_weekend_nights"] + X["stays_in_week_nights"]

    X = pd.get_dummies(
        X, columns=[c for c in COLUNAS_ONEHOT if c in X.columns], drop_first=True
    )
    X = _encoding_country(X)

    y = df["is_canceled"].astype(int)
    return X, y