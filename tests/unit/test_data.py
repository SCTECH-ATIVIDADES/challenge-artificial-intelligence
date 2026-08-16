import pandas as pd
import pytest

from booking import data
from booking import config


def test_load_csv_ok(tmp_path):
    """T011: load_csv carrega CSV com estrutura esperada."""
    df_in = pd.DataFrame({"a": [1, 2], "b": ["x", "y"]})
    path = tmp_path / "data.csv"
    df_in.to_csv(path, index=False)

    df = data.load_csv(path)

    assert list(df.columns) == ["a", "b"]
    assert df.shape == (2, 2)


def test_load_csv_missing_file():
    """T011: arquivo ausente gera erro claro e direciona correção."""
    with pytest.raises(FileNotFoundError):
        data.load_csv("/caminho/inexistente/hotel_bookings.csv")


def test_load_csv_corrupt_file(tmp_path):
    """T011: arquivo corrompido gera erro claro, sem crash genérico."""
    path = tmp_path / "corrupt.csv"
    path.write_text("hotel,is_canceled\nCity Hotel,0\nCity Hotel")  # linha truncada

    with pytest.raises(Exception, match="corrompido|Corrompido|inválido|parse|parsear"):
        data.load_csv(path)


def test_treat_nulls(sample_df):
    """T012: nulos tratados — children→0, country→Unknown, agent/company→0."""
    nulos_antes = sample_df[["children", "country", "agent", "company"]].isna().sum()
    df = data.treat_nulls(sample_df.copy())

    assert df[["children", "country", "agent", "company"]].isna().sum().sum() == 0
    assert (df["country"] == "Unknown").sum() == nulos_antes["country"]
    assert (df.loc[sample_df["children"].isna(), "children"] == 0).all()
    assert (df.loc[sample_df["agent"].isna(), "agent"] == 0).all()
    assert (df.loc[sample_df["company"].isna(), "company"] == 0).all()


def test_drop_duplicates_removes_exact(sample_df):
    """T013: linhas totalmente duplicadas são removidas."""
    df = sample_df.copy()
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True)
    df = pd.concat([df, df.iloc[[1]]], ignore_index=True)

    df_clean, n_removed = data.drop_duplicates(df)

    assert n_removed == 2
    assert df_clean.duplicated().sum() == 0


def test_convert_types(sample_df):
    """T014: tipos convertidos — ints, categorical e mês numérico."""
    df = data.convert_types(sample_df.copy())

    assert df["is_canceled"].dtype == "int64"
    assert df["lead_time"].dtype == "int64"
    assert str(df["hotel"].dtype) == "category"
    assert df["arrival_date_month_num"].dtype == "int64"
    assert df["arrival_date_month_num"].iloc[0] == 7  # July


def test_treat_outliers_adr_invalid(sample_df):
    """T015: outliers de adr/lead_time identificados; adr<=0 inválido tratado."""
    df = data.treat_outliers(sample_df.copy())

    assert (df["adr"] > 0).all()
    assert df["lead_time"].between(0, df["lead_time"].max()).all()


def test_treat_outliers_report(sample_df):
    """T015: relatório documenta a decisão (sem exclusão silenciosa)."""
    df, report = data.treat_outliers(sample_df.copy(), report=True)

    assert "adr_invalid_removed" in report
    assert report["adr_invalid_removed"] >= 1  # adr=0.0 presente na fixture


def test_clean_end_to_end(sample_df, tmp_path):
    """T021: clean() gera CSV processado e relatório de tratamento."""
    out = tmp_path / "clean.csv"
    report = data.clean(sample_df.copy(), output_path=out)

    assert out.exists()
    assert report["nulos_tratados"] > 0
    assert "duplicados_removidos" in report
    assert "linhas_finais" in report
    df_saved = pd.read_csv(out)
    assert df_saved["children"].isna().sum() == 0