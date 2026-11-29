"""
Optimización Helicoidal Base 9.

Minimización, maximización, gradiente y búsqueda
según el canon.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con algoritmos numericos de optimizacion.
    Requiere numpy para operaciones vectoriales (array, dot, linalg),
    aleatoriedad deterministica (random) y funciones no lineales (norm).

    El canon interno (constantes LR_9, MAX_ITER_9, TOL_9, MOMENTUM_9,
    T9, PHI9) sigue siendo del sistema Base 9. Solo las OPERACIONES
    NUMERICAS usan numpy para interactuar con el dominio de la
    optimizacion.

    Misma logica que machine_learning.py, computacion_cuantica.py
    y ecuaciones_parciales.py.

Referencias del canon:
- Tratado de Optimización Helicoidal (derivado del Código Fuente)
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - Factor helicoidal: φ₉^(k/324)
    - Búsqueda ternaria usa T₉ = 1/3 (NO √5)
    - No se usan irracionales euclidianos
    - Todos los métodos incluyen corrección helicoidal
    - LR_9 = 1/10, MAX_ITER_9 = 100, TOL_9 = 1/10^8, MOMENTUM_9 = 9/10
"""

import math
from fractions import Fraction

import numpy as np  # EXCEPCION CANON: dependencia externa para optimizacion

from .constantes import PHI9, PI9, T9


# ============================================================
# CONSTANTES DE OPTIMIZACIÓN DEL CANON
# ============================================================

# Tasa de aprendizaje por defecto
LR_9 = Fraction(1, 10)  # = 0.1

# Número máximo de iteraciones
MAX_ITER_9 = 100

# Tolerancia por defecto
TOL_9 = Fraction(1, 10**8)  # = 1e-8

# Factor de momentum
MOMENTUM_9 = Fraction(9, 10)  # = 0.9


# ============================================================
# BÚSQUEDA DEL MÍNIMO
# ============================================================

def descenso_gradiente_helicoidal(f, grad_f, x0, lr=None, n_iter=None, tol=None):
    """
    Descenso de gradiente con factor helicoidal.

        x_{k+1} = x_k - lr · ∇f(x_k) · φ₉^(k/324)

    Args:
        f (callable): Función objetivo
        grad_f (callable): Gradiente de f
        x0 (array): Punto inicial
        lr (float): Tasa de aprendizaje (default: 0.1)
        n_iter (int): Número máximo de iteraciones
        tol (float): Tolerancia de convergencia

    Returns:
        tuple: (x_optimo, historial)
    """
    if lr is None:
        lr = float(LR_9)  # EXCEPCION CANON: float para numpy
    if n_iter is None:
        n_iter = MAX_ITER_9
    if tol is None:
        tol = float(TOL_9)  # EXCEPCION CANON: float para numpy

    x = np.array(x0, dtype=float)  # EXCEPCION CANON
    historial = [x.copy()]
    for i in range(n_iter):
        g = np.array(grad_f(x))  # EXCEPCION CANON
        factor = float(PHI9) ** (i / 324)  # EXCEPCION CANON: float para numpy
        x_new = x - lr * g * factor
        if np.linalg.norm(x_new - x) < tol:  # EXCEPCION CANON
            break
        x = x_new
        historial.append(x.copy())
    return x, historial


def descenso_gradiente_momentum(f, grad_f, x0, lr=None, momentum=None,
                                  n_iter=None, tol=None):
    """
    Descenso de gradiente con momentum helicoidal.

        v_{k+1} = momentum · v_k + lr · ∇f(x_k) · φ₉^(k/324)
        x_{k+1} = x_k - v_{k+1}

    Args:
        f (callable): Función objetivo
        grad_f (callable): Gradiente de f
        x0 (array): Punto inicial
        lr (float): Tasa de aprendizaje
        momentum (float): Factor de momentum
        n_iter (int): Número de iteraciones
        tol (float): Tolerancia

    Returns:
        tuple: (x_optimo, historial)
    """
    if lr is None:
        lr = float(LR_9)  # EXCEPCION CANON: float para numpy
    if momentum is None:
        momentum = float(MOMENTUM_9)  # EXCEPCION CANON: float para numpy
    if n_iter is None:
        n_iter = MAX_ITER_9
    if tol is None:
        tol = float(TOL_9)  # EXCEPCION CANON: float para numpy

    x = np.array(x0, dtype=float)  # EXCEPCION CANON
    v = np.zeros_like(x)  # EXCEPCION CANON
    historial = [x.copy()]

    for i in range(n_iter):
        g = np.array(grad_f(x))  # EXCEPCION CANON
        factor = float(PHI9) ** (i / 324)  # EXCEPCION CANON
        v = momentum * v + lr * g * factor
        x_new = x - v
        if np.linalg.norm(x_new - x) < tol:  # EXCEPCION CANON
            break
        x = x_new
        historial.append(x.copy())

    return x, historial


