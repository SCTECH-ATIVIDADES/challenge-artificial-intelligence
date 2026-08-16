import pandas as pd
import pytest

from booking import eda
from booking import visualize


def test_taxa_cancelamento_por_hotel(sample_df_clean):
    """T022: agrupamento por hotel — reservas, cancelamentos e taxa."""
    res = eda.taxa_cancelamento_por_hotel(sample_df_clean)

    assert set(res["hotel"]) == {"City Hotel", "Resort Hotel"}
    city = res[res["hotel"] == "City Hotel"].iloc[0]
    assert city["reservas"] == 7
    assert city["cancelamentos"] == 2
    assert city["taxa_cancelamento"] == pytest.approx(2 / 7)


def test_lead_time_vs_cancelamento(sample_df_clean):
    """T023: lead time médio por status de cancelamento."""
    res = eda.lead_time_vs_cancelamento(sample_df_clean)

    assert set(res["is_canceled"]) == {0, 1}
    canceled = res[res["is_canceled"] == 1]["lead_time_medio"].iloc[0]
    not_canceled = res[res["is_canceled"] == 0]["lead_time_medio"].iloc[0]
    assert canceled == pytest.approx(199.0)
    assert not_canceled == pytest.approx(269.2857)


def test_sazonalidade(sample_df_clean):
    """T024: taxa de cancelamento e ADR médio por mês."""
    res = eda.sazonalidade(sample_df_clean)

    assert set(res["arrival_date_month_num"]) == {7, 8}
    julho = res[res["arrival_date_month_num"] == 7].iloc[0]
    assert julho["taxa_cancelamento"] == pytest.approx(5 / 7)
    assert julho["adr_medio"] == pytest.approx(244.357, rel=1e-3)


def test_pais_origem_top_n(sample_df_clean):
    """T024: países de origem — top N por volume."""
    res = eda.pais_origem(sample_df_clean, top_n=3)

    assert len(res) == 3
    assert res["reservas"].iloc[0] == 4  # PRT lidera com 4 reservas


def test_tendencia_temporal(sample_df_clean):
    """T025: reservas e cancelamentos por mês/ano."""
    res = eda.tendencia_temporal(sample_df_clean)

    assert list(res.columns) == ["ano", "mes", "reservas", "cancelamentos"]
    julho = res[res["mes"] == 7].iloc[0]
    assert julho["reservas"] == 7
    assert julho["cancelamentos"] == 5


def test_visualize_gera_pngs(sample_df_clean, tmp_path):
    """T026: visualize.py salva um PNG por gráfico em outputs/figures."""
    arquivos = visualize.gerar_figuras(sample_df_clean, tmp_path)

    assert len(arquivos) == 6
    for path in arquivos:
        assert path.exists()
        assert path.suffix == ".png"
        assert path.stat().st_size > 0