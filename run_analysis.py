"""Entrypoint CLI da análise de reservas de hotel.

Uso:
    python run_analysis.py --stage full|clean|eda|model
"""

import argparse
import sys

from booking import config, data, eda, model, visualize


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
    """T038: executa feature engineering, treino e avaliação."""
    return model.model_stage()


def full_stage():
    """T040: pipeline completa — limpeza → AED → modelagem."""
    clean_stage()
    eda_stage()
    model_stage()


STAGES = {
    "clean": clean_stage,
    "eda": eda_stage,
    "model": model_stage,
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