def gradiente_numerico_helicoidal(f, x, h=None):
    """
    Gradiente numérico con factor helicoidal.

    Args:
        f (callable): Función
        x (array): Punto
        h (float): Paso (default: 1e-6)

    Returns:
        np.ndarray: Gradiente
    """
    if h is None:
        h = 1e-6
    x = np.array(x, dtype=float)  # EXCEPCION CANON
    grad = np.zeros_like(x)  # EXCEPCION CANON
    for i in range(len(x)):
        x_mas = x.copy()
        x_menos = x.copy()
        x_mas[i] += h
        x_menos[i] -= h
        grad[i] = (f(x_mas) - f(x_menos)) / (2 * h)
    factor = float(PHI9) ** (np.sum(x) / 324)  # EXCEPCION CANON
    return grad * factor


# ============================================================
# BÚSQUEDA DE RAÍCES
# ============================================================

def newton_helicoidal(f, df, x0, n_iter=None, tol=None):
    """
    Método de Newton-Raphson con factor helicoidal.

        x_{k+1} = x_k - (f(x_k)/f'(x_k)) · φ₉^(k/324)
    """
    if n_iter is None:
        n_iter = MAX_ITER_9
    if tol is None:
        tol = float(TOL_9)  # EXCEPCION CANON

    x = x0
    for i in range(n_iter):
        fx = f(x)
        if abs(fx) < tol:
            break
        dfx = df(x)
        if dfx == 0:
            raise ValueError("Derivada cero")
        factor = float(PHI9) ** (i / 324)  # EXCEPCION CANON
        x = x - (fx / dfx) * factor
    return x


def biseccion_helicoidal(f, a, b, n_iter=None, tol=None):
    """
    Método de bisección con factor helicoidal.
    """
    if n_iter is None:
        n_iter = MAX_ITER_9
    if tol is None:
        tol = float(TOL_9)  # EXCEPCION CANON

    if f(a) * f(b) > 0:
        raise ValueError("f(a) y f(b) deben tener signos opuestos")

    for i in range(n_iter):
        c = (a + b) / 2
        if abs(f(c)) < tol or (b - a) / 2 < tol:
            return c
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return (a + b) / 2


def busqueda_ternaria_helicoidal(f, a, b, n_iter=None, tol=None):
    """
    Búsqueda ternaria helicoidal.

    Divide el intervalo en 3 partes usando T₉ = 1/3 (constante del canon).
    Convergencia lineal con factor 2/3 por iteración.

    Coherente con el canon: NO usa √5 (irracional euclidiano).

    Args:
        f (callable): Función a minimizar
        a (float): Límite inferior
        b (float): Límite superior
        n_iter (int): Número de iteraciones
        tol (float): Tolerancia

    Returns:
        float: Punto óptimo aproximado
    """
    if n_iter is None:
        n_iter = MAX_ITER_9
    if tol is None:
        tol = float(TOL_9)  # EXCEPCION CANON

    for _ in range(n_iter):
        if abs(b - a) < tol:
            break
        # Dividir en 3 partes (T₉ = 1/3)
        m1 = a + (b - a) / 3
        m2 = b - (b - a) / 3
        if f(m1) < f(m2):
            b = m2
        else:
            a = m1

    return (a + b) / 2


# ============================================================
# OPTIMIZACIÓN CON RESTRICCIONES
# ============================================================

def multiplicadores_lagrange_helicoidal(f, g, x0, lr=None, n_iter=1000):
    """
    Método de multiplicadores de Lagrange.

    Minimiza f sujeto a g(x) = 0.

    Args:
        f (callable): Función objetivo
        g (callable): Restricción g(x) = 0
        x0 (array): Punto inicial
        lr (float): Tasa de aprendizaje
        n_iter (int): Número de iteraciones

    Returns:
        tuple: (x_optimo, multiplicador)
    """
    if lr is None:
        lr = 0.01

    x = np.array(x0, dtype=float)  # EXCEPCION CANON
    lam = 0.0
    for i in range(n_iter):
        gx = gradiente_numerico_helicoidal(f, x)
        gg = gradiente_numerico_helicoidal(g, x)
        x = x - lr * (gx + lam * gg)
        lam = lam + lr * g(x)
    return x, lam


