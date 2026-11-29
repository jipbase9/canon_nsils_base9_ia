# -*- coding: utf-8 -*-
"""
Teoremas de trigonometría del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_trigonometria.py (contenido real)
    - tests/test_oscilador_helicoidal.py
    - tests/test_frecuencia.py

REGLA CRÍTICA:
    - La identidad pitagórica NO es 1, es 80/81
    - NO se usa sin/cos euclidianos
    - NO existe fórmula de doble ángulo de tipo euclidiano
    - Solo tabla del canon y relaciones verificadas
"""
from fractions import Fraction

from base9.constantes import PHI9, PI9, THETA9, U9, T9


CAT = "Trigonometría"


# ============================================================
# TABLA CANÓNICA (extraída de trigonometria.py)
# ============================================================

SIN9_0 = Fraction(0)
SIN9_36 = Fraction(4, 9)
SIN9_72 = Fraction(8, 9)
SIN9_108 = Fraction(4, 9)
SIN9_144 = Fraction(0)
SIN9_180 = Fraction(-8, 9)
SIN9_216 = Fraction(-4, 9)
SIN9_252 = Fraction(-4, 9)
SIN9_288 = Fraction(8, 9)
SIN9_324 = Fraction(0)

COS9_0 = Fraction(8, 9)
COS9_36 = Fraction(8, 9)
COS9_72 = Fraction(4, 9)
COS9_108 = Fraction(-4, 9)
COS9_144 = Fraction(-8, 9)
COS9_180 = Fraction(-4, 9)
COS9_216 = Fraction(4, 9)
COS9_252 = Fraction(-8, 9)
COS9_288 = Fraction(4, 9)
COS9_324 = Fraction(8, 9)


