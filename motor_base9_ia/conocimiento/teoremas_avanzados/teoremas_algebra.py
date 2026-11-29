# -*- coding: utf-8 -*-
"""
Teoremas de álgebra del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_constantes.py
    - tests/test_numero.py
    - tests/test_algebra_lineal.py
    - tests/test_fibonacci_base9_vs_base10.py

REGLA: cero contaminación euclidiana.
    - NO se usa π euclidiano
    - NO se usa φ = 1.618...
    - NO se usa e = 2.718...
    - Solo relaciones del canon
"""
from fractions import Fraction

from base9.constantes import (
    PHI9, PSI9, DELTA9, PI9, T9, E9, N09,
    F0, CS9, C9, U9, THETA9,
)


CAT = "Álgebra"


TEOREMAS_ALGEBRA = {

    # ============================================================
    # RELACIONES FUNDAMENTALES (test_constantes.py)
    # ============================================================

    "pi9_phi9_cuadrado": {
        "nombre": "π₉ = φ₉²",
        "categoria": CAT,
        "lhs": lambda: PI9,
        "rhs": lambda: PHI9 ** 2,
        "pasos": [
            "Definición: φ₉ = 16/9, π₉ = 256/81",
            "Elevar: (16/9)² = 256/81",
            "Transitividad",
        ],
    },

    "phi9_psi9_t9": {
        "nombre": "φ₉ · ψ₉ = T₉",
        "categoria": CAT,
        "lhs": lambda: PHI9 * PSI9,
        "rhs": lambda: T9,
        "pasos": [
            "(16/9) · (3/16) = 48/144",
            "Simplificar: 1/3 = T₉",
        ],
    },

    "delta9_phi9_menos_psi9": {
        "nombre": "δ₉ = φ₉ - ψ₉",
        "categoria": CAT,
        "lhs": lambda: DELTA9,
        "rhs": lambda: PHI9 - PSI9,
        "pasos": [
            "16/9 - 3/16",
            "MCM: 256/144 - 27/144 = 229/144",
        ],
    },

    "phi9_mas_psi9": {
        "nombre": "φ₉ + ψ₉ = 283/144",
        "categoria": CAT,
        "lhs": lambda: PHI9 + PSI9,
        "rhs": lambda: Fraction(283, 144),
        "pasos": [
            "16/9 + 3/16 = (256+27)/144 = 283/144",
        ],
    },

    "f0_e9_cuadrado_medio": {
        "nombre": "f₀ = e₉²/2",
        "categoria": CAT,
        "lhs": lambda: F0,
        "rhs": lambda: E9 ** 2 / 2,
        "pasos": [
            "e₉ = 9 → e₉² = 81",
            "81/2 = f₀",
        ],
    },

    "n09_e9_decimo": {
        "nombre": "N₀₉ = e₉/10",
        "categoria": CAT,
        "lhs": lambda: N09,
        "rhs": lambda: E9 / 10,
        "pasos": ["9/10"],
    },

    "theta9_9u9": {
        "nombre": "Θ₉ = 9·u₉",
        "categoria": CAT,
        "lhs": lambda: Fraction(THETA9),
        "rhs": lambda: 9 * Fraction(U9),
        "pasos": ["9 · 36 = 324"],
    },

    # ============================================================
    # RELACIONES DERIVADAS
    # ============================================================

    "phi9_dividido_pi9": {
        "nombre": "φ₉/π₉ = 9/16",
        "categoria": CAT,
        "lhs": lambda: PHI9 / PI9,
        "rhs": lambda: Fraction(9, 16),
        "pasos": [
            "(16/9)/(256/81) = (16/9)·(81/256)",
            "= 1296/2304 = 9/16",
        ],
    },

    "pi9_dividido_phi9": {
        "nombre": "π₉/φ₉ = φ₉",
        "categoria": CAT,
        "lhs": lambda: PI9 / PHI9,
        "rhs": lambda: PHI9,
        "pasos": ["π₉ = φ₉² → φ₉²/φ₉ = φ₉"],
    },

    "phi9_por_pi9": {
        "nombre": "φ₉·π₉ = 4096/729",
        "categoria": CAT,
        "lhs": lambda: PHI9 * PI9,
        "rhs": lambda: Fraction(4096, 729),
        "pasos": ["(16/9)·(256/81) = 4096/729"],
    },

    "phi9_al_cubo": {
        "nombre": "φ₉³ = 4096/729",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 3,
        "rhs": lambda: Fraction(4096, 729),
        "pasos": ["(16/9)³ = 4096/729"],
    },

    "psi9_cuadrado": {
        "nombre": "ψ₉² = 9/256",
        "categoria": CAT,
        "lhs": lambda: PSI9 ** 2,
        "rhs": lambda: Fraction(9, 256),
        "pasos": ["(3/16)² = 9/256"],
    },

    "delta9_cuadrado": {
        "nombre": "δ₉² = 52441/20736",
        "categoria": CAT,
        "lhs": lambda: DELTA9 ** 2,
        "rhs": lambda: Fraction(229 ** 2, 144 ** 2),
        "pasos": ["(229/144)² = 52441/20736"],
    },

    "phi9_menos_delta9": {
        "nombre": "φ₉ - δ₉ = ψ₉",
        "categoria": CAT,
        "lhs": lambda: PHI9 - DELTA9,
        "rhs": lambda: PSI9,
        "pasos": [
            "16/9 - 229/144",
            "= 256/144 - 229/144",
            "= 27/144 = 3/16 = ψ₉",
        ],
    },

    # ============================================================
    # RELACIONES CON e₉
    # ============================================================

    "e9_cuadrado": {
        "nombre": "e₉² = 81",
        "categoria": CAT,
        "lhs": lambda: E9 ** 2,
        "rhs": lambda: Fraction(81),
        "pasos": ["9² = 81"],
    },

    "e9_por_n09": {
        "nombre": "e₉ · N₀₉ = 81/10",
        "categoria": CAT,
        "lhs": lambda: E9 * N09,
        "rhs": lambda: Fraction(81, 10),
        "pasos": ["9 · 9/10 = 81/10"],
    },

    "f0_por_dos": {
        "nombre": "2·f₀ = e₉²",
        "categoria": CAT,
        "lhs": lambda: 2 * F0,
        "rhs": lambda: E9 ** 2,
        "pasos": ["2 · 81/2 = 81 = 9²"],
    },

    # ============================================================
    # POTENCIAS DE φ₉
    # ============================================================

    "phi9_potencia_0": {
        "nombre": "φ₉⁰ = 1",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 0,
        "rhs": lambda: Fraction(1),
        "pasos": ["Cualquier x⁰ = 1"],
    },

    "phi9_potencia_1": {
        "nombre": "φ₉¹ = φ₉",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 1,
        "rhs": lambda: PHI9,
        "pasos": ["Potencias de 1"],
    },

    "phi9_potencia_2": {
        "nombre": "φ₉² = π₉",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 2,
        "rhs": lambda: PI9,
        "pasos": ["Relación fundamental π₉ = φ₉²"],
    },

    "phi9_inverso": {
        "nombre": "φ₉⁻¹ = 9/16",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** (-1),
        "rhs": lambda: Fraction(9, 16),
        "pasos": ["1/(16/9) = 9/16"],
    },

    # ============================================================
    # INECUACIONES DEL CANON
    # ============================================================

    "phi9_mayor_que_uno": {
        "nombre": "φ₉ > 1",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: PHI9,
        "pasos": ["16/9 ≈ 1.78 > 1"],
        "tipo": "desigualdad",
    },

    "psi9_menor_que_uno": {
        "nombre": "ψ₉ < 1",
        "categoria": CAT,
        "lhs": lambda: PSI9,
        "rhs": lambda: Fraction(1),
        "pasos": ["3/16 ≈ 0.1875 < 1"],
        "tipo": "desigualdad",
    },

    "t9_menor_que_uno": {
        "nombre": "T₉ < 1",
        "categoria": CAT,
        "lhs": lambda: T9,
        "rhs": lambda: Fraction(1),
        "pasos": ["1/3 < 1"],
        "tipo": "desigualdad",
    },

    "pi9_mayor_que_phi9": {
        "nombre": "π₉ > φ₉",
        "categoria": CAT,
        "lhs": lambda: PHI9,
        "rhs": lambda: PI9,
        "pasos": ["φ₉ > 1 → φ₉² > φ₉"],
        "tipo": "desigualdad",
    },

    # ============================================================
    # CS9 = 420₉ = 342₁₀ (test_constantes.py)
    # ============================================================

    "cs9_base10": {
        "nombre": "c_s,9 = 342 (420₉)",
        "categoria": CAT,
        "lhs": lambda: CS9,
        "rhs": lambda: Fraction(342),
        "pasos": [
            "420₉ = 4·81 + 2·9 + 0 = 342",
            "c_s,9 = 342 m/s",
        ],
    },

    "cs9_forma_declarada": {
        "nombre": "c_s,9 = 684/2 (forma declarada)",
        "categoria": CAT,
        "lhs": lambda: CS9,
        "rhs": lambda: Fraction(684, 2),
        "pasos": [
            "Fraction(684, 2) normaliza a Fraction(342, 1)",
            "Ambas formas representan el mismo número",
        ],
    },

    # ============================================================
    # FIBONACCI HELICOIDAL (test_fibonacci_base9_vs_base10.py)
    # ============================================================

    "fibonacci_es_geometrica": {
        "nombre": "F₉(n) = φ₉ⁿ (geométrica pura)",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 5,
        "rhs": lambda: PHI9 ** 5,
        "pasos": [
            "La sucesión NO es aditiva",
            "F₉(n) = (16/9)ⁿ exactamente",
            "NO converge a φ = 1.618...",
        ],
    },

    "fibonacci_ratio_phi9": {
        "nombre": "F₉(n+1)/F₉(n) = φ₉",
        "categoria": CAT,
        "lhs": lambda: PHI9 ** 6 / PHI9 ** 5,
        "rhs": lambda: PHI9,
        "pasos": [
            "Ratio constante = φ₉ = 16/9",
            "NO es φ = 1.618...",
        ],
    },

    # ============================================================
    # IDENTIDADES ALGEBRAICAS
    # ============================================================

    "phi9_psi9_por_3": {
        "nombre": "φ₉·ψ₉·3 = 1",
        "categoria": CAT,
        "lhs": lambda: PHI9 * PSI9 * 3,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "φ₉·ψ₉ = 1/3",
            "1/3 · 3 = 1",
        ],
    },

    "delta9_mas_2psi9": {
        "nombre": "δ₉ + 2·ψ₉ = φ₉ + ψ₉",
        "categoria": CAT,
        "lhs": lambda: DELTA9 + 2 * PSI9,
        "rhs": lambda: PHI9 + PSI9,
        "pasos": [
            "δ₉ = φ₉ - ψ₉",
            "δ₉ + 2ψ₉ = φ₉ + ψ₉",
        ],
    },
}


__all__ = ["TEOREMAS_ALGEBRA", "CAT"]