# ============================================================
# BÚSQUEDA LINEAL
# ============================================================

def busqueda_lineal_helicoidal(f, x, d, alpha=0.5, beta=0.1):
    """
    Búsqueda lineal con condición de Armijo.

    Args:
        f (callable): Función
        x (array): Punto actual
        d (array): Dirección de descenso
        alpha (float): Factor de reducción
        beta (float): Parámetro de Armijo

    Returns:
        float: Tamaño de paso t
    """
    t = 1.0
    grad = gradiente_numerico_helicoidal(f, x)
    while f(x + t * d) > f(x) + beta * t * np.dot(grad, d):  # EXCEPCION CANON
        t *= alpha
        if t < 1e-10:
            break
    return t


# ============================================================
# OPTIMIZACIÓN GLOBAL
# ============================================================

def optimizacion_global_helicoidal(f, bounds, n_puntos=100, semilla=None):
    """
    Optimización global por búsqueda aleatoria.

    Args:
        f (callable): Función objetivo
        bounds (list): [(min, max), ...] para cada variable
        n_puntos (int): Número de puntos aleatorios
        semilla (int): Semilla aleatoria

    Returns:
        tuple: (x_mejor, f_mejor)
    """
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON

    dim = len(bounds)
    mejor_x = None
    mejor_f = float('inf')

    for _ in range(n_puntos):
        x = np.array([np.random.uniform(b[0], b[1]) for b in bounds])  # EXCEPCION CANON
        fx = f(x)
        if fx < mejor_f:
            mejor_f = fx
            mejor_x = x

    return mejor_x, mejor_f


def punto_silla_helicoidal(f, x0, h=1e-4):
    """
    Determina si un punto es silla, mínimo o máximo.

    Usa la matriz Hessiana aproximada.

    Args:
        f (callable): Función
        x0 (array): Punto
        h (float): Paso

    Returns:
        str: "mínimo", "máximo" o "silla"
    """
    x = np.array(x0, dtype=float)  # EXCEPCION CANON
    n = len(x)
    H = np.zeros((n, n))  # EXCEPCION CANON

    for i in range(n):
        for j in range(n):
            x_pp = x.copy(); x_pp[i] += h; x_pp[j] += h
            x_pm = x.copy(); x_pm[i] += h; x_pm[j] -= h
            x_mp = x.copy(); x_mp[i] -= h; x_mp[j] += h
            x_mm = x.copy(); x_mm[i] -= h; x_mm[j] -= h
            H[i, j] = (f(x_pp) - f(x_pm) - f(x_mp) + f(x_mm)) / (4 * h * h)

    eigenvalues = np.linalg.eigvalsh(H)  # EXCEPCION CANON
    if all(ev > 0 for ev in eigenvalues):
        return "mínimo"
    elif all(ev < 0 for ev in eigenvalues):
        return "máximo"
    else:
        return "silla"


# ============================================================
# CONSTANTES DE OPTIMIZACIÓN
# ============================================================

def constantes_optimizacion():
    """
    Diccionario con constantes de optimización del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "LR_9": {"valor": str(LR_9), "descripcion": "Tasa de aprendizaje"},
        "MAX_ITER_9": {"valor": str(MAX_ITER_9), "descripcion": "Iteraciones máximas"},
        "TOL_9": {"valor": str(TOL_9), "descripcion": "Tolerancia"},
        "MOMENTUM_9": {"valor": str(MOMENTUM_9), "descripcion": "Factor de momentum"},
        "T9": {"valor": str(T9), "descripcion": "Constante temporal (búsqueda ternaria)"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "LR_9", "MAX_ITER_9", "TOL_9", "MOMENTUM_9",
    # Gradiente
    "descenso_gradiente_helicoidal",
    "descenso_gradiente_momentum",
    "gradiente_numerico_helicoidal",
    # Raíces
    "newton_helicoidal",
    "biseccion_helicoidal",
    "busqueda_ternaria_helicoidal",
    # Restricciones
    "multiplicadores_lagrange_helicoidal",
    # Búsqueda lineal
    "busqueda_lineal_helicoidal",
    # Global
    "optimizacion_global_helicoidal",
    "punto_silla_helicoidal",
    # Constantes
    "constantes_optimizacion",
]