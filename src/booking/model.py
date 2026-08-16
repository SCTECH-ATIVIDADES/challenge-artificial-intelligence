"""Modelagem preditiva — divisão, treino, avaliação e relatório."""

import json
import sys

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from booking import config, features


def split_data(X, y, test_size: float = config.TEST_SIZE, random_state: int = config.SEED):
    """Divisão estratificada por `is_canceled` com seed fixa (research D5)."""
    return train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )


def treinar_modelos(X_train, y_train, presets=None):
    """Treina Árvore de Decisão e Random Forest (research D7)."""
    presets = presets or config.MODEL_PRESETS
    modelos = {
        "decision_tree": DecisionTreeClassifier(**presets["decision_tree"]),
        "random_forest": RandomForestClassifier(**presets["random_forest"]),
    }
    for modelo in modelos.values():
        modelo.fit(X_train, y_train)
    return modelos


def avaliar(modelo, X_test, y_test) -> dict:
    """Acurácia, matriz de confusão e relatório de classificação."""
    y_pred = modelo.predict(X_test)
    conf = confusion_matrix(y_test, y_pred)
    return {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "confusion_matrix": conf.tolist(),
        "classification_report": classification_report(y_test, y_pred, output_dict=True),
    }


def _interpretar(metricas: dict, nome: str) -> str:
    rep = metricas["classification_report"]
    r1 = rep["1"]
    return (
        f"  {nome}: acurácia={metricas['accuracy']:.3f}, "
        f"precisão(cancelado)={r1['precision']:.3f}, "
        f"recall(cancelado)={r1['recall']:.3f}, F1(cancelado)={r1['f1-score']:.3f}"
    )


def model_stage() -> dict:
    """T038: pipeline completo de modelagem, salvando metrics.json."""
    df = pd.read_csv(config.DATA_PROCESSED)
    X, y = features.criar_features(df)
    X_train, X_test, y_train, y_test = split_data(X, y)

    modelos = treinar_modelos(X_train, y_train)
    resultados = {}
    print("=== Resultados do modelo ===")
    for nome, modelo in modelos.items():
        metricas = avaliar(modelo, X_test, y_test)
        resultados[nome] = metricas
        print(_interpretar(metricas, nome))

    config.MODEL_DIR.mkdir(parents=True, exist_ok=True)
    with open(config.METRICS_FILE, "w", encoding="utf-8") as f:
        json.dump(resultados, f, ensure_ascii=False, indent=2)
    print("Métricas salvas em:", config.METRICS_FILE)

    melhor = max(resultados, key=lambda n: resultados[n]["accuracy"])
    print(f"Melhor modelo por acurácia: {melhor}")
    return resultados