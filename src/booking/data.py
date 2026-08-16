"""Tratamento de dados: importação, nulos, duplicados, tipos e outliers.

Funções puras DataFrame-in/DataFrame-out (research.md D1) para facilitar
testes unitários (TDD — constituição VII).
"""

import csv
import io
from pathlib import Path

import numpy as np
import pandas as pd

from booking import config

COLUNAS_INT = [
    "is_canceled", "lead_time", "arrival_date_year", "arrival_date_week_number",
    "arrival_date_day_of_month", "stays_in_weekend_nights", "stays_in_week_nights",
    "adults", "children", "babies", "is_repeated_guest", "previous_cancellations",
    "previous_bookings_not_canceled", "booking_changes", "agent", "company",
    "days_in_waiting_list", "required_car_parking_spaces", "total_of_special_requests",
]

COLUNAS_CATEGORICAS = [
    "hotel", "meal", "country", "market_segment", "distribution_channel",
    "reserved_room_type", "assigned_room_type", "deposit_type", "customer_type",
    "reservation_status",
]


def load_csv(path=config.DATA_RAW):
    """Carrega o CSV e valida existência/integridade com erro claro."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Arquivo de dados não encontrado: {path}. "
            "Verifique data/raw/hotel_bookings.csv (Kaggle — Hotel Booking Demand)."
        )

    _validate_csv_integrity(path)

    try:
        return pd.read_csv(path)
    except (pd.errors.ParserError, pd.errors.EmptyDataError, ValueError) as exc:
        raise ValueError(
            f"Arquivo corrompido ou inválido: {path} ({exc})"
        ) from exc


def _validate_csv_integrity(path):
    """Valida que todas as linhas têm o mesmo número de colunas do cabeçalho."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration as exc:
            raise ValueError(f"Arquivo vazio ou inválido: {path}") from exc
        n_cols = len(header)
        for i, row in enumerate(reader, start=2):
            if len(row) != n_cols:
                raise ValueError(
                    f"Arquivo corrompido ou inválido: {path} "
                    f"(linha {i} com {len(row)} colunas; esperado {n_cols})"
                )


def inspect_structure(df):
    """Inspeciona a estrutura inicial (colunas, tipos, dimensões)."""
    return {
        "shape": df.shape,
        "colunas": list(df.columns),
        "tipos": {c: str(t) for c, t in df.dtypes.items()},
    }


def treat_nulls(df):
    """Trata nulos de forma explícita por coluna (decisões documentadas).

    - children  → 0 (maioria dos nulos = ausência de crianças)
    - country   → "Unknown" (país desconhecido)
    - agent     → 0 (reserva sem agência)
    - company   → 0 (reserva sem empresa)
    """
    df = df.copy()
    nulos_antes = int(df.isna().sum().sum())

    if "children" in df.columns:
        df["children"] = df["children"].fillna(0)
    if "country" in df.columns:
        df["country"] = df["country"].fillna("Unknown")
    if "agent" in df.columns:
        df["agent"] = df["agent"].fillna(0)
    if "company" in df.columns:
        df["company"] = df["company"].fillna(0)

    df._nulos_tratados = nulos_antes
    return df


def drop_duplicates(df):
    """Remove linhas totalmente duplicadas; retorna (df, quantidade removida)."""
    antes = len(df)
    df = df.drop_duplicates(keep="first")
    return df, antes - len(df)


def convert_types(df):
    """Padroniza tipos: ints, categóricas e mês numérico (ordem temporal)."""
    df = df.copy()

    for col in COLUNAS_INT:
        if col in df.columns:
            df[col] = (
                pd.to_numeric(df[col], errors="coerce")
                .fillna(0)
                .astype("int64")
            )

    for col in COLUNAS_CATEGORICAS:
        if col in df.columns:
            df[col] = df[col].astype("category")

    if "arrival_date_month" in df.columns:
        df["arrival_date_month_num"] = (
            df["arrival_date_month"].astype(str).map(
                {m: i + 1 for i, m in enumerate(config.MONTHS)}
            )
        )

    return df


def treat_outliers(df, report=False):
    """Identifica e trata outliers de adr/lead_time (IQR).

    Decisões (research.md D3):
    - adr <= 0: valor inválido → linha removida (registrada).
    - adr/lead_time extremos (IQR): mantidos no dataset (não excluídos
      silenciosamente), quantidade registrada no relatório.
    """
    df = df.copy()

    adr_invalid = 0
    if "adr" in df.columns:
        adr_invalid = int((df["adr"] <= 0).sum())
        df = df[df["adr"] > 0]

    outliers = {}
    for col in ("adr", "lead_time"):
        if col in df.columns:
            q1 = df[col].quantile(0.25)
            q3 = df[col].quantile(0.75)
            iqr = q3 - q1
            upper = q3 + 1.5 * iqr
            outliers[col] = int((df[col] > upper).sum())

    result = df.reset_index(drop=True)
    if report:
        return result, {
            "adr_invalid_removed": adr_invalid,
            "outliers_iqr_mantidos": outliers,
        }
    return result


def clean(df, output_path=config.DATA_PROCESSED):
    """Pipeline de limpeza ponta a ponta; salva CSV processado e relatório."""
    df = treat_nulls(df)
    nulos_tratados = getattr(df, "_nulos_tratados", 0)

    df, n_dups = drop_duplicates(df)

    df = convert_types(df)

    df, outlier_report = treat_outliers(df, report=True)

    report = {
        "nulos_tratados": nulos_tratados,
        "duplicados_removidos": n_dups,
        "linhas_finais": len(df),
        "adr_invalid_removed": outlier_report["adr_invalid_removed"],
        "outliers_iqr_mantidos": outlier_report["outliers_iqr_mantidos"],
    }

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)

    report_path = output_path.with_name(output_path.stem + "_relatorio.json")
    report_path.write_text(
        __import__("json").dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    return report