TEOREMAS_TRIGONOMETRIA = {

    # ============================================================
    # VALORES FUNDAMENTALES sin₉
    # ============================================================

    "sin9_0": {
        "nombre": "sin₉(0) = 0",
        "categoria": CAT,
        "lhs": lambda: SIN9_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["Tabla del canon"],
    },

    "sin9_36": {
        "nombre": "sin₉(36) = 4/9",
        "categoria": CAT,
        "lhs": lambda: SIN9_36,
        "rhs": lambda: Fraction(4, 9),
        "pasos": ["Tabla del canon"],
    },

    "sin9_72": {
        "nombre": "sin₉(72) = 8/9",
        "categoria": CAT,
        "lhs": lambda: SIN9_72,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["Tabla del canon"],
    },

    "sin9_108": {
        "nombre": "sin₉(108) = 4/9",
        "categoria": CAT,
        "lhs": lambda: SIN9_108,
        "rhs": lambda: Fraction(4, 9),
        "pasos": ["Simetría"],
    },

    "sin9_144": {
        "nombre": "sin₉(144) = 0",
        "categoria": CAT,
        "lhs": lambda: SIN9_144,
        "rhs": lambda: Fraction(0),
        "pasos": ["Simetría sin₉(144) = sin₉(0)"],
    },

    "sin9_180": {
        "nombre": "sin₉(180) = -8/9",
        "categoria": CAT,
        "lhs": lambda: SIN9_180,
        "rhs": lambda: Fraction(-8, 9),
        "pasos": ["Cruce por cero negativo"],
    },

    "sin9_216": {
        "nombre": "sin₉(216) = -4/9",
        "categoria": CAT,
        "lhs": lambda: SIN9_216,
        "rhs": lambda: Fraction(-4, 9),
        "pasos": ["Antisimetría"],
    },

    "sin9_252": {
        "nombre": "sin₉(252) = -4/9",
        "categoria": CAT,
        "lhs": lambda: SIN9_252,
        "rhs": lambda: Fraction(-4, 9),
        "pasos": ["Antisimetría"],
    },

    "sin9_288": {
        "nombre": "sin₉(288) = 8/9",
        "categoria": CAT,
        "lhs": lambda: SIN9_288,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["Simetría"],
    },

    "sin9_324": {
        "nombre": "sin₉(324) = 0 (cierre)",
        "categoria": CAT,
        "lhs": lambda: SIN9_324,
        "rhs": lambda: Fraction(0),
        "pasos": ["Cierre del ciclo: sin₉(324) = sin₉(0)"],
    },

    # ============================================================
    # VALORES FUNDAMENTALES cos₉
    # ============================================================

    "cos9_0": {
        "nombre": "cos₉(0) = 8/9",
        "categoria": CAT,
        "lhs": lambda: COS9_0,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["Tabla del canon"],
    },

    "cos9_36": {
        "nombre": "cos₉(36) = 8/9",
        "categoria": CAT,
        "lhs": lambda: COS9_36,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["Tabla del canon"],
    },

    "cos9_72": {
        "nombre": "cos₉(72) = 4/9",
        "categoria": CAT,
        "lhs": lambda: COS9_72,
        "rhs": lambda: Fraction(4, 9),
        "pasos": ["Tabla del canon"],
    },

    "cos9_108": {
        "nombre": "cos₉(108) = -4/9",
        "categoria": CAT,
        "lhs": lambda: COS9_108,
        "rhs": lambda: Fraction(-4, 9),
        "pasos": ["Tabla"],
    },

    "cos9_144": {
        "nombre": "cos₉(144) = -8/9",
        "categoria": CAT,
        "lhs": lambda: COS9_144,
        "rhs": lambda: Fraction(-8, 9),
        "pasos": ["Tabla"],
    },

    "cos9_180": {
        "nombre": "cos₉(180) = -4/9",
        "categoria": CAT,
        "lhs": lambda: COS9_180,
        "rhs": lambda: Fraction(-4, 9),
        "pasos": ["Tabla"],
    },

    "cos9_216": {
        "nombre": "cos₉(216) = 4/9",
        "categoria": CAT,
        "lhs": lambda: COS9_216,
        "rhs": lambda: Fraction(4, 9),
        "pasos": ["Simetría"],
    },

    "cos9_252": {
        "nombre": "cos₉(252) = -8/9",
        "categoria": CAT,
        "lhs": lambda: COS9_252,
        "rhs": lambda: Fraction(-8, 9),
        "pasos": ["Simetría"],
    },

    "cos9_288": {
        "nombre": "cos₉(288) = 4/9",
        "categoria": CAT,
        "lhs": lambda: COS9_288,
        "rhs": lambda: Fraction(4, 9),
        "pasos": ["Simetría"],
    },

    "cos9_324": {
        "nombre": "cos₉(324) = 8/9 (cierre)",
        "categoria": CAT,
        "lhs": lambda: COS9_324,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["Cierre: cos₉(324) = cos₉(0)"],
    },

    # ============================================================
    # IDENTIDAD PITAGÓRICA DEL CANON (NO es 1)
    # ============================================================

    "identidad_pitagorica_36": {
        "nombre": "sin₉²(36) + cos₉²(36) = 80/81",
        "categoria": CAT,
        "lhs": lambda: SIN9_36 ** 2 + COS9_36 ** 2,
        "rhs": lambda: Fraction(80, 81),
        "pasos": [
            "(4/9)² + (8/9)² = 16/81 + 64/81 = 80/81",
            "NO es 1 (identidad euclidiana)",
            "80/81 es la firma helicoidal",
        ],
    },

    "identidad_pitagorica_72": {
        "nombre": "sin₉²(72) + cos₉²(72) = 80/81",
        "categoria": CAT,
        "lhs": lambda: SIN9_72 ** 2 + COS9_72 ** 2,
        "rhs": lambda: Fraction(80, 81),
        "pasos": ["(8/9)² + (4/9)² = 80/81"],
    },

    "identidad_pitagorica_0": {
        "nombre": "sin₉²(0) + cos₉²(0) = 64/81",
        "categoria": CAT,
        "lhs": lambda: SIN9_0 ** 2 + COS9_0 ** 2,
        "rhs": lambda: Fraction(64, 81),
        "pasos": [
            "0² + (8/9)² = 64/81",
            "Otro valor distinto de 80/81",
        ],
    },

    # ============================================================
    # PERIODICIDAD
    # ============================================================

    "periodicidad_sin9_324": {
        "nombre": "sin₉(θ + 324) = sin₉(θ)",
        "categoria": CAT,
        "lhs": lambda: SIN9_324,
        "rhs": lambda: SIN9_0,
        "pasos": [
            "Ciclo: Θ₉ = 324° (NO 360°)",
            "sin₉(324) = sin₉(0) = 0",
        ],
    },

    "periodicidad_cos9_324": {
        "nombre": "cos₉(θ + 324) = cos₉(θ)",
        "categoria": CAT,
        "lhs": lambda: COS9_324,
        "rhs": lambda: COS9_0,
        "pasos": [
            "Ciclo: Θ₉ = 324°",
            "cos₉(324) = cos₉(0) = 8/9",
        ],
    },

    # ============================================================
    # RELACIONES ENTRE sin₉ Y cos₉
    # ============================================================

    "sin9_36_mas_cos9_36": {
        "nombre": "sin₉(36) + cos₉(36) = 4/3",
        "categoria": CAT,
        "lhs": lambda: SIN9_36 + COS9_36,
        "rhs": lambda: Fraction(4, 3),
        "pasos": ["4/9 + 8/9 = 12/9 = 4/3"],
    },

    "sin9_36_por_cos9_36": {
        "nombre": "sin₉(36)·cos₉(36) = 32/81",
        "categoria": CAT,
        "lhs": lambda: SIN9_36 * COS9_36,
        "rhs": lambda: Fraction(32, 81),
        "pasos": ["(4/9)·(8/9) = 32/81"],
    },

    "sin9_36_igual_cos9_72": {
        "nombre": "sin₉(36) = cos₉(72)",
        "categoria": CAT,
        "lhs": lambda: SIN9_36,
        "rhs": lambda: COS9_72,
        "pasos": ["4/9 = 4/9", "Complementariedad"],
    },

    "sin9_72_igual_cos9_36": {
        "nombre": "sin₉(72) = cos₉(36)",
        "categoria": CAT,
        "lhs": lambda: SIN9_72,
        "rhs": lambda: COS9_36,
        "pasos": ["8/9 = 8/9"],
    },

    # ============================================================
    # DUPLICACIÓN DEL ÍNDICE (reemplaza "doble_angulo" euclidiano)
    # ============================================================

    "duplicacion_sin9_36": {
        "nombre": "sin₉(72) = 2·sin₉(36)",
        "categoria": CAT,
        "lhs": lambda: SIN9_72,
        "rhs": lambda: 2 * SIN9_36,
        "pasos": [
            "sin₉(72) = 8/9",
            "2·sin₉(36) = 2·(4/9) = 8/9",
            "Verificado: son iguales",
            "NOTA: esto NO es la fórmula euclidiana del doble ángulo",
        ],
    },

    # ============================================================
    # COMPLEMENTARIEDAD (relaciones verificadas del canon)
    # ============================================================

    "complementariedad_sin36_cos72": {
        "nombre": "sin₉(36) = cos₉(72)",
        "categoria": CAT,
        "lhs": lambda: SIN9_36,
        "rhs": lambda: COS9_72,
        "pasos": [
            "sin₉(36) = 4/9",
            "cos₉(72) = 4/9",
            "Complementariedad: sin₉(θ) = cos₉(108 - θ)",
        ],
    },

    "complementariedad_sin72_cos36": {
        "nombre": "sin₉(72) = cos₉(36)",
        "categoria": CAT,
        "lhs": lambda: SIN9_72,
        "rhs": lambda: COS9_36,
        "pasos": [
            "sin₉(72) = 8/9",
            "cos₉(36) = 8/9",
            "Complementariedad verificada",
        ],
    },

    # ============================================================
    # RELACIONES CON φ₉
    # ============================================================

    "sin9_36_por_phi9": {
        "nombre": "sin₉(36)·φ₉ = 64/81",
        "categoria": CAT,
        "lhs": lambda: SIN9_36 * PHI9,
        "rhs": lambda: Fraction(64, 81),
        "pasos": ["(4/9)·(16/9) = 64/81"],
    },

    "cos9_36_por_psi9": {
        "nombre": "cos₉(36)·ψ₉ = 1/6",
        "categoria": CAT,
        "lhs": lambda: COS9_36 * Fraction(3, 16),
        "rhs": lambda: Fraction(1, 6),
        "pasos": ["(8/9)·(3/16) = 24/144 = 1/6"],
    },

    # ============================================================
    # RELACIONES CON u₉
    # ============================================================

    "sin9_u9": {
        "nombre": "sin₉(u₉) = 4/9",
        "categoria": CAT,
        "lhs": lambda: SIN9_36,
        "rhs": lambda: Fraction(4, 9),
        "pasos": ["u₉ = 36° → sin₉(36) = 4/9"],
    },

    "cos9_u9": {
        "nombre": "cos₉(u₉) = 8/9",
        "categoria": CAT,
        "lhs": lambda: COS9_36,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["u₉ = 36° → cos₉(36) = 8/9"],
    },

    # ============================================================
    # NO-TEOREMAS (relaciones euclidianas que NO aplican)
    # ============================================================

    "no_doble_angulo_sin_euclidiano": {
        "nombre": "sin₉(72) ≠ 2·sin₉(36)·cos₉(36)",
        "categoria": CAT,
        "lhs": lambda: SIN9_72,
        "rhs": lambda: 2 * SIN9_36 * COS9_36,
        "pasos": [
            "sin₉(72) = 8/9 = 72/81",
            "2·sin₉(36)·cos₉(36) = 2·(4/9)·(8/9) = 64/81",
            "72/81 ≠ 64/81",
            "La fórmula euclidiana sin(2θ) = 2sin(θ)cos(θ)",
            "NO aplica en el canon Base 9 (identidad pitagórica ≠ 1)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_doble_angulo_cos_euclidiano": {
        "nombre": "cos₉(72) ≠ cos₉²(36) - sin₉²(36)",
        "categoria": CAT,
        "lhs": lambda: COS9_72,
        "rhs": lambda: COS9_36 ** 2 - SIN9_36 ** 2,
        "pasos": [
            "cos₉(72) = 4/9 = 36/81",
            "cos₉²(36) - sin₉²(36) = 64/81 - 16/81 = 48/81",
            "36/81 ≠ 48/81",
            "La fórmula euclidiana cos(2θ) = cos²(θ) - sin²(θ)",
            "NO aplica en el canon Base 9",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    # ============================================================
    # FRECUENCIA Y ÁNGULO (test_frecuencia.py)
    # ============================================================

    "theta9_9u9": {
        "nombre": "Θ₉ = 9·u₉",
        "categoria": CAT,
        "lhs": lambda: Fraction(THETA9),
        "rhs": lambda: 9 * Fraction(U9),
        "pasos": ["324 = 9 · 36"],
    },

    "theta9_por_phi9": {
        "nombre": "Θ₉ · φ₉ = 576",
        "categoria": CAT,
        "lhs": lambda: Fraction(THETA9) * PHI9,
        "rhs": lambda: Fraction(576),
        "pasos": ["324 · 16/9 = 5184/9 = 576"],
    },
}


__all__ = ["TEOREMAS_TRIGONOMETRIA", "CAT"]