# -*- coding: utf-8 -*-
"""
Teoremas de lógica LH9 (Lógica Helicoidal de 9 valores).

Extraídos LITERALMENTE de:
    - tests/test_logica.py
    - logica.py

REGLA CRÍTICA:
    - V₉ = {0, 1, 2, 3, 4, 5, 6, 7, 8} (9 valores de verdad)
    - ¬₉(a) = 8 - a
    - a ∧₉ b = min(a, b)
    - a ∨₉ b = max(a, b)
    - a →₉ b = max(¬₉(a), b)
    - Umbrar de verdad: a ≥ 4
    - Los valores de verdad son ENTEROS de V₉, NO fracciones
"""
from fractions import Fraction


CAT = "Lógica"


# ============================================================
# CONSTANTES
# ============================================================

V9 = set(range(9))          # {0, 1, ..., 8}
UMBRAL_VERDAD = 4
MAX9 = 8


TEOREMAS_LOGICA = {

    # ============================================================
    # NEGACIÓN HELICOIDAL ¬₉(a) = 8 - a
    # ============================================================

    "neg9_0": {
        "nombre": "¬₉(0) = 8",
        "categoria": CAT,
        "lhs": lambda: Fraction(MAX9 - 0),
        "rhs": lambda: Fraction(8),
        "pasos": ["¬₉(a) = 8 - a", "8 - 0 = 8"],
    },

    "neg9_4": {
        "nombre": "¬₉(4) = 4 (punto fijo)",
        "categoria": CAT,
        "lhs": lambda: Fraction(MAX9 - 4),
        "rhs": lambda: Fraction(4),
        "pasos": ["8 - 4 = 4", "4 es punto fijo de la negación"],
    },

    "neg9_8": {
        "nombre": "¬₉(8) = 0",
        "categoria": CAT,
        "lhs": lambda: Fraction(MAX9 - 8),
        "rhs": lambda: Fraction(0),
        "pasos": ["8 - 8 = 0"],
    },

    "neg9_involutiva": {
        "nombre": "¬₉(¬₉(a)) = a",
        "categoria": CAT,
        "lhs": lambda: Fraction(MAX9 - (MAX9 - 3)),
        "rhs": lambda: Fraction(3),
        "pasos": [
            "Doble negación restaura el valor",
            "Ejemplo: ¬₉(¬₉(3)) = ¬₉(5) = 3",
        ],
    },

    # ============================================================
    # CONJUNCIÓN a ∧₉ b = min(a, b)
    # ============================================================

    "and9_4_6": {
        "nombre": "4 ∧₉ 6 = 4",
        "categoria": CAT,
        "lhs": lambda: Fraction(min(4, 6)),
        "rhs": lambda: Fraction(4),
        "pasos": ["min(4, 6) = 4"],
    },

    "and9_conmutativa": {
        "nombre": "a ∧₉ b = b ∧₉ a",
        "categoria": CAT,
        "lhs": lambda: Fraction(min(2, 7)),
        "rhs": lambda: Fraction(min(7, 2)),
        "pasos": [
            "min(2, 7) = 2",
            "min(7, 2) = 2",
            "Conmutatividad verificada",
        ],
    },

    "and9_neutro_8": {
        "nombre": "a ∧₉ 8 = a",
        "categoria": CAT,
        "lhs": lambda: Fraction(min(5, 8)),
        "rhs": lambda: Fraction(5),
        "pasos": [
            "8 es neutro por la izquierda",
            "min(5, 8) = 5",
        ],
    },

    "and9_absorbente_0": {
        "nombre": "a ∧₉ 0 = 0",
        "categoria": CAT,
        "lhs": lambda: Fraction(min(5, 0)),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "0 es absorbente",
            "min(5, 0) = 0",
        ],
    },

    # ============================================================
    # DISYUNCIÓN a ∨₉ b = max(a, b)
    # ============================================================

    "or9_4_6": {
        "nombre": "4 ∨₉ 6 = 6",
        "categoria": CAT,
        "lhs": lambda: Fraction(max(4, 6)),
        "rhs": lambda: Fraction(6),
        "pasos": ["max(4, 6) = 6"],
    },

    "or9_conmutativa": {
        "nombre": "a ∨₉ b = b ∨₉ a",
        "categoria": CAT,
        "lhs": lambda: Fraction(max(2, 7)),
        "rhs": lambda: Fraction(max(7, 2)),
        "pasos": [
            "max(2, 7) = 7",
            "max(7, 2) = 7",
            "Conmutatividad verificada",
        ],
    },

    "or9_neutro_0": {
        "nombre": "a ∨₉ 0 = a",
        "categoria": CAT,
        "lhs": lambda: Fraction(max(5, 0)),
        "rhs": lambda: Fraction(5),
        "pasos": [
            "0 es neutro por la izquierda",
            "max(5, 0) = 5",
        ],
    },

    "or9_absorbente_8": {
        "nombre": "a ∨₉ 8 = 8",
        "categoria": CAT,
        "lhs": lambda: Fraction(max(5, 8)),
        "rhs": lambda: Fraction(8),
        "pasos": [
            "8 es absorbente",
            "max(5, 8) = 8",
        ],
    },

    # ============================================================
    # IMPLICACIÓN a →₉ b = max(¬₉(a), b)
    # ============================================================

    "imp9_0_0": {
        "nombre": "0 →₉ 0 = 8",
        "categoria": CAT,
        "lhs": lambda: Fraction(max(MAX9 - 0, 0)),
        "rhs": lambda: Fraction(8),
        "pasos": [
            "a →₉ b = max(8-a, b)",
            "max(8-0, 0) = 8",
        ],
    },

    "imp9_8_0": {
        "nombre": "8 →₉ 0 = 0",
        "categoria": CAT,
        "lhs": lambda: Fraction(max(MAX9 - 8, 0)),
        "rhs": lambda: Fraction(0),
        "pasos": ["max(0, 0) = 0"],
    },

    "imp9_4_4": {
        "nombre": "4 →₉ 4 = 4",
        "categoria": CAT,
        "lhs": lambda: Fraction(max(MAX9 - 4, 4)),
        "rhs": lambda: Fraction(4),
        "pasos": ["max(4, 4) = 4"],
    },

    # ============================================================
    # BICONDICIONAL a ↔₉ b = (a →₉ b) ∧₉ (b →₉ a)
    # ============================================================

    "iff9_4_4": {
        "nombre": "4 ↔₉ 4 = 4 (punto medio)",
        "categoria": CAT,
        "lhs": lambda: Fraction(min(max(MAX9 - 4, 4), max(MAX9 - 4, 4))),
        "rhs": lambda: Fraction(4),
        "pasos": [
            "4 ↔₉ 4 = min(4→₉4, 4→₉4)",
            "= min(4, 4) = 4",
        ],
    },

    "iff9_8_8": {
        "nombre": "8 ↔₉ 8 = 8",
        "categoria": CAT,
        "lhs": lambda: Fraction(min(max(MAX9 - 8, 8), max(MAX9 - 8, 8))),
        "rhs": lambda: Fraction(8),
        "pasos": ["min(8, 8) = 8"],
    },

    # ============================================================
    # LEYES DE DE MORGAN (helicoidales)
    # ============================================================

    "de_morgan_1": {
        "nombre": "¬₉(a ∧₉ b) = ¬₉(a) ∨₉ ¬₉(b)",
        "categoria": CAT,
        "lhs": lambda: Fraction(MAX9 - min(3, 6)),
        "rhs": lambda: Fraction(max(MAX9 - 3, MAX9 - 6)),
        "pasos": [
            "¬₉(3 ∧₉ 6) = ¬₉(3) = 5",
            "¬₉(3) ∨₉ ¬₉(6) = max(5, 2) = 5",
            "Verificado",
        ],
    },

    "de_morgan_2": {
        "nombre": "¬₉(a ∨₉ b) = ¬₉(a) ∧₉ ¬₉(b)",
        "categoria": CAT,
        "lhs": lambda: Fraction(MAX9 - max(3, 6)),
        "rhs": lambda: Fraction(min(MAX9 - 3, MAX9 - 6)),
        "pasos": [
            "¬₉(3 ∨₉ 6) = ¬₉(6) = 2",
            "¬₉(3) ∧₉ ¬₉(6) = min(5, 2) = 2",
            "Verificado",
        ],
    },

    # ============================================================
    # TEOREMAS LÓGICOS DEL CANON
    # ============================================================

    "no_contradiccion": {
        "nombre": "¬₉(a ∧₉ ¬₉a) ≥ 4",
        "categoria": CAT,
        "lhs": lambda: Fraction(MAX9 - min(4, MAX9 - 4)),
        "rhs": lambda: Fraction(4),
        "pasos": [
            "Para a=4: ¬₉(4 ∧₉ 4) = ¬₉(4) = 4",
            "Verifica ≥ 4 (el umbral de verdad)",
            "Teorema de no contradicción helicoidal",
        ],
        "tipo": "mayor_o_igual",
    },

    "tercero_excluido": {
        "nombre": "a ∨₉ ¬₉a ≥ 4",
        "categoria": CAT,
        "lhs": lambda: Fraction(max(4, MAX9 - 4)),
        "rhs": lambda: Fraction(4),
        "pasos": [
            "Para a=4: max(4, 4) = 4",
            "Verifica ≥ 4 (el umbral de verdad)",
            "Teorema del tercero excluido helicoidal",
        ],
        "tipo": "mayor_o_igual",
    },

    # ============================================================
    # NO-TEOREMAS LÓGICOS
    # ============================================================

    "no_neg9_es_1_menos_a": {
        "nombre": "¬₉(a) ≠ 1 - a (euclidiano)",
        "categoria": CAT,
        "lhs": lambda: Fraction(MAX9 - 4),
        "rhs": lambda: Fraction(1 - 4),
        "pasos": [
            "En LH9: ¬₉(4) = 4",
            "En lógica euclidiana: ¬(4) no existe",
            "El canon usa 8-a, NO 1-a",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_lógica_binaria": {
        "nombre": "V₉ ≠ {0, 1}",
        "categoria": CAT,
        "lhs": lambda: Fraction(len(V9)),
        "rhs": lambda: Fraction(2),
        "pasos": [
            "LH9 tiene 9 valores de verdad",
            "La lógica euclidiana tiene 2",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_LOGICA", "CAT"]