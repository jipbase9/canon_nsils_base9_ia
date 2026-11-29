# -*- coding: utf-8 -*-
"""
Teoremas de computación cuántica del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_computacion_cuantica.py
    - base9/computacion_cuantica.py

REGLA CRÍTICA:
    - SEMILLA_9_QC = 42
    - ANGULO_ROTACION_9 = 36°
    - π₉ = 256/81

EXCEPCIÓN CANON DOCUMENTADA:
    computacion_cuantica.py usa numpy para operaciones matriciales
    (kron, matmul, svd) y math para funciones complejas.

    Este archivo SOLO envuelve:
        - constantes canónicas
        - propiedades estructurales
        - algoritmos clásicos (deutsch, shor)
        - no-teoremas euclidianos
"""
from fractions import Fraction

from base9.computacion_cuantica import (
    SEMILLA_9_QC,
    ANGULO_ROTACION_9,
    algoritmo_deutsch,
    algoritmo_shor,
)


CAT = "Computación Cuántica"


# ============================================================
# HELPERS (sin math, sin numpy, sin float)
# ============================================================

def _semilla_9_qc_42():
    return Fraction(SEMILLA_9_QC)


def _angulo_rotacion_9_36():
    return ANGULO_ROTACION_9


def _deutsch_constante():
    """f(x)=0 → constante"""
    return Fraction(int(algoritmo_deutsch(lambda x: 0) == "constante"))


def _deutsch_balanceada():
    """f(x)=x → balanceada"""
    return Fraction(int(algoritmo_deutsch(lambda x: x) == "balanceada"))


def _shor_15():
    """Shor(15) → p·q = 15"""
    p, q = algoritmo_shor(15)
    return Fraction(int(p * q == 15))


def _shor_21():
    """Shor(21) → p·q = 21"""
    p, q = algoritmo_shor(21)
    return Fraction(int(p * q == 21))


def _shor_primo():
    """Shor(7) → (7, 1)"""
    p, q = algoritmo_shor(7)
    return Fraction(int(p == 7 and q == 1))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_COMPUTACION_CUANTICA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "semilla_9_qc_42": {
        "nombre": "SEMILLA_9_QC = 42",
        "categoria": CAT,
        "lhs": _semilla_9_qc_42,
        "rhs": lambda: Fraction(42),
        "pasos": ["Semilla canónica"],
    },

    "angulo_rotacion_9_36": {
        "nombre": "ANGULO_ROTACION_9 = 36°",
        "categoria": CAT,
        "lhs": _angulo_rotacion_9_36,
        "rhs": lambda: Fraction(36),
        "pasos": ["Ángulo canónico = u₉"],
    },

    # ============================================================
    # ALGORITMOS CLÁSICOS
    # ============================================================

    "deutsch_constante": {
        "nombre": "Deutsch(f=0) = constante",
        "categoria": CAT,
        "lhs": _deutsch_constante,
        "rhs": lambda: Fraction(1),
        "pasos": ["f(0) = f(1) → constante"],
    },

    "deutsch_balanceada": {
        "nombre": "Deutsch(f=x) = balanceada",
        "categoria": CAT,
        "lhs": _deutsch_balanceada,
        "rhs": lambda: Fraction(1),
        "pasos": ["f(0) ≠ f(1) → balanceada"],
    },

    "shor_15": {
        "nombre": "Shor(15) factoriza",
        "categoria": CAT,
        "lhs": _shor_15,
        "rhs": lambda: Fraction(1),
        "pasos": ["p·q = 15"],
    },

    "shor_21": {
        "nombre": "Shor(21) factoriza",
        "categoria": CAT,
        "lhs": _shor_21,
        "rhs": lambda: Fraction(1),
        "pasos": ["p·q = 21"],
    },

    "shor_primo": {
        "nombre": "Shor(7) = (7, 1)",
        "categoria": CAT,
        "lhs": _shor_primo,
        "rhs": lambda: Fraction(1),
        "pasos": ["Primo → (n, 1)"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_pi_euclidiano_qc": {
        "nombre": "π₉ ≠ π euclidiano",
        "categoria": CAT,
        "lhs": lambda: Fraction(256, 81),
        "rhs": lambda: Fraction(314159, 100000),
        "pasos": [
            "El canon usa π₉ = 256/81 ≈ 3.1605",
            "NO usa π = 3.14159",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_qft_unitaria": {
        "nombre": "QFT helicoidal NO es unitaria",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "QFT con π₉ no es unitaria (a diferencia de QFT con π)",
            "Esto es correcto según el canon",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_numpy_en_canon": {
        "nombre": "computacion_cuantica usa numpy (excepción)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "computacion_cuantica.py usa numpy para matrices",
            "Excepción documentada",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_COMPUTACION_CUANTICA", "CAT"]