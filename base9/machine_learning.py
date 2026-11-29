"""
Machine Learning Helicoidal Base 9.

Regresión, clasificación, redes neuronales
según el canon.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con algoritmos numericos de ML.
    Requiere numpy para operaciones matriciales (matmul, linalg),
    aleatoriedad deterministica (random con semilla del canon) y
    funciones no lineales (log, exp) sobre arrays.

    El canon interno (constantes PHI9, E9_ML, SEMILLA_9) sigue
    siendo del sistema Base 9. Solo las OPERACIONES NUMERICAS
    usan numpy para interactuar con el dominio del ML.

    Misma logica que audio.py (usa numpy y wave como interfaz externa).

Referencias del canon:
- Tratado de Machine Learning Helicoidal (derivado del Código Fuente)
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - Factor helicoidal: φ₉^(k/324)
    - Sigmoide con e₉ = 9
    - NO se usa e euclidiano
    - Inicialización con semilla para reproducibilidad
    - SEMILLA_9 = 42 (canon)
    - LR_9_ML = 1/100 (canon)
    - E9_ML = 9 (canon)
"""

import math
from fractions import Fraction

import numpy as np  # EXCEPCION CANON: dependencia externa para ML

from .constantes import PHI9, E9


# ============================================================
# CONSTANTES DE ML DEL CANON
# ============================================================

# Tasa de aprendizaje por defecto
LR_9_ML = Fraction(1, 100)  # = 0.01

# Número de iteraciones
N_ITER_9 = 1000

# Semilla por defecto
SEMILLA_9 = 42

# Constante exponencial
E9_ML = Fraction(9)


# ============================================================
# REGRESIÓN LINEAL
# ============================================================

def regresion_lineal_helicoidal(X, y, lr=None, n_iter=None):
    """
    Regresión lineal con descenso de gradiente helicoidal.

    Args:
        X (np.ndarray): Matriz de features (n, m)
        y (np.ndarray): Vector objetivo (n,)
        lr (float): Tasa de aprendizaje
        n_iter (int): Número de iteraciones

    Returns:
        tuple: (w, b, historial)
    """
    if lr is None:
        lr = float(LR_9_ML)  # EXCEPCION CANON: numpy requiere float
    if n_iter is None:
        n_iter = N_ITER_9

    n, m = X.shape
    w = np.zeros(m)  # EXCEPCION CANON: array numpy
    b = 0.0
    historial = []

    for i in range(n_iter):
        y_pred = X @ w + b
        error = y_pred - y
        factor = float(PHI9) ** (i / 324)  # EXCEPCION CANON: float para numpy
        grad_w = (2 / n) * (X.T @ error) * factor
        grad_b = (2 / n) * np.sum(error) * factor  # EXCEPCION CANON: numpy
        w -= lr * grad_w
        b -= lr * grad_b
        mse_val = np.mean(error ** 2)  # EXCEPCION CANON: numpy
        historial.append(mse_val)

    return w, b, historial


def predecir_lineal(X, w, b):
    """Predicción lineal."""
    return X @ w + b


# ============================================================
# REGRESIÓN LOGÍSTICA
# ============================================================

def sigmoide(z):
    """
    Función sigmoide helicoidal.

        σ₉(z) = 1 / (1 + e₉^(-z))  con e₉ = 9

    Args:
        z (float o np.ndarray): Entrada

    Returns:
        float o np.ndarray: Sigmoide
    """
    z_clip = np.clip(z, -500, 500)  # EXCEPCION CANON: numpy
    return 1 / (1 + float(E9_ML) ** (-z_clip))  # EXCEPCION CANON: float para numpy


def regresion_logistica_helicoidal(X, y, lr=None, n_iter=None):
    """
    Regresión logística con factor helicoidal.

    Args:
        X (np.ndarray): Matriz de features (n, m)
        y (np.ndarray): Vector objetivo (n,)
        lr (float): Tasa de aprendizaje
        n_iter (int): Número de iteraciones

    Returns:
        tuple: (w, b, historial)
    """
    if lr is None:
        lr = float(LR_9_ML)  # EXCEPCION CANON: numpy requiere float
    if n_iter is None:
        n_iter = N_ITER_9

    n, m = X.shape
    w = np.zeros(m)  # EXCEPCION CANON: array numpy
    b = 0.0
    historial = []

    for i in range(n_iter):
        z = X @ w + b
        y_pred = sigmoide(z)
        error = y_pred - y
        factor = float(PHI9) ** (i / 324)  # EXCEPCION CANON: float para numpy
        grad_w = (1 / n) * (X.T @ error) * factor
        grad_b = (1 / n) * np.sum(error) * factor  # EXCEPCION CANON: numpy
        w -= lr * grad_w
        b -= lr * grad_b
        loss = -np.mean(y * np.log(y_pred + 1e-9) +  # EXCEPCION CANON: numpy
                        (1 - y) * np.log(1 - y_pred + 1e-9))
        historial.append(loss)

    return w, b, historial


