"""Visualizações da AED — gera figuras PNG em outputs/figures."""

from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from booking import eda

matplotlib.use("Agg")


def _figura(ax, titulo: str) -> None:
    ax.set_title(titulo)
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=45)
    fig = ax.get_figure()
    fig.tight_layout()


def _salvar(fig, nome: str, figuras_dir: Path) -> Path:
    figuras_dir.mkdir(parents=True, exist_ok=True)
    caminho = figuras_dir / nome
    fig.savefig(caminho, bbox_inches="tight")
    plt.close(fig)
    return caminho


def cancelamento_por_hotel(df: pd.DataFrame, figuras_dir: Path) -> Path:
    """Taxa de cancelamento por tipo de hotel."""
    res = eda.taxa_cancelamento_por_hotel(df)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=res, x="hotel", y="taxa_cancelamento", ax=ax)
    _figura(ax, "Taxa de cancelamento por tipo de hotel")
    return _salvar(fig, "cancelamento_por_hotel.png", figuras_dir)


def lead_time_vs_cancelamento(df: pd.DataFrame, figuras_dir: Path) -> Path:
    """Lead time médio por status de cancelamento."""
    res = eda.lead_time_vs_cancelamento(df)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=res, x="is_canceled", y="lead_time_medio", ax=ax)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Não cancelado", "Cancelado"])
    _figura(ax, "Lead time médio por status de cancelamento")
    return _salvar(fig, "lead_time_vs_cancelamento.png", figuras_dir)


def sazonalidade(df: pd.DataFrame, figuras_dir: Path) -> Path:
    """Taxa de cancelamento e ADR por mês de chegada."""
    res = eda.sazonalidade(df)
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.lineplot(data=res, x="arrival_date_month_num", y="taxa_cancelamento", marker="o", ax=ax, label="Taxa de cancelamento")
    ax2 = ax.twinx()
    sns.lineplot(data=res, x="arrival_date_month_num", y="adr_medio", marker="s", ax=ax2, color="tab:orange", label="ADR médio")
    _figura(ax, "Sazonalidade: cancelamento e ADR por mês")
    return _salvar(fig, "sazonalidade.png", figuras_dir)


def adr_por_hotel(df: pd.DataFrame, figuras_dir: Path) -> Path:
    """Distribuição da tarifa diária (ADR) por tipo de hotel."""
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.boxplot(data=df, x="hotel", y="adr", ax=ax)
    _figura(ax, "Tarifa diária média (ADR) por tipo de hotel")
    return _salvar(fig, "adr_por_hotel.png", figuras_dir)


def pais_origem(df: pd.DataFrame, figuras_dir: Path) -> Path:
    """Top países de origem por volume de reservas."""
    res = eda.pais_origem(df, top_n=10)
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.barplot(data=res, x="country", y="reservas", ax=ax)
    _figura(ax, "Top países de origem das reservas")
    return _salvar(fig, "pais_origem.png", figuras_dir)


def tendencia_temporal(df: pd.DataFrame, figuras_dir: Path) -> Path:
    """Reservas e cancelamentos ao longo do tempo (ano-mês)."""
    res = eda.tendencia_temporal(df)
    res["periodo"] = res["ano"].astype(str) + "-" + res["mes"].astype(str).str.zfill(2)
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.lineplot(data=res, x="periodo", y="reservas", marker="o", ax=ax, label="Reservas")
    sns.lineplot(data=res, x="periodo", y="cancelamentos", marker="s", ax=ax, label="Cancelamentos")
    _figura(ax, "Reservas e cancelamentos ao longo do tempo")
    return _salvar(fig, "tendencia_temporal.png", figuras_dir)


def gerar_figuras(df: pd.DataFrame, figuras_dir: Path) -> list:
    """Gera todas as figuras da AED e retorna os caminhos salvos."""
    return [
        cancelamento_por_hotel(df, figuras_dir),
        lead_time_vs_cancelamento(df, figuras_dir),
        sazonalidade(df, figuras_dir),
        adr_por_hotel(df, figuras_dir),
        pais_origem(df, figuras_dir),
        tendencia_temporal(df, figuras_dir),
    ]


def matriz_confusao(cm, nome_modelo: str, figuras_dir: Path) -> Path:
    """Heatmap da matriz de confusão por modelo, salvo como PNG (feature 002)."""
    import numpy as np

    fig, ax = plt.subplots(figsize=(5, 4))
    sns.heatmap(
        np.array(cm),
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Não cancelado", "Cancelado"],
        yticklabels=["Não cancelado", "Cancelado"],
        cbar=False,
        ax=ax,
    )
    _figura(ax, f"Matriz de confusão — {nome_modelo}")
    ax.set_xlabel("Previsto")
    ax.set_ylabel("Real")
    return _salvar(fig, f"matriz_confusao_{nome_modelo}.png", figuras_dir)