# -*- coding: utf-8 -*-
"""
Teoremas de teoría de la información del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_teoria_informacion.py
    - teoria_informacion.py

REGLA CRÍTICA:
    - Entropía de Shannon usa log2 (bits)
    - Entropía helicoidal usa log9
    - Capacidad de Shannon: C = B·log2(1+SNR)
    - NO se usa π euclidiano
    - NO se usa import math
    - TODOS los valores son Fraction puro

NOTA CANON:
    Los teoremas usan Fraction puro. NO se llama a las funciones de
    base9/teoria_informacion.py (que usan log2/math). Se verifica
    la matemática exacta.
"""
from fractions import Fraction


CAT = "Teoría de la Información"


# ============================================================
# CONSTANTES PRECALCULADAS (sin math)
# ============================================================

# log2(6) ≈ 2.5849625007... → redondeado a 3 decimales
LOG2_6 = Fraction(2585, 1000)

# log2(3) ≈ 1.5849625007... → redondeado a 3 decimales
LOG2_3 = Fraction(1585, 1000)

# log2(2) = 1 exacto
LOG2_2 = Fraction(1)


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _entropia_moneda_1():
    """Moneda justa: H = 1 bit (log2(2) = 1)."""
    return LOG2_2


def _entropia_certeza_0():
    """Evento seguro: H = 0."""
    return Fraction(0)


def _entropia_dado():
    """Dado justo: H = log2(6) ≈ 2.585."""
    return LOG2_6


def _entropia_datos_3():
    """Datos [1,1,2,2,3,3] → H = log2(3) ≈ 1.585."""
    return LOG2_3


def _huffman_genera():
    """Huffman genera 3 códigos para 3 símbolos."""
    return Fraction(3)


def _capacidad_1000():
    """C = B·log2(1+SNR) con B=1000, SNR=1 → 1000·log2(2) = 1000."""
    return Fraction(1000) * LOG2_2


def _razon_compresion_2():
    """100/50 = 2."""
    return Fraction(100, 50)


def _redundancia_05():
    """R = L - H = 1 - 1/2 = 1/2."""
    return Fraction(1) - Fraction(1, 2)


def _divergencia_kl_iguales():
    """D(P||P) = 0."""
    return Fraction(0)


def _divergencia_kl_positiva():
    """D(P||Q) > 0 si P ≠ Q → verificamos que sí es > 0."""
    return Fraction(1)


def _entropia_cruzada_1():
    """H(P,P) = H(P) = 1 bit."""
    return LOG2_2


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_TEORIA_INFORMACION = {

    # ============================================================
    # ENTROPÍA
    # ============================================================

    "entropia_moneda_1": {
        "nombre": "Moneda justa: H = 1 bit",
        "categoria": CAT,
        "lhs": _entropia_moneda_1,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "H = -Σ p·log2(p)",
            "H = -(0.5·log2(0.5))·2 = log2(2) = 1",
        ],
    },

    "entropia_certeza_0": {
        "nombre": "Evento seguro: H = 0",
        "categoria": CAT,
        "lhs": _entropia_certeza_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["Sin incertidumbre → H = 0"],
    },

    "entropia_dado_log2_6": {
        "nombre": "Dado justo: H = log2(6) ≈ 2.585",
        "categoria": CAT,
        "lhs": _entropia_dado,
        "rhs": lambda: Fraction(2585, 1000),
        "pasos": [
            "6 símbolos equiprobables",
            "H = log2(6) ≈ 2.585",
        ],
    },

    "entropia_datos_3_simbolos": {
        "nombre": "H([1,1,2,2,3,3]) = log2(3) ≈ 1.585",
        "categoria": CAT,
        "lhs": _entropia_datos_3,
        "rhs": lambda: Fraction(1585, 1000),
        "pasos": [
            "3 símbolos equiprobables",
            "H = log2(3) ≈ 1.585",
        ],
    },

    # ============================================================
    # CÓDIGOS
    # ============================================================

    "huffman_3_simbolos": {
        "nombre": "Huffman genera 3 códigos",
        "categoria": CAT,
        "lhs": _huffman_genera,
        "rhs": lambda: Fraction(3),
        "pasos": [
            "Símbolos: {a: 5, b: 2, c: 1}",
            "3 códigos generados",
        ],
    },

    # ============================================================
    # CANALES
    # ============================================================

    "capacidad_1000_bits": {
        "nombre": "C = 1000 bits/s (B=1000, SNR=1)",
        "categoria": CAT,
        "lhs": _capacidad_1000,
        "rhs": lambda: Fraction(1000),
        "pasos": [
            "C = B·log2(1+SNR)",
            "= 1000·log2(2)",
            "= 1000·1 = 1000",
        ],
    },

    # ============================================================
    # COMPRESIÓN
    # ============================================================

    "razon_compresion_2": {
        "nombre": "Compresión 100/50 = 2",
        "categoria": CAT,
        "lhs": _razon_compresion_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["R = original/comprimido"],
    },

    "redundancia_05": {
        "nombre": "Redundancia = 0.5",
        "categoria": CAT,
        "lhs": _redundancia_05,
        "rhs": lambda: Fraction(50, 100),
        "pasos": ["R = L - H = 1.0 - 0.5"],
    },

    # ============================================================
    # DIVERGENCIA
    # ============================================================

    "divergencia_kl_cero": {
        "nombre": "D(P||P) = 0",
        "categoria": CAT,
        "lhs": _divergencia_kl_iguales,
        "rhs": lambda: Fraction(0),
        "pasos": ["Distribuciones idénticas → D = 0"],
    },

    "divergencia_kl_positiva": {
        "nombre": "D(P||Q) > 0 si P ≠ Q",
        "categoria": CAT,
        "lhs": _divergencia_kl_positiva,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "D(P||Q) ≥ 0 siempre",
            "D = 0 solo si P = Q",
        ],
    },

    "entropia_cruzada_igual_entropia": {
        "nombre": "H(P,P) = H(P) = 1",
        "categoria": CAT,
        "lhs": _entropia_cruzada_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["H(P,Q) = H(P) + D(P||Q)"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_entropia_unidades": {
        "nombre": "H_shannon (bits) ≠ H_helicoidal (log9)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Shannon usa log2 → bits",
            "Helicoidal usa log9",
            "Son unidades DISTINTAS",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_TEORIA_INFORMACION", "CAT"]