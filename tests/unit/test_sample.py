import numpy as np
import pandas as pd
import pytest

from booking import config, data, sample


def test_amostrar_retorna_n_linhas(sample_df):
    """T009: amostrar() retorna exatamente n linhas."""
    amostra, desvio = sample.amostrar(sample_df, n=6, seed=42)
    assert len(amostra) == 6
    assert desvio >= 0


def _df_sintetico(n=2000, prop_cancelado=0.37, seed=1):
    rng = np.random.default_rng(seed)
    return pd.DataFrame(
        {
            "is_canceled": (rng.random(n) < prop_cancelado).astype(int),
            "lead_time": rng.integers(0, 500, n),
        }
    )


def test_amostrar_preserva_proporcao():
    """T010: desvio da proporção de is_canceled ≤ 1 p.p."""
    df = _df_sintetico()
    amostra, desvio = sample.amostrar(df, n=800, seed=42)
    assert abs(amostra["is_canceled"].mean() - df["is_canceled"].mean()) * 100 <= 1.0
    assert desvio <= 1.0


def test_amostrar_deterministico(sample_df):
    """T011: mesma seed → resultado byte-idêntico."""
    a, _ = sample.amostrar(sample_df, n=6, seed=42)
    b, _ = sample.amostrar(sample_df, n=6, seed=42)
    assert a.to_csv(index=False) == b.to_csv(index=False)


def test_amostra_fonte_e_erro_claro(sample_df, tmp_path):
    """T012: entrada não mutada (raw intacto); fonte ausente → erro claro."""
    original = sample_df.copy()
    sample.amostrar(sample_df, n=6, seed=42)
    assert sample_df.equals(original)

    with pytest.raises(FileNotFoundError):
        data.load_csv(tmp_path / "nao_existe.csv")

    assert config.DATA_SAMPLED.name == "hotel_bookings_amostra.csv"
    assert "sampled" in str(config.DATA_SAMPLED)