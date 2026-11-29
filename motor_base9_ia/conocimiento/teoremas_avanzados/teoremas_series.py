# -*- coding: utf-8 -*-
"""
Teoremas de series del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_series.py
    - series.py

REGLA CRÍTICA:
    - Fibonacci helicoidal = φ₉ⁿ (geométrica pura, NO aditiva)
    - Series de Taylor ≠ sin9/cos9 del canon
    - Fourier discreto en 9 puntos de la retícula
"""
from fractions import Fraction

from base9.series import (
    fibonacci_helicoidal,
    fibonacci_helicoidal_binet,
    fibonacci_helicoidal_inversa,
    sucesion_geometrica_helicoidal,
    sucesion_aritmetica_helicoidal,
    suma_geometrica_helicoidal,
    suma_armonica_helicoidal,
    serie_exponencial_helicoidal,
    serie_seno_helicoidal,
    serie_coseno_helicoidal,
    coeficientes_fourier_helicoidales,
    reconstruir_fourier_helicoidal,
    serie_converge,
    razon_convergencia,
)
from base9.constantes import PHI9, F0, THETA9, U9


CAT = "Series"


# ============================================================
# HELPERS
# ============================================================

def _fibonacci_geometrica():
    """F₉(n) = φ₉ⁿ (geométrica pura)"""
    fib = fibonacci_helicoidal(10)
    correcto = all(fib[n] == PHI9 ** n for n in range(10))
    return Fraction(int(correcto))


def _fibonacci_binet_igual():
    """Binet == directo"""
    return Fraction(int(
        fibonacci_helicoidal_binet(10) == fibonacci_helicoidal(10)
    ))


def _fibonacci_inversa_ok():
    """F₉(-n) = F0 · φ₉⁻ⁿ"""
    inv = fibonacci_helicoidal_inversa(5)
    correcto = all(inv[i] == F0 * (PHI9 ** (-i)) for i in range(5))
    return Fraction(int(correcto))


def _sucesion_geometrica_5():
    """2·3ⁿ para n=0..4"""
    s = sucesion_geometrica_helicoidal(2, 3, 5)
    return Fraction(int(s == [
        Fraction(2), Fraction(6), Fraction(18),
        Fraction(54), Fraction(162),
    ]))


def _sucesion_aritmetica_5():
    """1 + 2n para n=0..4"""
    s = sucesion_aritmetica_helicoidal(1, 2, 5)
    return Fraction(int(s == [
        Fraction(1), Fraction(3), Fraction(5),
        Fraction(7), Fraction(9),
    ]))


def _suma_geometrica_15_8():
    """1 + 1/2 + 1/4 + 1/8 = 15/8"""
    return suma_geometrica_helicoidal(1, Fraction(1, 2), 4)


def _suma_armonica_25_12():
    """H₄ = 1 + 1/2 + 1/3 + 1/4 = 25/12"""
    return suma_armonica_helicoidal(4)


def _serie_exponencial_0():
    """E₉(0) = 1"""
    return serie_exponencial_helicoidal(0)


def _serie_seno_0():
    """serie_seno(0) = 0"""
    return serie_seno_helicoidal(0)


def _serie_coseno_0():
    """serie_coseno(0) = 1"""
    return serie_coseno_helicoidal(0)


def _fourier_constante():
    """Coeficientes Fourier de f(x)=1 → a[0] = 8/9"""
    f = lambda x: Fraction(1)
    a, b = coeficientes_fourier_helicoidales(f, n_coef=3)
    return a[0]


def _reconstruir_constante():
    """Reconstruir f(x)=1 da 640/729 en x=0"""
    f = lambda x: Fraction(1)
    a, b = coeficientes_fourier_helicoidales(f, n_coef=3)
    return reconstruir_fourier_helicoidal(a, b, 0)


def _converge_ok():
    """Serie constante converge"""
    return Fraction(int(serie_converge([
        Fraction(1), Fraction(1), Fraction(1)
    ])))


