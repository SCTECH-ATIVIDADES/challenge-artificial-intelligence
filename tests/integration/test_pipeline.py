import pandas as pd

from booking import data, eda, features, model, visualize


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