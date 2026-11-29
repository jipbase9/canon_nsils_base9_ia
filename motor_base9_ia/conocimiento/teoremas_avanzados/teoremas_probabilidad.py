# -*- coding: utf-8 -*-
"""
Teoremas de probabilidad del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_probabilidad.py
    - probabilidad.py

REGLA CRÍTICA:
    - MU_9 = 40.5 (f₀)
    - SIGMA_9 = 1/9
    - E9_PROB = 9
    - NO se usa μ=0, σ=1 (euclidianos)

NOTA CANON:
    Los teoremas usan Fraction puro directamente.
    NO se llama a las funciones de base9/probabilidad.py
    (que devuelven float). Se verifica la matemática exacta.
"""
from fractions import Fraction

from base9.probabilidad import (
    MU_9, SIGMA_9, E9_PROB,
)
from base9.constantes import F0, PI9, PHI9


CAT = "Probabilidad"


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _mu_9():
    return MU_9


def _sigma_9():
    return SIGMA_9


def _e9_prob():
    return E9_PROB


def _condicional_06():
    """P(A|B) = P(A∩B)/P(B) = (3/10)/(5/10) = 3/5"""
    return Fraction(3, 10) / Fraction(5, 10)


def _bayes_048():
    """P(A|B) = P(B|A)·P(A)/P(B) = (8/10)·(3/10)/(5/10) = 12/25"""
    return Fraction(8, 10) * Fraction(3, 10) / Fraction(5, 10)


def _complemento_07():
    """P(Aᶜ) = 1 - P(A) = 1 - 3/10 = 7/10"""
    return Fraction(1) - Fraction(3, 10)


def _union_07():
    """P(A∪B) = P(A) + P(B) - P(A∩B) = 5/10 + 3/10 - 1/10 = 7/10"""
    return Fraction(5, 10) + Fraction(3, 10) - Fraction(1, 10)


def _interseccion_02():
    """P(A∩B) = P(B|A)·P(A) = (4/10)·(5/10) = 2/10"""
    return Fraction(4, 10) * Fraction(5, 10)


def _independientes_ok():
    """P(A)·P(B) = (5/10)·(5/10) = 25/100 = 1/4"""
    return Fraction(int(
        Fraction(5, 10) * Fraction(5, 10) == Fraction(25, 100)
    ))


def _no_independientes():
    """P(A)·P(B) = 25/100 ≠ 30/100"""
    return Fraction(int(
        Fraction(5, 10) * Fraction(5, 10) != Fraction(3, 10)
    ))


def _esperanza_21():
    """E[X] = 1·2/10 + 2·5/10 + 3·3/10 = 2/10 + 10/10 + 9/10 = 21/10"""
    return (Fraction(1) * Fraction(2, 10)
            + Fraction(2) * Fraction(5, 10)
            + Fraction(3) * Fraction(3, 10))