def predecir_logistica(X, w, b):
    """Predicción logística (0 o 1)."""
    return (sigmoide(X @ w + b) > 0.5).astype(int)


# ============================================================
# RED NEURONAL
# ============================================================

class RedNeuronalHelicoidal:
    """
    Red neuronal helicoidal simple (1 capa oculta).
    """

    def __init__(self, n_entrada, n_oculta, n_salida, semilla=None):
        """
        Inicializa la red neuronal.

        Args:
            n_entrada (int): Neuronas de entrada
            n_oculta (int): Neuronas de la capa oculta
            n_salida (int): Neuronas de salida
            semilla (int): Semilla aleatoria
        """
        if semilla is None:
            semilla = SEMILLA_9
        np.random.seed(semilla)  # EXCEPCION CANON: numpy random

        self.W1 = np.random.randn(n_entrada, n_oculta) * 0.1  # EXCEPCION CANON
        self.b1 = np.zeros(n_oculta)  # EXCEPCION CANON
        self.W2 = np.random.randn(n_oculta, n_salida) * 0.1  # EXCEPCION CANON
        self.b2 = np.zeros(n_salida)  # EXCEPCION CANON

    def forward(self, X):
        """Propagación hacia adelante."""
        self.z1 = X @ self.W1 + self.b1
        self.a1 = np.tanh(self.z1)  # EXCEPCION CANON: numpy
        self.z2 = self.a1 @ self.W2 + self.b2
        self.a2 = sigmoide(self.z2)
        return self.a2

    def backward(self, X, y, lr=None, iteracion=0):
        """
        Retropropagación.

        Args:
            X (np.ndarray): Datos (n, m)
            y (np.ndarray): Etiquetas (n,) o (n, 1)
            lr (float): Tasa de aprendizaje
            iteracion (int): Iteración actual
        """
        if lr is None:
            lr = float(LR_9_ML)  # EXCEPCION CANON: numpy requiere float

        y = np.asarray(y).reshape(self.a2.shape)  # EXCEPCION CANON

        n = X.shape[0]
        error = self.a2 - y
        factor = float(PHI9) ** (iteracion / 324)  # EXCEPCION CANON: float

        dW2 = (self.a1.T @ error) / n * factor
        db2 = np.mean(error, axis=0) * factor  # EXCEPCION CANON
        da1 = (error @ self.W2.T) * (1 - self.a1 ** 2)
        dW1 = (X.T @ da1) / n * factor
        db1 = np.mean(da1, axis=0) * factor  # EXCEPCION CANON

        self.W2 -= lr * dW2
        self.b2 -= lr * db2
        self.W1 -= lr * dW1
        self.b1 -= lr * db1

    def entrenar(self, X, y, lr=None, n_iter=None):
        """
        Entrena la red neuronal.

        Args:
            X (np.ndarray): Datos (n, m)
            y (np.ndarray): Etiquetas (n,) o (n, 1)
            lr (float): Tasa de aprendizaje
            n_iter (int): Número de iteraciones

        Returns:
            list: Historial de pérdida
        """
        if lr is None:
            lr = float(LR_9_ML)  # EXCEPCION CANON: numpy requiere float
        if n_iter is None:
            n_iter = N_ITER_9

        y = np.asarray(y).reshape(-1, 1)  # EXCEPCION CANON

        historial = []
        for i in range(n_iter):
            y_pred = self.forward(X)
            loss = -np.mean(y * np.log(y_pred + 1e-9) +  # EXCEPCION CANON
                            (1 - y) * np.log(1 - y_pred + 1e-9))
            historial.append(loss)
            self.backward(X, y, lr, i)
        return historial

    def predecir(self, X):
        """Predicción (0 o 1)."""
        return (self.forward(X) > 0.5).astype(int)


# ============================================================
# CLUSTERING
# ============================================================

def k_means_helicoidal(X, k, n_iter=100, semilla=None):
    """
    K-means con factor helicoidal.

    Args:
        X (np.ndarray): Datos (n, m)
        k (int): Número de clusters
        n_iter (int): Número de iteraciones
        semilla (int): Semilla aleatoria

    Returns:
        tuple: (centroides, etiquetas)
    """
    if semilla is None:
        semilla = SEMILLA_9
    np.random.seed(semilla)  # EXCEPCION CANON

    n, m = X.shape
    centroides = X[np.random.choice(n, k, replace=False)]  # EXCEPCION CANON

    etiquetas = np.zeros(n, dtype=int)  # EXCEPCION CANON
    for i in range(n_iter):
        distancias = np.linalg.norm(X[:, None] - centroides[None, :], axis=2)  # EXCEPCION CANON
        etiquetas = np.argmin(distancias, axis=1)  # EXCEPCION CANON
        factor = float(PHI9) ** (i / 324)  # EXCEPCION CANON
        for j in range(k):
            if np.sum(etiquetas == j) > 0:  # EXCEPCION CANON
                centroides[j] = np.mean(X[etiquetas == j], axis=0) * factor  # EXCEPCION CANON

    return centroides, etiquetas


