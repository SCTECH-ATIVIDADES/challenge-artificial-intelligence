import numpy as np
import pandas as pd

from booking import data, eda, features, model, sample, visualize


def test_pipeline_ponta_a_ponta(sample_df, tmp_path):
    """T039: dados → limpeza → AED → visualizações → modelo."""
    report = data.clean(sample_df.copy(), output_path=tmp_path / "clean.csv")
    assert report["linhas_finais"] > 0

    df_limpo = pd.read_csv(tmp_path / "clean.csv")
    tabelas = eda.analisar(df_limpo)
    assert "taxa_cancelamento_por_hotel" in tabelas
    assert "tendencia_temporal" in tabelas

    figuras = visualize.gerar_figuras(df_limpo, tmp_path / "figures")
    assert len(figuras) == 6

    X, y = features.criar_features(df_limpo)
    assert X.shape[0] == y.shape[0]

    X_train, X_test, y_train, y_test = model.split_data(X, y)
    modelos = model.treinar_modelos(X_train, y_train)
    for nome, modelo in modelos.items():
        metricas = model.avaliar(modelo, X_test, y_test)
        assert "accuracy" in metricas
        assert "confusion_matrix" in metricas
        assert "classification_report" in metricas


def test_pipeline_gera_matrizes_e_amostra(sample_df, tmp_path):
    """T015: pipeline gera figuras das matrizes; amostra preserva proporção."""
    report = data.clean(sample_df.copy(), output_path=tmp_path / "clean.csv")
    df_limpo = pd.read_csv(tmp_path / "clean.csv")
    assert report["linhas_finais"] > 0

    X, y = features.criar_features(df_limpo)
    X_train, X_test, y_train, y_test = model.split_data(X, y)
    modelos = model.treinar_modelos(X_train, y_train)
    figuras_dir = tmp_path / "figures"
    for nome, modelo in modelos.items():
        metricas = model.avaliar(modelo, X_test, y_test)
        caminho = visualize.matriz_confusao(np.array(metricas["confusion_matrix"]), nome, figuras_dir)
        assert caminho.exists()
    assert len(list(figuras_dir.glob("matriz_confusao_*.png"))) == 2

    rng = np.random.default_rng(7)
    df_synth = pd.DataFrame(
        {"is_canceled": (rng.random(2000) < 0.37).astype(int), "lead_time": rng.integers(0, 500, 2000)}
    )
    amostra, desvio = sample.amostrar(df_synth, n=800, seed=42)
    assert len(amostra) == 800
    assert desvio <= 1.0