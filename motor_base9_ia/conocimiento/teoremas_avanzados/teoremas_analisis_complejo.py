# -*- coding: utf-8 -*-
"""
Teoremas de análisis complejo del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_analisis_complejo.py
    - analisis_complejo.py

REGLA CRÍTICA:
    - Números complejos como pares (x, y) con Fraction
    - NO se usa 1j euclidiano
    - NO se usa math.atan2, math.cosh, math.sinh
"""
from fractions import Fraction

from base9.analisis_complejo import (
    E9_AC,
    suma_compleja, resta_compleja, producto_complejo,
    division_compleja, modulo_complejo_cuadrado,
    conjugado_complejo, argumento_reticula,
    forma_polar_cuadrado,
    exp_complejo, log_complejo,
    euler_formula,
)


CAT = "Análisis Complejo"


# ============================================================
# HELPERS
# ============================================================

def _e9_ac():
    return E9_AC


def _suma_ok():
    """(1+2i) + (3+4i) = (4, 6)"""
    z = suma_compleja((Fraction(1), Fraction(2)),
                      (Fraction(3), Fraction(4)))
    return Fraction(int(z == (Fraction(4), Fraction(6))))


def _resta_ok():
    """(5+6i) - (1+2i) = (4, 4)"""
    z = resta_compleja((Fraction(5), Fraction(6)),
                       (Fraction(1), Fraction(2)))
    return Fraction(int(z == (Fraction(4), Fraction(4))))


def _producto_ok():
    """(1+2i)·(3+4i) = (-5, 10)"""
    z = producto_complejo((Fraction(1), Fraction(2)),
                          (Fraction(3), Fraction(4)))
    return Fraction(int(z == (Fraction(-5), Fraction(10))))


def _division_ok():
    """(1+i)/(1-i) = (0, 1)"""
    z = division_compleja((Fraction(1), Fraction(1)),
                          (Fraction(1), Fraction(-1)))
    return Fraction(int(z == (Fraction(0), Fraction(1))))


def _modulo_cuadrado_25():
    """|3+4i|² = 25"""
    return modulo_complejo_cuadrado((Fraction(3), Fraction(4)))


def _conjugado_ok():
    """conj(3+4i) = (3, -4)"""
    z = conjugado_complejo((Fraction(3), Fraction(4)))
    return Fraction(int(z == (Fraction(3), Fraction(-4))))


def _argumento_0():
    """
    arg(1, 0) = 0.

    Verifica que el argumento del eje real positivo es 0.
    Devuelve 1 (verdadero) si se cumple.
    """
    arg = argumento_reticula((Fraction(1), Fraction(0)))
    return Fraction(int(arg == 0))


def _forma_polar_9_0():
    """|3+0i|² = 9, θ = 0"""
    forma = forma_polar_cuadrado((Fraction(3), Fraction(0)))
    return Fraction(int(forma == (Fraction(9), Fraction(0))))


def _exp_complejo_k0():
    """9^(0+0i) con k=0 → (8/9, 0)"""
    z = exp_complejo((Fraction(0), Fraction(0)), k=0)
    return Fraction(int(z == (Fraction(8, 9), Fraction(0))))


def _exp_complejo_k1():
    """9^(0+0i) con k=1 → (8, 0)"""
    z = exp_complejo((Fraction(0), Fraction(0)), k=1)
    return Fraction(int(z == (Fraction(8), Fraction(0))))


def _euler_0():
    """e₉^(i·0) = (cos₉(0), sin₉(0)) = (8/9, 0)"""
    z = euler_formula(0)
    return Fraction(int(z == (Fraction(8, 9), Fraction(0))))


