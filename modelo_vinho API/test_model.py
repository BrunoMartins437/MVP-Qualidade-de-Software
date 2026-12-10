from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split

# Caminho do modelo na mesma pasta deste arquivo de teste
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "modelo_vinho.pkl"

URL_DATASET = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"

# Thresholds mínimos aceitáveis para aprovação do modelo
ACCURACY_THRESHOLD = 0.70
F1_THRESHOLD = 0.65


def _carregar_dados_teste():
    """Carrega o dataset e retorna a partição de teste (X_test, y_test)."""
    dataset = pd.read_csv(URL_DATASET, sep=";")
    dataset["qualidade_binaria"] = np.where(dataset["quality"] >= 6, 1, 0)
    dataset = dataset.drop(columns=["quality"])

    array = dataset.values
    X = array[:, 0:11]
    y = array[:, 11]

    _, X_test, _, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        shuffle=True,
        random_state=7,
        stratify=y,
    )
    return X_test, y_test


def test_modelo_existe_e_carrega():
    """Garante que o arquivo serializado do modelo existe e é carregável."""
    assert MODEL_PATH.exists(), f"Arquivo do modelo não encontrado em: {MODEL_PATH}"
    modelo = joblib.load(MODEL_PATH)
    assert modelo is not None


def test_desempenho_modelo_atende_thresholds():
    """Valida se acurácia e F1-score no conjunto de teste atendem aos limites mínimos."""
    modelo = joblib.load(MODEL_PATH)
    X_test, y_test = _carregar_dados_teste()

    y_pred = modelo.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred, zero_division=0)

    assert acc >= ACCURACY_THRESHOLD, (
        f"Acurácia ({acc:.4f}) abaixo do threshold mínimo ({ACCURACY_THRESHOLD:.4f})."
    )
    assert f1 >= F1_THRESHOLD, (
        f"F1-score ({f1:.4f}) abaixo do threshold mínimo ({F1_THRESHOLD:.4f})."
    )


def test_predicao_retorna_classes_validas():
    """Garante que as predições retornam apenas classes binárias válidas (0 ou 1)."""
    modelo = joblib.load(MODEL_PATH)
    X_test, _ = _carregar_dados_teste()

    y_pred = modelo.predict(X_test[:10])
    assert set(np.unique(y_pred)).issubset({0, 1})