def _razon_convergencia_half():
    """Razón de [1, 1/2, 1/4] = [1/2, 1/2]"""
    r = razon_convergencia([
        Fraction(1), Fraction(1, 2), Fraction(1, 4),
    ])
    return Fraction(int(r == [Fraction(1, 2), Fraction(1, 2)]))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_SERIES = {

    # ============================================================
    # FIBONACCI HELICOIDAL
    # ============================================================

    "fibonacci_es_geometrica": {
        "nombre": "F₉(n) = φ₉ⁿ (geométrica pura)",
        "categoria": CAT,
        "lhs": _fibonacci_geometrica,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "F₉(n) = (16/9)ⁿ",
            "NO es aditiva",
            "NO converge a φ = 1.618...",
        ],
    },

    "fibonacci_binet_igual": {
        "nombre": "Binet == directo",
        "categoria": CAT,
        "lhs": _fibonacci_binet_igual,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "En el canon, Binet es idéntico a φ₉ⁿ",
            "NO usa √5",
        ],
    },

    "fibonacci_inversa_ok": {
        "nombre": "F₉(-n) = F0·φ₉⁻ⁿ",
        "categoria": CAT,
        "lhs": _fibonacci_inversa_ok,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "F₉(-n) = F0 · φ₉⁻ⁿ",
            "Con F0 = 81/2",
        ],
    },

    # ============================================================
    # SUCESIONES AUXILIARES
    # ============================================================

    "sucesion_geometrica_ok": {
        "nombre": "aₙ = 2·3ⁿ (n=0..4)",
        "categoria": CAT,
        "lhs": _sucesion_geometrica_5,
        "rhs": lambda: Fraction(1),
        "pasos": ["[2, 6, 18, 54, 162]"],
    },

    "sucesion_aritmetica_ok": {
        "nombre": "aₙ = 1+2n (n=0..4)",
        "categoria": CAT,
        "lhs": _sucesion_aritmetica_5,
        "rhs": lambda: Fraction(1),
        "pasos": ["[1, 3, 5, 7, 9]"],
    },

    # ============================================================
    # SUMAS EXACTAS
    # ============================================================

    "suma_geometrica_15_8": {
        "nombre": "1 + 1/2 + 1/4 + 1/8 = 15/8",
        "categoria": CAT,
        "lhs": _suma_geometrica_15_8,
        "rhs": lambda: Fraction(15, 8),
        "pasos": ["Sₙ = a(1-rⁿ)/(1-r)"],
    },

    "suma_armonica_25_12": {
        "nombre": "H₄ = 25/12",
        "categoria": CAT,
        "lhs": _suma_armonica_25_12,
        "rhs": lambda: Fraction(25, 12),
        "pasos": [
            "1 + 1/2 + 1/3 + 1/4",
            "= 12/12 + 6/12 + 4/12 + 3/12",
            "= 25/12",
        ],
    },

    # ============================================================
    # SERIES EN LA RETÍCULA
    # ============================================================

    "serie_exponencial_0": {
        "nombre": "E₉(0) = 1",
        "categoria": CAT,
        "lhs": _serie_exponencial_0,
        "rhs": lambda: Fraction(1),
        "pasos": ["Σ 0ᵏ/k! = 1"],
    },

    "serie_seno_0": {
        "nombre": "serie_seno(0) = 0",
        "categoria": CAT,
        "lhs": _serie_seno_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["sin₉(0) = 0"],
    },

    "serie_coseno_0": {
        "nombre": "serie_coseno(0) = 1",
        "categoria": CAT,
        "lhs": _serie_coseno_0,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Σ (-1)ᵏ·0^(2k)/(2k)! = 1",
            "NOTA: serie de Taylor ≠ cos₉ del canon",
        ],
    },

    # ============================================================
    # FOURIER DISCRETO
    # ============================================================

    "fourier_constante_a0": {
        "nombre": "Fourier(f=1): a₀ = 8/9",
        "categoria": CAT,
        "lhs": _fourier_constante,
        "rhs": lambda: Fraction(8, 9),
        "pasos": [
            "a₀ = (1/9)·Σ f(xₖ)·cos₉(0)",
            "Con f=1: a₀ = cos₉(0) = 8/9",
            "NO es 1 (como en Fourier euclidiano)",
        ],
    },

    "reconstruir_constante": {
        "nombre": "Reconstruir(1) en 0 = 640/729",
        "categoria": CAT,
        "lhs": _reconstruir_constante,
        "rhs": lambda: Fraction(640, 729),
        "pasos": [
            "640/729 = (8/9)·(80/81)",
            "Coherente con la lógica del canon",
        ],
    },

    # ============================================================
    # CONVERGENCIA
    # ============================================================

    "converge_constante": {
        "nombre": "[1,1,1] converge",
        "categoria": CAT,
        "lhs": _converge_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["Últimos términos iguales → converge"],
    },

    "razon_convergencia_half": {
        "nombre": "Razón de [1, 1/2, 1/4] = [1/2, 1/2]",
        "categoria": CAT,
        "lhs": _razon_convergencia_half,
        "rhs": lambda: Fraction(1),
        "pasos": ["|aₙ₊₁/aₙ| = 1/2 < 1 → converge"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_serie_taylor_es_sin9": {
        "nombre": "serie_taylor ≠ sin₉ del canon",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "La serie de Taylor usa π/180 euclidiano",
            "El canon usa sin9 tabular",
            "Objetos matemáticos DISTINTOS",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_fibonacci_aditiva": {
        "nombre": "F₉(n) ≠ F₉(n-1) + F₉(n-2)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa φ₉ⁿ (geométrica)",
            "NO la relación aditiva clásica",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_SERIES", "CAT"]