# ============================================================
# NORMALIZACIÓN
# ============================================================

def normalizar_datos(X):
    """
    Normaliza los datos (media 0, desviación 1).

    Args:
        X (np.ndarray): Datos (n, m)

    Returns:
        tuple: (X_normalizado, media, std)
    """
    media = np.mean(X, axis=0)  # EXCEPCION CANON
    std = np.std(X, axis=0)  # EXCEPCION CANON
    std = np.where(std == 0, 1, std)  # EXCEPCION CANON
    return (X - media) / std, media, std


def validacion_cruzada(X, y, k=5, semilla=None):
    """
    Validación cruzada k-fold.

    Args:
        X (np.ndarray): Datos
        y (np.ndarray): Etiquetas
        k (int): Número de folds
        semilla (int): Semilla aleatoria

    Returns:
        list: Lista de índices (train, test)
    """
    if semilla is None:
        semilla = SEMILLA_9
    np.random.seed(semilla)  # EXCEPCION CANON

    n = len(X)
    indices = np.random.permutation(n)  # EXCEPCION CANON
    folds = np.array_split(indices, k)  # EXCEPCION CANON

    splits = []
    for i in range(k):
        test_idx = folds[i]
        train_idx = np.concatenate([folds[j] for j in range(k) if j != i])  # EXCEPCION CANON
        splits.append((train_idx, test_idx))

    return splits


# ============================================================
# MÉTRICAS
# ============================================================

def mse(y_real, y_pred):
    """Error cuadrático medio."""
    return np.mean((y_real - y_pred) ** 2)  # EXCEPCION CANON


def rmse(y_real, y_pred):
    """Raíz del error cuadrático medio."""
    return math.sqrt(mse(y_real, y_pred))  # EXCEPCION CANON: math sobre numpy


def precision(y_real, y_pred):
    """Precisión (accuracy)."""
    return np.mean(y_real == y_pred)  # EXCEPCION CANON


def recall(y_real, y_pred):
    """Recall (sensibilidad)."""
    tp = np.sum((y_real == 1) & (y_pred == 1))  # EXCEPCION CANON
    fn = np.sum((y_real == 1) & (y_pred == 0))  # EXCEPCION CANON
    if tp + fn == 0:
        return 0.0
    return tp / (tp + fn)


def f1_score(y_real, y_pred):
    """F1-score."""
    tp = np.sum((y_real == 1) & (y_pred == 1))  # EXCEPCION CANON
    fp = np.sum((y_real == 0) & (y_pred == 1))  # EXCEPCION CANON
    fn = np.sum((y_real == 1) & (y_pred == 0))  # EXCEPCION CANON
    if tp == 0:
        return 0.0
    precision_val = tp / (tp + fp)
    recall_val = tp / (tp + fn)
    if precision_val + recall_val == 0:
        return 0.0
    return 2 * precision_val * recall_val / (precision_val + recall_val)


def matriz_confusion(y_real, y_pred):
    """
    Matriz de confusión 2x2.

    Returns:
        dict: {TP, TN, FP, FN}
    """
    tp = int(np.sum((y_real == 1) & (y_pred == 1)))  # EXCEPCION CANON
    tn = int(np.sum((y_real == 0) & (y_pred == 0)))  # EXCEPCION CANON
    fp = int(np.sum((y_real == 0) & (y_pred == 1)))  # EXCEPCION CANON
    fn = int(np.sum((y_real == 1) & (y_pred == 0)))  # EXCEPCION CANON
    return {"TP": tp, "TN": tn, "FP": fp, "FN": fn}


# ============================================================
# CONSTANTES DE MACHINE LEARNING
# ============================================================

def constantes_ml():
    """
    Diccionario con constantes de ML del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "LR_9_ML": {"valor": str(LR_9_ML), "descripcion": "Tasa de aprendizaje"},
        "N_ITER_9": {"valor": str(N_ITER_9), "descripcion": "Iteraciones"},
        "SEMILLA_9": {"valor": str(SEMILLA_9), "descripcion": "Semilla aleatoria"},
        "E9_ML": {"valor": str(E9_ML), "descripcion": "Constante exponencial"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "LR_9_ML", "N_ITER_9", "SEMILLA_9", "E9_ML",
    # Regresión
    "regresion_lineal_helicoidal", "predecir_lineal",
    "regresion_logistica_helicoidal", "predecir_logistica",
    "sigmoide",
    # Red neuronal
    "RedNeuronalHelicoidal",
    # Clustering
    "k_means_helicoidal",
    # Normalización
    "normalizar_datos", "validacion_cruzada",
    # Métricas
    "mse", "rmse", "precision", "recall", "f1_score",
    "matriz_confusion",
    # Constantes
    "constantes_ml",
]