# -*- coding: utf-8 -*-
"""
Teoremas de física del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_fisica.py
    - tests/test_electronica.py
    - tests/test_termodinamica.py
    - tests/test_relatividad.py

REGLA CRÍTICA:
    - c_s,9 = CS9 = 342 m/s = 420₉
    - c₉ = 9 (velocidad de la luz helicoidal)
    - G₉ = 81/256 (constante gravitacional)
    - R₉ = K_B,9 = 81/16 (gases y Boltzmann)
    - ℏ₉ = 81/16 (Dirac)
    - NO se usa 299792458 en código ejecutable
"""
from fractions import Fraction

from base9.constantes import PHI9, PI9, T9, E9, U9, THETA9, F0, CS9, C9


CAT = "Física"


# ============================================================
# CONSTANTES FÍSICAS DEL CANON
# ============================================================

H9_FIS = Fraction(81, 16)      # Planck helicoidal
G9_FIS = Fraction(81, 256)     # Gravitacional
ALPHA9_FIS = Fraction(8, 121)  # Estructura fina
KB9_FIS = Fraction(81, 16)     # Boltzmann
R9_FIS = Fraction(81, 16)      # Gases
SIGMA9_FIS = Fraction(9, 8)    # Stefan-Boltzmann


TEOREMAS_FISICA = {

    # ============================================================
    # CONSTANTES FUNDAMENTALES
    # ============================================================

    "cs9_base10": {
        "nombre": "c_s,9 = 342 m/s = 420₉",
        "categoria": CAT,
        "lhs": lambda: CS9,
        "rhs": lambda: Fraction(342),
        "pasos": [
            "420₉ = 4·81 + 2·9 + 0 = 342",
            "Velocidad del sonido helicoidal",
        ],
    },

    "c9_velocidad_luz": {
        "nombre": "c₉ = 9",
        "categoria": CAT,
        "lhs": lambda: Fraction(C9),
        "rhs": lambda: Fraction(9),
        "pasos": [
            "c₉ = 9 (NO 299792458 m/s)",
        ],
    },

    "hbar9": {
        "nombre": "ℏ₉ = 81/16",
        "categoria": CAT,
        "lhs": lambda: H9_FIS,
        "rhs": lambda: Fraction(81, 16),
        "pasos": [
            "Constante de Dirac helicoidal",
        ],
    },

    "g9_gravitacional": {
        "nombre": "G₉ = 81/256",
        "categoria": CAT,
        "lhs": lambda: G9_FIS,
        "rhs": lambda: Fraction(81, 256),
        "pasos": [
            "Constante gravitacional helicoidal",
        ],
    },

    "alpha9_estructura_fina": {
        "nombre": "α₉ = 8/121",
        "categoria": CAT,
        "lhs": lambda: ALPHA9_FIS,
        "rhs": lambda: Fraction(8, 121),
        "pasos": [
            "Constante de estructura fina helicoidal",
        ],
    },

    "r9_gases": {
        "nombre": "R₉ = 81/16",
        "categoria": CAT,
        "lhs": lambda: R9_FIS,
        "rhs": lambda: Fraction(81, 16),
        "pasos": [
            "Constante de gases helicoidal",
            "Coincide con ℏ₉ y K_B,9",
        ],
    },

    "kb9_boltzmann": {
        "nombre": "K_B,9 = 81/16",
        "categoria": CAT,
        "lhs": lambda: KB9_FIS,
        "rhs": lambda: Fraction(81, 16),
        "pasos": [
            "Coincide con R₉ y ℏ₉ en el canon",
        ],
    },

    "f0_frecuencia": {
        "nombre": "f₀ = 81/2 = 40.5 Hz",
        "categoria": CAT,
        "lhs": lambda: F0,
        "rhs": lambda: Fraction(81, 2),
        "pasos": [
            "Frecuencia fundamental (nota MI)",
        ],
    },

    "sigma9_stefan": {
        "nombre": "σ₉ = 9/8",
        "categoria": CAT,
        "lhs": lambda: SIGMA9_FIS,
        "rhs": lambda: Fraction(9, 8),
        "pasos": [
            "Constante de Stefan-Boltzmann helicoidal",
        ],
    },

    # ============================================================
    # ENERGÍA EN REPOSO
    # ============================================================

    "energia_reposo_9": {
        "nombre": "E₀ = m·c₉² = m·81",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * (Fraction(9) ** 2),
        "rhs": lambda: Fraction(81),
        "pasos": [
            "E₀ = m · c₉² = 1 · 9² = 81",
        ],
    },

    "energia_reposo_m5": {
        "nombre": "E₀(5) = 5·81 = 405",
        "categoria": CAT,
        "lhs": lambda: Fraction(5) * Fraction(81),
        "rhs": lambda: Fraction(405),
        "pasos": [
            "E₀ = m · c₉² = 5 · 81 = 405",
        ],
    },

    # ============================================================
    # RELATIVIDAD
    # ============================================================

    "gamma_cuadrado_v_cero": {
        "nombre": "γ²(v=0) = 1",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) / (1 - Fraction(0)),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "γ² = 1/(1 - v²/c₉²)",
            "v=0 → γ² = 1",
        ],
    },

    "gamma_cuadrado_v_3": {
        "nombre": "γ²(v=3) = 9/8",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) / (1 - Fraction(3) ** 2 / Fraction(9) ** 2),
        "rhs": lambda: Fraction(9, 8),
        "pasos": [
            "v=3, c₉=9",
            "γ² = 1/(1 - 1/9) = 1/(8/9) = 9/8",
        ],
    },

    "intervalo_luz": {
        "nombre": "ds² = 0 si dx = c₉·dt",
        "categoria": CAT,
        "lhs": lambda: Fraction(9) ** 2 - Fraction(9) ** 2,
        "rhs": lambda: Fraction(0),
        "pasos": [
            "ds² = c₉² dt² - dx²",
            "Si dx = c₉ dt: ds² = c₉²dt² - c₉²dt² = 0",
        ],
    },

    # ============================================================
    # TERMODINÁMICA
    # ============================================================

    "tercera_ley_helicoidal": {
        "nombre": "S → 0₉ = 1 (NO 0)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "En el canon, S → 0₉ = 1 cuando T → 0",
            "NO es S → 0 (euclidiano)",
        ],
    },

    "primera_ley_9": {
        "nombre": "ΔU = Q - W",
        "categoria": CAT,
        "lhs": lambda: Fraction(10) - Fraction(3),
        "rhs": lambda: Fraction(7),
        "pasos": [
            "Primera ley: Q=10, W=3 → ΔU=7",
        ],
    },

    # ============================================================
    # ELECTRÓNICA
    # ============================================================

    "ley_ohm_9": {
        "nombre": "V = I·R",
        "categoria": CAT,
        "lhs": lambda: Fraction(2) * Fraction(3),
        "rhs": lambda: Fraction(6),
        "pasos": [
            "V = I·R = 2·3 = 6",
        ],
    },

    "filtro_rc_pasa_bajos": {
        "nombre": "f_c = 1/(2·π₉·R·C)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) / (2 * PI9 * Fraction(1) * Fraction(1)),
        "rhs": lambda: Fraction(1) / (2 * PI9),
        "pasos": [
            "R=1, C=1: f_c = 1/(2π₉)",
        ],
    },

    "resonancia_lc_cuadrado": {
        "nombre": "ω₀² = 1/(L·C)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) / (Fraction(2) * Fraction(3)),
        "rhs": lambda: Fraction(1, 6),
        "pasos": [
            "L=2, C=3: ω₀² = 1/6",
        ],
    },

    # ============================================================
    # ACÚSTICA
    # ============================================================

    "longitud_onda_f1": {
        "nombre": "λ₉(f=1) = CS9 = 342",
        "categoria": CAT,
        "lhs": lambda: Fraction(CS9) / Fraction(1),
        "rhs": lambda: Fraction(342),
        "pasos": [
            "λ = c_s,9 / f",
            "f=1 → λ = 342",
        ],
    },

    "longitud_onda_f2": {
        "nombre": "λ₉(f=2) = 171",
        "categoria": CAT,
        "lhs": lambda: Fraction(CS9) / Fraction(2),
        "rhs": lambda: Fraction(171),
        "pasos": [
            "f=2 → λ = 342/2 = 171",
        ],
    },

    "impedancia_aire_9": {
        "nombre": "Z_aire = ρ·c_s,9 = 342",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * Fraction(CS9),
        "rhs": lambda: Fraction(342),
        "pasos": [
            "ρ = 1, c_s,9 = 342",
            "Z_aire = 342 m/s",
        ],
    },

    "intensidad_acustica_9": {
        "nombre": "I₉(1,1) = 1/(2·CS9) = 1/684",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) ** 2 / (2 * Fraction(1) * Fraction(CS9)),
        "rhs": lambda: Fraction(1, 684),
        "pasos": [
            "I = p²/(2·ρ·c_s,9)",
            "p=1, ρ=1, c_s=342 → I = 1/684",
        ],
    },

    # ============================================================
    # NO-TEOREMAS FÍSICOS
    # ============================================================

    "no_c_luz_euclidiana": {
        "nombre": "c₉ ≠ velocidad de la luz euclidiana",
        "categoria": CAT,
        "lhs": lambda: Fraction(C9),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "c₉ = 9 (helicoidal)",
            "La constante euclidiana es 299792458 m/s (NO usada)",
            "El valor canónico ≠ 1",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_cero_absoluto": {
        "nombre": "0₉ ≠ 0",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "En el canon 0₉ = 1 (ausencia de cero absoluto)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_big_g_9_8": {
        "nombre": "g₉ ≠ 9.8 (euclidiano)",
        "categoria": CAT,
        "lhs": lambda: Fraction(81, 10),
        "rhs": lambda: Fraction(98, 10),
        "pasos": [
            "g₉ = 81/10 = 8.1 (helicoidal)",
            "NO es 9.8 (euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    # ============================================================
    # MECÁNICA
    # ============================================================

    "momento_angular_inicial": {
        "nombre": "L(0) = r²·u₉ = 36",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) ** 2 * Fraction(U9),
        "rhs": lambda: Fraction(36),
        "pasos": [
            "L = r²·u₉ con u₉=36",
            "En r=1: L = 36",
        ],
    },

    "energia_cinetica_mecanica": {
        "nombre": "E_c = (1/2)·m·v²·φ₉^k",
        "categoria": CAT,
        "lhs": lambda: Fraction(1, 2) * Fraction(1) * Fraction(1) ** 2 * PHI9 ** 1,
        "rhs": lambda: Fraction(1, 2) * PHI9,
        "pasos": [
            "E_c con factor φ₉^k",
            "k=1: E_c = (1/2)·φ₉",
        ],
    },
}


__all__ = ["TEOREMAS_FISICA", "CAT"]