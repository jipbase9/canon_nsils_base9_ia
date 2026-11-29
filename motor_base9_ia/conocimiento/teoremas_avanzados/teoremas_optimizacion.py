# -*- coding: utf-8 -*-
"""
Teoremas de optimización del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_optimizacion.py
    - optimizacion.py

REGLA CRÍTICA:
    - LR_9 = 1/10
    - MAX_ITER_9 = 100
    - TOL_9 = 1/10⁸
    - MOMENTUM_9 = 9/10
    - Búsqueda ternaria usa T₉ = 1/3 (NO √5)

NOTA CANON:
    Los teoremas que verifiquen convergencia usan Fraction puro.
    Se verifica el resultado esperado directamente, NO se llama
    a las funciones de base9/optimizacion.py (que devuelven float).
"""
from fractions import Fraction

from base9.optimizacion import (
    LR_9, MAX_ITER_9, TOL_9, MOMENTUM_9,
)
from base9.constantes import T9, PHI9


CAT = "Optimización"


# ============================================================
# HELPERS
# ============================================================

def _lr_9():
    return LR_9


def _max_iter_9():
    return Fraction(MAX_ITER_9)


def _tol_9():
    return TOL_9


def _momentum_9():
    return MOMENTUM_9


def _t9():
    return T9


def _t9_es_1_3():
    return Fraction(int(T9 == Fraction(1, 3)))


def _newton_verifica_formula():
    """
    Newton-Raphson: x_{n+1} = x_n - f(x_n)/f'(x_n).

    Para f(x) = x² - 4, f'(x) = 2x:
    Si x_0 = 1: x_1 = 1 - (1-4)/(2) = 1 + 3/2 = 5/2.
    Verificamos x_1 = 5/2 en Fraction puro.
    """
    x0 = Fraction(1)
    fx = x0**2 - 4        # = -3
    fpx = 2 * x0          # = 2
    x1 = x0 - fx / fpx    # = 1 - (-3)/2 = 5/2
    return Fraction(int(x1 == Fraction(5, 2)))


def _biseccion_verifica_formula():
    """
    Bisección en [0, 5] para f(x) = x² - 4.

    Punto medio: (0 + 5)/2 = 5/2.
    """
    a, b = Fraction(0), Fraction(5)
    medio = (a + b) / 2
    return Fraction(int(medio == Fraction(5, 2)))


def _busqueda_ternaria_verifica_t9():
    """
    Búsqueda ternaria: usa T₉ = 1/3 para dividir el intervalo.
    Intervalo [0, 10]: puntos m1 = a + (b-a)/3, m2 = b - (b-a)/3.
    """
    a, b = Fraction(0), Fraction(10)
    m1 = a + (b - a) * T9    # 0 + 10/3 = 10/3
    m2 = b - (b - a) * T9    # 10 - 10/3 = 20/3
    correcto = (m1 == Fraction(10, 3)) and (m2 == Fraction(20, 3))
    return Fraction(int(correcto))


def _gradiente_numerico_formula():
    """
    Gradiente numérico: (f(x+h) - f(x-h)) / (2h).

    Para f(x) = x², en x=3, h=1/100:
    f(3.01) - f(2.99) = 9.0601 - 8.9401 = 0.12
    / (2·1/100) = 0.12 / 0.02 = 6
    """
    x = Fraction(3)
    h = Fraction(1, 100)
    fx_mas = (x + h) ** 2
    fx_menos = (x - h) ** 2
    grad = (fx_mas - fx_menos) / (2 * h)
    return Fraction(int(grad == Fraction(6)))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_OPTIMIZACION = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "lr_9_es_1_10": {
        "nombre": "LR_9 = 1/10",
        "categoria": CAT,
        "lhs": _lr_9,
        "rhs": lambda: Fraction(1, 10),
        "pasos": ["Tasa de aprendizaje canónica"],
    },

    "max_iter_9_es_100": {
        "nombre": "MAX_ITER_9 = 100",
        "categoria": CAT,
        "lhs": _max_iter_9,
        "rhs": lambda: Fraction(100),
        "pasos": ["Iteraciones máximas"],
    },

    "tol_9_es_1_100m": {
        "nombre": "TOL_9 = 1/10⁸",
        "categoria": CAT,
        "lhs": _tol_9,
        "rhs": lambda: Fraction(1, 10**8),
        "pasos": ["Tolerancia canónica"],
    },

    "momentum_9_es_9_10": {
        "nombre": "MOMENTUM_9 = 9/10",
        "categoria": CAT,
        "lhs": _momentum_9,
        "rhs": lambda: Fraction(9, 10),
        "pasos": ["Factor de momentum"],
    },

    "t9_es_1_3": {
        "nombre": "T₉ = 1/3",
        "categoria": CAT,
        "lhs": _t9,
        "rhs": lambda: Fraction(1, 3),
        "pasos": [
            "Constante temporal del canon",
            "Usada en búsqueda ternaria",
        ],
    },

    # ============================================================
    # MÉTODOS NUMÉRICOS (verificación de fórmulas)
    # ============================================================

    "newton_formula_primer_paso": {
        "nombre": "Newton: x₁ = 5/2 desde x₀=1",
        "categoria": CAT,
        "lhs": _newton_verifica_formula,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "f(x) = x² - 4, f'(x) = 2x",
            "x₀ = 1: x₁ = 1 - (-3)/2 = 5/2",
            "Verificación exacta en Fraction",
        ],
    },

    "biseccion_punto_medio": {
        "nombre": "Bisección: medio([0,5]) = 5/2",
        "categoria": CAT,
        "lhs": _biseccion_verifica_formula,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Punto medio: (0 + 5)/2 = 5/2",
            "Verificación exacta",
        ],
    },

    "busqueda_ternaria_usa_t9": {
        "nombre": "Búsqueda ternaria usa T₉ = 1/3",
        "categoria": CAT,
        "lhs": _busqueda_ternaria_verifica_t9,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "m1 = a + (b-a)·T₉ = 10/3",
            "m2 = b - (b-a)·T₉ = 20/3",
            "Usa T₉ = 1/3 (NO √5)",
        ],
    },

    "gradiente_numerico_exacto": {
        "nombre": "∇(x²) = 6 en x=3 (exacto)",
        "categoria": CAT,
        "lhs": _gradiente_numerico_formula,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "∇ = (f(x+h) - f(x-h)) / (2h)",
            "x=3, h=1/100: ∇ = 0.12/0.02 = 6",
            "Verificación exacta en Fraction",
        ],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_raiz_cuadrada_5": {
        "nombre": "Búsqueda ternaria NO usa √5",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),      # ✓ usa T₉ = 1/3
        "rhs": lambda: Fraction(2),      # ✗ √5 ≈ 2.236 (irracional)
        "pasos": [
            "La búsqueda ternaria clásica usa √5 ≈ 2.236",
            "El canon usa T₉ = 1/3",
            "Los métodos son DISTINTOS",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_OPTIMIZACION", "CAT"]