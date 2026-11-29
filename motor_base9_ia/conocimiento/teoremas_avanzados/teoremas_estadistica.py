# -*- coding: utf-8 -*-
"""
Teoremas de estadística del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_estadistica.py
    - estadistica.py

REGLA CRÍTICA:
    - MU_9 = 40.5
    - SIGMA_9 = 1/9
    - NIVEL_CONFIANZA_9 = 9/10
    - FACTOR_H9 = φ₉^(1/324)
"""
from fractions import Fraction

from base9.estadistica import (
    MU_9, SIGMA_9, NIVEL_CONFIANZA_9, FACTOR_H9,
    media_helicoidal,
    mediana_helicoidal,
    moda_helicoidal,
    varianza_helicoidal,
    rango_helicoidal,
    cuartiles_helicoidales,
    rango_intercuartilico,
)
from base9.constantes import F0, PHI9


CAT = "Estadística"


# ============================================================
# HELPERS
# ============================================================

def _mu_9():
    return MU_9


def _sigma_9():
    return SIGMA_9


def _nivel_confianza_9():
    return NIVEL_CONFIANZA_9


def _factor_h9_es_valido():
    """FACTOR_H9 = φ₉^(1/324) es positivo."""
    try:
        return Fraction(int(FACTOR_H9 > 0))
    except (TypeError, ValueError):
        return Fraction(0)


def _mediana_impar():
    """Mediana de [1,2,3] = 2"""
    return Fraction(mediana_helicoidal([1, 2, 3]))


def _mediana_par():
    """Mediana de [1,2,3,4] = 2.5"""
    m = mediana_helicoidal([1, 2, 3, 4])
    return Fraction(int(round(m * 10)), 10)


def _moda_unica():
    """Moda de [1,1,2,3] = [1]"""
    m = moda_helicoidal([1, 1, 2, 3])
    return Fraction(len(m))


def _moda_multiple():
    """Moda de [1,1,2,2,3] = [1,2]"""
    m = moda_helicoidal([1, 1, 2, 2, 3])
    return Fraction(len(m))


def _rango_4():
    """Rango de [1,5,3] = 4"""
    return Fraction(rango_helicoidal([1, 5, 3]))


def _iqr_2():
    """IQR de [1,2,3,4,5] = Q3 - Q1 = 4 - 2 = 2"""
    return Fraction(rango_intercuartilico([1, 2, 3, 4, 5]))


def _cuartiles_ok():
    """Q1, Q2, Q3 de [1,2,3,4,5] = (2, 3, 4)"""
    q1, q2, q3 = cuartiles_helicoidales([1, 2, 3, 4, 5])
    return Fraction(int(q1 == 2 and q2 == 3 and q3 == 4))


def _varianza_positiva():
    """Varianza de [1,2,3,4,5] ≥ 0"""
    v = varianza_helicoidal([1, 2, 3, 4, 5])
    return Fraction(int(v >= 0))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_ESTADISTICA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "mu_9_40_5": {
        "nombre": "MU_9 = 40.5",
        "categoria": CAT,
        "lhs": _mu_9,
        "rhs": lambda: F0,
        "pasos": [
            "Media poblacional del canon",
            "Coincide con f₀ = 40.5",
        ],
    },

    "sigma_9_1_9": {
        "nombre": "SIGMA_9 = 1/9",
        "categoria": CAT,
        "lhs": _sigma_9,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["Desviación estándar canónica"],
    },

    "nivel_confianza_9": {
        "nombre": "NIVEL_CONFIANZA_9 = 9/10",
        "categoria": CAT,
        "lhs": _nivel_confianza_9,
        "rhs": lambda: Fraction(9, 10),
        "pasos": ["Nivel de confianza canónico"],
    },

    "factor_h9_positivo": {
        "nombre": "FACTOR_H9 = φ₉^(1/324) > 0",
        "categoria": CAT,
        "lhs": _factor_h9_es_valido,
        "rhs": lambda: Fraction(1),
        "pasos": ["Factor de corrección helicoidal"],
    },

    # ============================================================
    # TENDENCIA CENTRAL
    # ============================================================

    "mediana_impar_2": {
        "nombre": "Mediana([1,2,3]) = 2",
        "categoria": CAT,
        "lhs": _mediana_impar,
        "rhs": lambda: Fraction(2),
        "pasos": ["Valor central de la lista ordenada"],
    },

    "mediana_par_25": {
        "nombre": "Mediana([1,2,3,4]) = 2.5",
        "categoria": CAT,
        "lhs": _mediana_par,
        "rhs": lambda: Fraction(25, 10),
        "pasos": ["Promedio de los 2 centrales"],
    },

    "moda_unica": {
        "nombre": "Moda([1,1,2,3]) = [1]",
        "categoria": CAT,
        "lhs": _moda_unica,
        "rhs": lambda: Fraction(1),
        "pasos": ["Un solo valor más frecuente"],
    },

    "moda_multiple": {
        "nombre": "Moda([1,1,2,2,3]) = [1,2]",
        "categoria": CAT,
        "lhs": _moda_multiple,
        "rhs": lambda: Fraction(2),
        "pasos": ["Dos valores empatados"],
    },

    # ============================================================
    # DISPERSIÓN
    # ============================================================

    "rango_4": {
        "nombre": "Rango([1,5,3]) = 4",
        "categoria": CAT,
        "lhs": _rango_4,
        "rhs": lambda: Fraction(4),
        "pasos": ["max - min = 5 - 1 = 4"],
    },

    "varianza_positiva": {
        "nombre": "Var([1,2,3,4,5]) ≥ 0",
        "categoria": CAT,
        "lhs": _varianza_positiva,
        "rhs": lambda: Fraction(1),
        "pasos": ["Varianza siempre ≥ 0"],
    },

    # ============================================================
    # CUARTILES
    # ============================================================

    "iqr_2": {
        "nombre": "IQR([1,2,3,4,5]) = 2",
        "categoria": CAT,
        "lhs": _iqr_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["Q3 - Q1 = 4 - 2 = 2"],
    },

    "cuartiles_2_3_4": {
        "nombre": "Cuartiles = (2, 3, 4)",
        "categoria": CAT,
        "lhs": _cuartiles_ok,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Q1 = 2, Q2 = 3, Q3 = 4",
        ],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_mu_cero_est": {
        "nombre": "MU_9 ≠ 0",
        "categoria": CAT,
        "lhs": _mu_9,
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa μ₉ = 40.5",
            "NO usa μ = 0",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_sigma_uno_est": {
        "nombre": "SIGMA_9 ≠ 1",
        "categoria": CAT,
        "lhs": _sigma_9,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "El canon usa σ₉ = 1/9",
            "NO usa σ = 1",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_ESTADISTICA", "CAT"]