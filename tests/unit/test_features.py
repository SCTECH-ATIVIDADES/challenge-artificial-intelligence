import numpy as np
import pandas as pd
import pytest

from booking import features


def test_features_exclui_leakage(sample_df_clean):
    """T031: variáveis de leakage e o alvo ficam fora de X; y = is_canceled."""
    X, y = features.criar_features(sample_df_clean)

    for col in ["reservation_status", "reservation_status_date", "is_canceled"]:
        assert col not in X.columns
    assert y.equals(sample_df_clean["is_canceled"])


def test_features_derivadas(sample_df_clean):
    """T031: total_noites derivado e mês numérico presentes e numéricos."""
    X, y = features.criar_features(sample_df_clean)

    assert "total_noites" in X.columns
    assert "arrival_date_month_num" in X.columns
    assert (X["total_noites"] == sample_df_clean["stays_in_weekend_nights"]
            + sample_df_clean["stays_in_week_nights"]).all()


def test_features_sem_colunas_object(sample_df_clean):
    """T031: encoding aplicado — nenhuma coluna object/category em X."""
    X, y = features.criar_features(sample_df_clean)

    for col in X.columns:
        assert X[col].dtype.kind in "iufb", f"{col} ainda é {X[col].dtype}"
    assert "country_freq" in X.columns
    assert "country" not in X.columns


def test_split_estratificado_preserva_proporcao(sample_df_clean):
    """T032: divisão estratificada preserva a proporção de cancelamento."""
    from booking import config, model

    X, y = features.criar_features(sample_df_clean)
    X_train, X_test, y_train, y_test = model.split_data(X, y)

    prop_geral = y.mean()
    assert abs(y_train.mean() - prop_geral) < 0.2
    assert abs(y_test.mean() - prop_geral) < 0.2
    assert len(X_train) == pytest.approx(len(X) * (1 - config.TEST_SIZE), abs=2)


def test_split_deterministico(sample_df_clean):
    """T032: seed fixa → divisão reproduzível."""
    from booking import features as feat
    from booking import model

    X, y = feat.criar_features(sample_df_clean)
    splits_a = model.split_data(X, y)
    splits_b = model.split_data(X, y)

    for a, b in zip(splits_a, splits_b):
        assert list(a.index) == list(b.index)


def test_metricas_modelo(sample_df_clean):
    """T033: acurácia, matriz de confusão e relatório de classificação."""
    from booking import features as feat
    from booking import model

    X, y = feat.criar_features(sample_df_clean)
    X_train, X_test, y_train, y_test = model.split_data(X, y)
    modelos = model.treinar_modelos(X_train, y_train)

    assert set(modelos) == {"decision_tree", "random_forest"}

    for nome, modelo in modelos.items():
        metricas = model.avaliar(modelo, X_test, y_test)
        assert 0.0 <= metricas["accuracy"] <= 1.0
        conf = metricas["confusion_matrix"]
        assert len(conf) == 2 and len(conf[0]) == 2
        rep = metricas["classification_report"]
        assert "0" in rep and "1" in rep
        assert set(rep["0"]) >= {"precision", "recall", "f1-score", "support"}


def test_avaliar_expoe_confusion_matrix_int(sample_df_clean):
    """T005: avaliar() expõe confusion_matrix 2x2 com valores int (para figura)."""
    from booking import model

    X, y = features.criar_features(sample_df_clean)
    X_train, X_test, y_train, y_test = model.split_data(X, y)
    modelo = model.treinar_modelos(X_train, y_train)["random_forest"]

    metricas = model.avaliar(modelo, X_test, y_test)
    conf = metricas["confusion_matrix"]
    assert len(conf) == 2 and all(len(linha) == 2 for linha in conf)
    assert all(isinstance(v, (int, np.integer)) for linha in conf for v in linha)