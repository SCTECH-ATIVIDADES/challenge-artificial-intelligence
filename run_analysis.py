"""Entrypoint CLI da análise de reservas de hotel.

Uso:
    python run_analysis.py --stage full|clean|eda|model|sample
"""

import argparse
import sys

import numpy as np

from booking import config, data, eda, model, sample, visualize


def clean_stage():
    """T021/T030: importa, limpa e salva dados processados + relatório."""
    df = data.load_csv(config.DATA_RAW)
    estrutura = data.inspect_structure(df)
    print("Estrutura inicial:", estrutura)
    report = data.clean(df, output_path=config.DATA_PROCESSED)
    print("Relatório de tratamento:", report)
    print("Dados processados salvos em:", config.DATA_PROCESSED)


def eda_stage():
    """T030: carrega dados limpos, roda AED e gera figuras."""
    if not config.DATA_PROCESSED.exists():
        clean_stage()
    df = data.load_csv(config.DATA_PROCESSED)
    tabelas = eda.analisar(df)
    for nome, tabela in tabelas.items():
        print(f"--- {nome} ---")
        print(tabela.to_string(index=False))
    figuras = visualize.gerar_figuras(df, config.FIGURES_DIR)
    print("Figuras geradas:")
    for caminho in figuras:
        print(" ", caminho)


def model_stage():
    """T008/T038: executa feature engineering, treino, avaliação e figuras das matrizes."""
    resultados = model.model_stage()
    for nome, metricas in resultados.items():
        caminho = visualize.matriz_confusao(
            np.array(metricas["confusion_matrix"]), nome, config.FIGURES_DIR
        )
        print("Matriz de confusão salva:", caminho)
    return resultados


def sample_stage():
    """T014: gera amostra estratificada reproduzível de data/processed."""
    if not config.DATA_PROCESSED.exists():
        raise FileNotFoundError(
            f"Arquivo de dados processados ausente: {config.DATA_PROCESSED}. "
            "Execute --stage clean primeiro."
        )
    df = data.load_csv(config.DATA_PROCESSED)
    amostra, desvio_pp = sample.amostrar(df)
    config.DATA_SAMPLED_DIR.mkdir(parents=True, exist_ok=True)
    amostra.to_csv(config.DATA_SAMPLED, index=False)
    print(f"Amostra salva em: {config.DATA_SAMPLED} ({len(amostra)} linhas)")
    print(f"Desvio da proporção de is_canceled vs fonte: {desvio_pp:.2f} p.p.")


def full_stage():
    """T040: pipeline completa — limpeza → AED → modelagem."""
    clean_stage()
    eda_stage()
    model_stage()


STAGES = {
    "clean": clean_stage,
    "eda": eda_stage,
    "model": model_stage,
    "sample": sample_stage,
    "full": full_stage,
}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Pipeline de análise de reservas de hotel")
    parser.add_argument(
        "--stage",
        choices=list(STAGES),
        default="full",
        help="Estágio a executar (default: full)",
    )
    args = parser.parse_args(argv)
    STAGES[args.stage]()


if __name__ == "__main__":
    sys.exit(main())