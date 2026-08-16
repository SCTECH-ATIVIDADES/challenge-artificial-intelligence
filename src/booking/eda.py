"""Análise exploratória de dados (AED) — funções puras DataFrame-in/out."""

import pandas as pd


def taxa_cancelamento_por_hotel(df: pd.DataFrame) -> pd.DataFrame:
    """Reservas, cancelamentos e taxa de cancelamento por tipo de hotel."""
    grupo = df.groupby("hotel", observed=True)["is_canceled"]
    res = grupo.agg(reservas="count", cancelamentos="sum").reset_index()
    res["taxa_cancelamento"] = res["cancelamentos"] / res["reservas"]
    return res.sort_values("taxa_cancelamento", ascending=False).reset_index(drop=True)


def lead_time_vs_cancelamento(df: pd.DataFrame) -> pd.DataFrame:
    """Lead time médio por status de cancelamento."""
    res = (
        df.groupby("is_canceled", observed=True)["lead_time"]
        .mean()
        .rename("lead_time_medio")
        .reset_index()
    )
    return res.sort_values("is_canceled").reset_index(drop=True)


def sazonalidade(df: pd.DataFrame) -> pd.DataFrame:
    """Taxa de cancelamento e ADR médio por mês de chegada."""
    grupo = df.groupby("arrival_date_month_num", observed=True)
    res = grupo.agg(taxa_cancelamento=("is_canceled", "mean"), adr_medio=("adr", "mean"))
    return res.reset_index().sort_values("arrival_date_month_num").reset_index(drop=True)


def pais_origem(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Países de origem por volume de reservas (top N)."""
    res = df["country"].value_counts().rename("reservas").reset_index()
    res.columns = ["country", "reservas"]
    return res.head(top_n).reset_index(drop=True)


def tendencia_temporal(df: pd.DataFrame) -> pd.DataFrame:
    """Reservas e cancelamentos por ano e mês de chegada."""
    grupo = df.groupby(["arrival_date_year", "arrival_date_month_num"], observed=True)
    res = grupo.agg(reservas=("is_canceled", "count"), cancelamentos=("is_canceled", "sum"))
    res = res.reset_index()
    res.columns = ["ano", "mes", "reservas", "cancelamentos"]
    return res.sort_values(["ano", "mes"]).reset_index(drop=True)


def analisar(df: pd.DataFrame) -> dict:
    """Executa as análises da AED e retorna as tabelas-resumo."""
    return {
        "taxa_cancelamento_por_hotel": taxa_cancelamento_por_hotel(df),
        "lead_time_vs_cancelamento": lead_time_vs_cancelamento(df),
        "sazonalidade": sazonalidade(df),
        "pais_origem": pais_origem(df),
        "tendencia_temporal": tendencia_temporal(df),
    }