def _varianza_049():
    """
    Var(X) = E[X²] - E[X]²

    E[X²] = 1·2/10 + 4·5/10 + 9·3/10 = 49/10
    E[X]² = (21/10)² = 441/100
    Var = 49/10 - 441/100 = 490/100 - 441/100 = 49/100
    """
    E_X2 = (Fraction(1)**2 * Fraction(2, 10)
            + Fraction(2)**2 * Fraction(5, 10)
            + Fraction(3)**2 * Fraction(3, 10))
    E_X = _esperanza_21()
    return E_X2 - E_X ** 2


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_PROBABILIDAD = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "mu_9_40_5": {
        "nombre": "MU_9 = 40.5 (f₀)",
        "categoria": CAT,
        "lhs": _mu_9,
        "rhs": lambda: F0,
        "pasos": [
            "Media poblacional del canon",
            "Coincide con f₀ = 40.5 Hz",
        ],
    },

    "sigma_9_1_9": {
        "nombre": "SIGMA_9 = 1/9",
        "categoria": CAT,
        "lhs": _sigma_9,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["Desviación estándar canónica"],
    },

    "e9_prob_9": {
        "nombre": "E9_PROB = 9",
        "categoria": CAT,
        "lhs": _e9_prob,
        "rhs": lambda: Fraction(9),
        "pasos": ["Constante exponencial (NO e euclidiano)"],
    },

    # ============================================================
    # PROBABILIDAD CONDICIONAL
    # ============================================================

    "condicional_06": {
        "nombre": "P(A|B) = 3/5",
        "categoria": CAT,
        "lhs": _condicional_06,
        "rhs": lambda: Fraction(3, 5),
        "pasos": [
            "P(A|B) = P(A∩B)/P(B)",
            "(3/10) / (5/10) = 3/5",
        ],
    },

    "bayes_048": {
        "nombre": "Bayes P(A|B) = 12/25",
        "categoria": CAT,
        "lhs": _bayes_048,
        "rhs": lambda: Fraction(12, 25),
        "pasos": [
            "P(A|B) = P(B|A)·P(A)/P(B)",
            "(8/10)·(3/10)/(5/10) = 12/25",
        ],
    },

    "complemento_07": {
        "nombre": "P(Aᶜ) = 7/10",
        "categoria": CAT,
        "lhs": _complemento_07,
        "rhs": lambda: Fraction(7, 10),
        "pasos": ["1 - 3/10 = 7/10"],
    },

    "union_07": {
        "nombre": "P(A∪B) = 7/10",
        "categoria": CAT,
        "lhs": _union_07,
        "rhs": lambda: Fraction(7, 10),
        "pasos": [
            "P(A∪B) = P(A) + P(B) - P(A∩B)",
            "5/10 + 3/10 - 1/10 = 7/10",
        ],
    },

    "interseccion_02": {
        "nombre": "P(A∩B) = 1/5",
        "categoria": CAT,
        "lhs": _interseccion_02,
        "rhs": lambda: Fraction(1, 5),
        "pasos": [
            "P(A∩B) = P(B|A)·P(A)",
            "(4/10)·(5/10) = 2/10 = 1/5",
        ],
    },

    # ============================================================
    # INDEPENDENCIA
    # ============================================================

    "independientes_ok": {
        "nombre": "(1/2)·(1/2) = 1/4 → independientes",
        "categoria": CAT,
        "lhs": _independientes_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["P(A)·P(B) = P(A∩B)"],
    },

    "no_independientes": {
        "nombre": "(1/2)·(1/2) ≠ 3/10 → NO independientes",
        "categoria": CAT,
        "lhs": _no_independientes,
        "rhs": lambda: Fraction(1),
        "pasos": ["P(A)·P(B) ≠ P(A∩B)"],
    },

    # ============================================================
    # ESPERANZA Y VARIANZA
    # ============================================================

    "esperanza_21": {
        "nombre": "E[X] = 21/10",
        "categoria": CAT,
        "lhs": _esperanza_21,
        "rhs": lambda: Fraction(21, 10),
        "pasos": [
            "E[X] = 1·2/10 + 2·5/10 + 3·3/10",
            "= 21/10",
        ],
    },

    "varianza_049": {
        "nombre": "Var(X) = 49/100",
        "categoria": CAT,
        "lhs": _varianza_049,
        "rhs": lambda: Fraction(49, 100),
        "pasos": [
            "Var(X) = E[X²] - E[X]²",
            "= 49/10 - 441/100 = 49/100",
        ],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_mu_cero": {
        "nombre": "MU_9 ≠ 0 (euclidiano)",
        "categoria": CAT,
        "lhs": _mu_9,
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa MU_9 = 40.5",
            "NO usa μ = 0 (euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_sigma_uno": {
        "nombre": "SIGMA_9 ≠ 1 (euclidiano)",
        "categoria": CAT,
        "lhs": _sigma_9,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "El canon usa SIGMA_9 = 1/9",
            "NO usa σ = 1",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_PROBABILIDAD", "CAT"]