def _euler_36():
    """e₉^(i·36) = (cos₉(36), sin₉(36)) = (8/9, 4/9)"""
    z = euler_formula(36)
    return Fraction(int(z == (Fraction(8, 9), Fraction(4, 9))))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_ANALISIS_COMPLEJO = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "e9_ac_9": {
        "nombre": "E9_AC = 9",
        "categoria": CAT,
        "lhs": _e9_ac,
        "rhs": lambda: Fraction(9),
        "pasos": ["Constante exponencial canónica"],
    },

    # ============================================================
    # OPERACIONES COMPLEJAS
    # ============================================================

    "suma_compleja_ok": {
        "nombre": "(1+2i)+(3+4i) = (4,6)",
        "categoria": CAT,
        "lhs": _suma_ok,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "(1+3, 2+4) = (4, 6)",
            "Pares de Fraction",
        ],
    },

    "resta_compleja_ok": {
        "nombre": "(5+6i)-(1+2i) = (4,4)",
        "categoria": CAT,
        "lhs": _resta_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["(5-1, 6-2) = (4, 4)"],
    },

    "producto_complejo_ok": {
        "nombre": "(1+2i)·(3+4i) = (-5,10)",
        "categoria": CAT,
        "lhs": _producto_ok,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "ac-bd = 3-8 = -5",
            "ad+bc = 4+6 = 10",
        ],
    },

    "division_compleja_ok": {
        "nombre": "(1+i)/(1-i) = (0,1)",
        "categoria": CAT,
        "lhs": _division_ok,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Multiplicar por conjugado",
            "Resultado: i = (0, 1)",
        ],
    },

    # ============================================================
    # MÓDULO Y CONJUGADO
    # ============================================================

    "modulo_cuadrado_25": {
        "nombre": "|3+4i|² = 25",
        "categoria": CAT,
        "lhs": _modulo_cuadrado_25,
        "rhs": lambda: Fraction(25),
        "pasos": ["|z|² = x² + y² = 9+16 = 25"],
    },

    "conjugado_ok": {
        "nombre": "conj(3+4i) = (3,-4)",
        "categoria": CAT,
        "lhs": _conjugado_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["Conjugado: (x, -y)"],
    },

    # ============================================================
    # FORMA POLAR
    # ============================================================

    "argumento_0": {
        "nombre": "arg(1, 0) = 0",
        "categoria": CAT,
        "lhs": _argumento_0,
        "rhs": lambda: Fraction(1),      # ← ✓ CORREGIDO
        "pasos": [
            "Argumento del eje real positivo",
            "En la retícula de 36°",
            "Verificación booleana: 1 si arg=0",
        ],
    },

    "forma_polar_9_0": {
        "nombre": "polar(3+0i) = (9, 0)",
        "categoria": CAT,
        "lhs": _forma_polar_9_0,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "|z|² = 9",
            "θ = 0",
        ],
    },

    # ============================================================
    # EXPONENCIAL COMPLEJA
    # ============================================================

    "exp_complejo_k0": {
        "nombre": "9^(0+0i) con k=0 → (8/9, 0)",
        "categoria": CAT,
        "lhs": _exp_complejo_k0,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "9^0 = 1",
            "1·cos₉(0) = 8/9",
        ],
    },

    "exp_complejo_k1": {
        "nombre": "9^(0+0i) con k=1 → (8, 0)",
        "categoria": CAT,
        "lhs": _exp_complejo_k1,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "9^1 = 9",
            "9·cos₉(0) = 9·(8/9) = 8",
        ],
    },

    # ============================================================
    # FÓRMULA DE EULER
    # ============================================================

    "euler_0": {
        "nombre": "e₉^(i·0) = (8/9, 0)",
        "categoria": CAT,
        "lhs": _euler_0,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "e₉^(iθ) = (cos₉(θ), sin₉(θ))",
            "En θ=0: (8/9, 0)",
        ],
    },

    "euler_36": {
        "nombre": "e₉^(i·36) = (8/9, 4/9)",
        "categoria": CAT,
        "lhs": _euler_36,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "En θ=36: (cos₉(36), sin₉(36))",
            "= (8/9, 4/9)",
        ],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_usa_i_euclidiana": {
        "nombre": "i ≠ √(-1) euclidiano",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon representa i como par (0, 1)",
            "NO usa math.sqrt(-1)",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_ANALISIS_COMPLEJO", "CAT"]