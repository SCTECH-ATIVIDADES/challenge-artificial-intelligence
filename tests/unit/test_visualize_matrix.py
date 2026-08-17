import numpy as np

from booking import visualize


def test_matriz_confusao_gera_png(tmp_path):
    """T003: matriz_confusao() gera arquivo PNG na pasta de figuras."""
    cm = np.array([[30, 5], [7, 20]])
    caminho = visualize.matriz_confusao(cm, "decision_tree", tmp_path)
    assert caminho.exists()
    assert caminho.suffix == ".png"


def test_matriz_confusao_nomes_distintos(tmp_path):
    """T004: nomes de arquivo distintos por modelo."""
    cm = np.array([[10, 2], [3, 8]])
    a = visualize.matriz_confusao(cm, "decision_tree", tmp_path)
    b = visualize.matriz_confusao(cm, "random_forest", tmp_path)
    assert a.name == "matriz_confusao_decision_tree.png"
    assert b.name == "matriz_confusao_random_forest.png"
    assert a != b
    assert a.exists() and b.exists()