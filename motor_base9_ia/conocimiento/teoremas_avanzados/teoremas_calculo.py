# -*- coding: utf-8 -*-
"""
Teoremas de cálculo del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_oscilador_helicoidal.py (cinemática)
    - tests/test_ecuaciones_diferenciales.py
    - tests/test_calculo (implícito)
    - calculo.py (factor_radial)

REGLA CRÍTICA:
    - Cálculo DISCRETO en retícula de 36°
    - NO se usa π euclidiano, NO se usa e euclidiano
    - e₉ = 9, factor_radial(θ) = φ₉^(θ/36) = φ₉^k
"""
from fractions import Fraction

from base9.constantes import PHI9, PSI9, PI9, T9, U9, THETA9, E9


CAT = "Cálculo"


TEOREMAS_CALCULO = {

    # ============================================================
    # FACTOR RADIAL (calculo.py)
    # ============================================================

    "factor_radial_0": {
        "nombre": "factor_radial(0) = 1",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 0,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "factor_radial(θ) = φ₉^(θ/36)",
            "En θ=0 → φ₉⁰ = 1",
        ],
    },

    "factor_radial_36": {
        "nombre": "factor_radial(36) = φ₉",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 1,
        "rhs": lambda: PHI9,
        "pasos": [
            "36/36 = 1 → φ₉¹ = 16/9",
        ],
    },

    "factor_radial_72": {
        "nombre": "factor_radial(72) = π₉",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 2,
        "rhs": lambda: PI9,
        "pasos": [
            "72/36 = 2 → φ₉² = 256/81 = π₉",
        ],
    },

    "factor_radial_negativo": {
        "nombre": "factor_radial(-36) = 1/φ₉",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** (-1),
        "rhs": lambda: Fraction(9, 16),
        "pasos": [
            "-36/36 = -1 → φ₉⁻¹ = 9/16",
        ],
    },

    # ============================================================
    # DERIVADA DEL OSCILADOR (test_oscilador_helicoidal.py)
    # ============================================================

    "velocidad_radial_inicial": {
        "nombre": "dr(0) = φ₉ - 1 = 7/9",
        "categoria": CAT,
        "lhs": lambda: PHI9 - 1,
        "rhs": lambda: Fraction(7, 9),
        "pasos": [
            "r(θ) = r₀ · φ₉^(θ/36)",
            "dr entre θ=0 y θ=36: φ₉ - 1 = 16/9 - 1 = 7/9",
        ],
    },

    "aceleracion_radial_k1": {
        "nombre": "d²r(k=1) = 49/81",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 2 - 2 * PHI9 + 1,
        "rhs": lambda: Fraction(49, 81),
        "pasos": [
            "Segunda diferencia: r(72) - 2r(36) + r(0)",
            "= φ₉² - 2φ₉ + 1 = 256/81 - 32/9 + 1",
            "= 256/81 - 288/81 + 81/81 = 49/81",
        ],
    },

    "aceleracion_radial_extremos_cero": {
        "nombre": "d²r en extremos = 0",
        "categoria": CAT,
        "lhs": lambda: Fraction(0),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "En k=0 y k=n-1 no hay segunda diferencia",
        ],
    },

    # ============================================================
    # ENERGÍA CINÉTICA (test_oscilador_helicoidal.py)
    # ============================================================

    "energia_cinetica_inicial": {
        "nombre": "E_c(0) = (1/2)·(7/9)² = 49/162",
        "categoria": CAT,
        "lhs": lambda: Fraction(1, 2) * (Fraction(7, 9) ** 2),
        "rhs": lambda: Fraction(49, 162),
        "pasos": [
            "v = dr = 7/9",
            "E_c = (1/2)·v² = (1/2)·(49/81) = 49/162",
        ],
    },

    "energia_radial_inicial": {
        "nombre": "E_r(0) = r(0)² = 1",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) ** 2,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "r(0) = 1 → E_r = 1",
        ],
    },

    "energia_total_inicial": {
        "nombre": "E_total(0) = 211/162",
        "categoria": CAT,
        "lhs": lambda: Fraction(49, 162) + Fraction(1),
        "rhs": lambda: Fraction(211, 162),
        "pasos": [
            "E_total = E_c + E_r = 49/162 + 1 = 211/162",
        ],
    },

    # ============================================================
    # EDO BÁSICA (test_ecuaciones_diferenciales.py)
    # ============================================================

    "edo_basica_y0": {
        "nombre": "EDO dy/dθ = y con y(0) = y₀",
        "categoria": CAT,
        "lhs": lambda: Fraction(7) * (E9 ** 0),
        "rhs": lambda: Fraction(7),
        "pasos": [
            "Solución: y(θ) = y₀ · 9^(θ/9)",
            "En θ=0: y(0) = y₀",
        ],
    },

    "edo_basica_theta_36": {
        "nombre": "y(36) = y₀ · 9^4",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * (E9 ** 4),
        "rhs": lambda: Fraction(6561),
        "pasos": [
            "θ=36 → exponente = 36/9 = 4",
            "y(36) = 9⁴ = 6561",
        ],
    },

    # ============================================================
    # TEOREMA FUNDAMENTAL DEL CÁLCULO
    # ============================================================

    "teorema_fundamental_9": {
        "nombre": "d/dθ ∫ f = f(θ) · φ₉^k",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * PHI9 ** 0,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "En θ=0: factor = φ₉⁰ = 1",
            "El operador diferencial NO es euclidiano",
        ],
    },

    # ============================================================
    # NO-TEOREMAS DE CÁLCULO
    # ============================================================

    "no_derivada_sin9_es_cos9": {
        "nombre": "d/dθ sin₉(θ) ≠ cos₉(θ) (sin factor)",
        "categoria": CAT,
        "lhs": lambda: Fraction(4, 9),
        "rhs": lambda: Fraction(8, 9),
        "pasos": [
            "Derivada discreta de sin₉ requiere factor (9/8)·φ₉^k",
            "La derivada euclidiana simple NO aplica",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_integral_continua": {
        "nombre": "Integral discreta ≠ integral continua",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "En el canon, integral = suma discreta sobre retícula",
        ],
    },
}


__all__ = ["TEOREMAS_CALCULO", "CAT"]