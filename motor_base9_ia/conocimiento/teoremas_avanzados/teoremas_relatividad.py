# -*- coding: utf-8 -*-
"""
Teoremas de relatividad del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_relatividad.py
    - relatividad.py

REGLA CRÍTICA:
    - C_9 = 9 (velocidad de la luz helicoidal)
    - G_9 = 81/256 (constante gravitacional)
    - HBAR_9 = 81/16
    - ALPHA_9 = 8/121
    - Todas las raíces se reformulan como CUADRADOS
    - NO se usa math.sqrt, float, math.log
    - NO se usa 299792458 en código ejecutable
"""
from fractions import Fraction

from base9.relatividad import (
    C_9, G_9, HBAR_9, ALPHA_9,
    gamma_cuadrado,
    contraccion_longitud_cuadrado,
    dilatacion_tiempo_cuadrado,
    intervalo_espaciotiempo_cuadrado,
    energia_reposo,
    radio_schwarzschild,
    velocidad_limite,
    constantes_relatividad,
)


CAT = "Relatividad"


# ============================================================
# HELPERS (sin math.sqrt, sin float)
# ============================================================

def _c_9():
    return C_9


def _g_9():
    return G_9


def _hbar_9():
    return HBAR_9


def _alpha_9():
    return ALPHA_9


def _gamma_v0():
    """γ²(v=0) = 1."""
    return gamma_cuadrado(0)


def _gamma_v3():
    """γ²(v=3) = 9/8."""
    return gamma_cuadrado(3)


def _gamma_v_neg3():
    """γ²(v=-3) = 9/8."""
    return gamma_cuadrado(-3)


def _contraccion_L2():
    """L²(10, v=3) = 800/9."""
    return contraccion_longitud_cuadrado(10, 3)


def _dilatacion_t2():
    """t²(2, v=3) = 9/2."""
    return dilatacion_tiempo_cuadrado(2, 3)


def _intervalo_luz():
    """ds² = 0 si dx = c₉·dt."""
    return intervalo_espaciotiempo_cuadrado(9, 1)


def _energia_reposo_1():
    """E₀ = 1·c₉² = 81."""
    return energia_reposo(1)


def _energia_reposo_5():
    """E₀ = 5·c₉² = 405."""
    return energia_reposo(5)


def _radio_schwarzschild_1():
    """r_s(M=1)."""
    return radio_schwarzschild(1)


def _radio_schwarzschild_256():
    """r_s(M=256) = 2."""
    return radio_schwarzschild(256)


def _velocidad_limite():
    """c₉ = 9."""
    return velocidad_limite()


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_RELATIVIDAD = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "c_9_es_9": {
        "nombre": "c₉ = 9",
        "categoria": CAT,
        "lhs": _c_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Velocidad de la luz helicoidal"],
    },

    "g_9_81_256": {
        "nombre": "G₉ = 81/256",
        "categoria": CAT,
        "lhs": _g_9,
        "rhs": lambda: Fraction(81, 256),
        "pasos": ["Constante gravitacional"],
    },

    "hbar_9_81_16": {
        "nombre": "ℏ₉ = 81/16",
        "categoria": CAT,
        "lhs": _hbar_9,
        "rhs": lambda: Fraction(81, 16),
        "pasos": ["Constante de Dirac"],
    },

    "alpha_9_8_121": {
        "nombre": "α₉ = 8/121",
        "categoria": CAT,
        "lhs": _alpha_9,
        "rhs": lambda: Fraction(8, 121),
        "pasos": ["Estructura fina"],
    },

    # ============================================================
    # FACTOR DE LORENTZ
    # ============================================================

    "gamma_cuadrado_v0": {
        "nombre": "γ²(v=0) = 1",
        "categoria": CAT,
        "lhs": _gamma_v0,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "γ² = 1/(1 - v²/c₉²)",
            "v=0 → γ² = 1",
        ],
    },

    "gamma_cuadrado_v3": {
        "nombre": "γ²(v=3) = 9/8",
        "categoria": CAT,
        "lhs": _gamma_v3,
        "rhs": lambda: Fraction(9, 8),
        "pasos": [
            "v=3, c₉=9",
            "γ² = 1/(1 - 1/9) = 9/8",
        ],
    },

    "gamma_cuadrado_v_neg3": {
        "nombre": "γ²(v=-3) = 9/8",
        "categoria": CAT,
        "lhs": _gamma_v_neg3,
        "rhs": lambda: Fraction(9, 8),
        "pasos": ["γ² depende de v² → simetría"],
    },

    # ============================================================
    # CONTRACCIÓN Y DILATACIÓN
    # ============================================================

    "contraccion_longitud": {
        "nombre": "L²(10, v=3) = 800/9",
        "categoria": CAT,
        "lhs": _contraccion_L2,
        "rhs": lambda: Fraction(800, 9),
        "pasos": [
            "L² = L₀² / γ²",
            "= 100 / (9/8) = 800/9",
        ],
    },

    "dilatacion_tiempo": {
        "nombre": "t²(2, v=3) = 9/2",
        "categoria": CAT,
        "lhs": _dilatacion_t2,
        "rhs": lambda: Fraction(9, 2),
        "pasos": [
            "t² = γ² · t₀²",
            "= (9/8) · 4 = 9/2",
        ],
    },

    # ============================================================
    # INTERVALO
    # ============================================================

    "intervalo_luz_cero": {
        "nombre": "ds² = 0 si dx = c₉·dt",
        "categoria": CAT,
        "lhs": _intervalo_luz,
        "rhs": lambda: Fraction(0),
        "pasos": [
            "ds² = c₉² dt² - dx²",
            "= 81 - 81 = 0",
        ],
    },

    # ============================================================
    # ENERGÍA
    # ============================================================

    "energia_reposo_1": {
        "nombre": "E₀(1) = 81",
        "categoria": CAT,
        "lhs": _energia_reposo_1,
        "rhs": lambda: Fraction(81),
        "pasos": ["E₀ = m·c₉² = 1·81"],
    },

    "energia_reposo_5": {
        "nombre": "E₀(5) = 405",
        "categoria": CAT,
        "lhs": _energia_reposo_5,
        "rhs": lambda: Fraction(405),
        "pasos": ["E₀ = m·c₉² = 5·81"],
    },

    # ============================================================
    # SCHWARZSCHILD
    # ============================================================

    "radio_schwarzschild_1": {
        "nombre": "r_s(M=1) = 1/128",
        "categoria": CAT,
        "lhs": _radio_schwarzschild_1,
        "rhs": lambda: Fraction(1, 128),
        "pasos": [
            "r_s = 2·G₉·M / c₉²",
            "= 2·(81/256)·1 / 81",
            "= 162/20736 = 1/128",
        ],
    },

    "radio_schwarzschild_256": {
        "nombre": "r_s(M=256) = 2",
        "categoria": CAT,
        "lhs": _radio_schwarzschild_256,
        "rhs": lambda: Fraction(2),
        "pasos": [
            "= 2·(81/256)·256 / 81",
            "= 2",
        ],
    },

    "velocidad_limite_9": {
        "nombre": "velocidad_limite() = 9",
        "categoria": CAT,
        "lhs": _velocidad_limite,
        "rhs": lambda: Fraction(9),
        "pasos": ["c₉ = 9"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_c_luz_euclidiana": {
        "nombre": "c₉ ≠ velocidad de la luz euclidiana",
        "categoria": CAT,
        "lhs": _c_9,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "c₉ = 9 (helicoidal)",
            "La constante euclidiana es 299792458 m/s (NO usada)",
            "El valor canónico ≠ 1",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_RELATIVIDAD", "CAT"]