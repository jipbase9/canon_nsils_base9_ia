# -*- coding: utf-8 -*-
"""
Teoremas de teoría de números del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_teoria_numeros.py
    - base9/teoria_numeros.py

REGLA CRÍTICA:
    - BASE_9 = 9
    - RAIZ_MAX_9 = 8
    - Todas las operaciones son enteras o Fraction
    - NO se usa math, numpy ni float
"""
from fractions import Fraction

from base9.teoria_numeros import (
    BASE_9, RAIZ_MAX_9,
    es_primo, criba_eratostenes, primos_gemelos, factorizar,
    mcd, mcm, gcd, lcm,
    phi_euler, tau_divisores, sigma_divisores,
    mod_inverso, teorema_chino_restos, diofantina_lineal,
)


CAT = "Teoría de Números"


# ============================================================
# HELPERS
# ============================================================

def _base_9():
    return Fraction(BASE_9)


def _raiz_max_9():
    return Fraction(RAIZ_MAX_9)


def _es_primo_7():
    return Fraction(int(es_primo(7)))


def _es_primo_8():
    return Fraction(int(es_primo(8)))


def _es_primo_9():
    return Fraction(int(es_primo(9)))


def _es_primo_17():
    return Fraction(int(es_primo(17)))


def _criba_hasta_10_len():
    return Fraction(len(criba_eratostenes(10)))


def _criba_hasta_30_len():
    return Fraction(len(criba_eratostenes(30)))


def _primos_gemelos_10():
    return Fraction(len(primos_gemelos(10)))


def _factorizar_12():
    """12 = 2²·3 → dict {2:2, 3:1} → 2 claves."""
    return Fraction(len(factorizar(12)))


def _factorizar_27():
    """27 = 3³ → dict {3:3} → 1 clave."""
    return Fraction(len(factorizar(27)))


def _mcd_12_18():
    return Fraction(mcd(12, 18))


def _mcd_36_9():
    return Fraction(mcd(36, 9))


def _mcm_4_6():
    return Fraction(mcm(4, 6))


def _mcm_9_27():
    return Fraction(mcm(9, 27))


def _gcd_12_18():
    return Fraction(gcd(12, 18))


def _lcm_4_6():
    return Fraction(lcm(4, 6))


def _phi_euler_9():
    return Fraction(phi_euler(9))


def _phi_euler_10():
    return Fraction(phi_euler(10))


def _tau_12():
    return Fraction(tau_divisores(12))


def _tau_9():
    return Fraction(tau_divisores(9))


def _sigma_6():
    return Fraction(sigma_divisores(6))


def _sigma_4():
    return Fraction(sigma_divisores(4))


def _mod_inverso_3_7():
    """3⁻¹ (mod 7) = 5."""
    return Fraction(mod_inverso(3, 7))


def _mod_inverso_2_9():
    """2⁻¹ (mod 9) = 5."""
    return Fraction(mod_inverso(2, 9))


def _chino_restos():
    """x ≡ 23 (mod 105) usando lista de tuplas."""
    return Fraction(teorema_chino_restos([(2, 3), (3, 5), (2, 7)]))


def _diofantina_2_3_7():
    """2x + 3y = 7 → verificar solución."""
    sol = diofantina_lineal(2, 3, 7)
    if sol is None:
        return Fraction(0)
    x, y = sol
    return Fraction(int(2 * x + 3 * y == 7))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_TEORIA_NUMEROS = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "base_9_es_9": {
        "nombre": "BASE_9 = 9",
        "categoria": CAT,
        "lhs": _base_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Base del sistema"],
    },

    "raiz_max_9_es_8": {
        "nombre": "RAIZ_MAX_9 = 8",
        "categoria": CAT,
        "lhs": _raiz_max_9,
        "rhs": lambda: Fraction(8),
        "pasos": ["Raíz digital máxima (mod 8)"],
    },

    # ============================================================
    # PRIMALIDAD
    # ============================================================

    "es_primo_7": {
        "nombre": "es_primo(7) = True",
        "categoria": CAT,
        "lhs": _es_primo_7,
        "rhs": lambda: Fraction(1),
        "pasos": ["7 es primo"],
    },

    "es_primo_8": {
        "nombre": "es_primo(8) = False",
        "categoria": CAT,
        "lhs": _es_primo_8,
        "rhs": lambda: Fraction(0),
        "pasos": ["8 = 2³ no es primo"],
    },

    "es_primo_9": {
        "nombre": "es_primo(9) = False",
        "categoria": CAT,
        "lhs": _es_primo_9,
        "rhs": lambda: Fraction(0),
        "pasos": ["9 = 3² no es primo"],
    },

    "es_primo_17": {
        "nombre": "es_primo(17) = True",
        "categoria": CAT,
        "lhs": _es_primo_17,
        "rhs": lambda: Fraction(1),
        "pasos": ["17 es primo"],
    },

    "criba_hasta_10": {
        "nombre": "criba(10) = [2,3,5,7]",
        "categoria": CAT,
        "lhs": _criba_hasta_10_len,
        "rhs": lambda: Fraction(4),
        "pasos": ["Primos hasta 10: 2, 3, 5, 7"],
    },

    "criba_hasta_30": {
        "nombre": "criba(30) = 10 primos",
        "categoria": CAT,
        "lhs": _criba_hasta_30_len,
        "rhs": lambda: Fraction(10),
        "pasos": ["2,3,5,7,11,13,17,19,23,29"],
    },

    "primos_gemelos_10": {
        "nombre": "gemelos(10) = 2 pares",
        "categoria": CAT,
        "lhs": _primos_gemelos_10,
        "rhs": lambda: Fraction(2),
        "pasos": ["(3,5) y (5,7)"],
    },

    "factorizar_12": {
        "nombre": "factorizar(12) = {2:2, 3:1}",
        "categoria": CAT,
        "lhs": _factorizar_12,
        "rhs": lambda: Fraction(2),
        "pasos": ["12 = 2²·3 → 2 factores distintos"],
    },

    "factorizar_27": {
        "nombre": "factorizar(27) = {3:3}",
        "categoria": CAT,
        "lhs": _factorizar_27,
        "rhs": lambda: Fraction(1),
        "pasos": ["27 = 3³ → 1 factor distinto"],
    },

    # ============================================================
    # GCD / LCM
    # ============================================================

    "mcd_12_18": {
        "nombre": "mcd(12, 18) = 6",
        "categoria": CAT,
        "lhs": _mcd_12_18,
        "rhs": lambda: Fraction(6),
        "pasos": ["mcd(12,18) = 6"],
    },

    "mcd_36_9": {
        "nombre": "mcd(36, 9) = 9",
        "categoria": CAT,
        "lhs": _mcd_36_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 divide a 36"],
    },

    "mcm_4_6": {
        "nombre": "mcm(4, 6) = 12",
        "categoria": CAT,
        "lhs": _mcm_4_6,
        "rhs": lambda: Fraction(12),
        "pasos": ["mcm(4,6) = 12"],
    },

    "mcm_9_27": {
        "nombre": "mcm(9, 27) = 27",
        "categoria": CAT,
        "lhs": _mcm_9_27,
        "rhs": lambda: Fraction(27),
        "pasos": ["9 divide a 27"],
    },

    "gcd_12_18": {
        "nombre": "gcd(12, 18) = 6",
        "categoria": CAT,
        "lhs": _gcd_12_18,
        "rhs": lambda: Fraction(6),
        "pasos": ["Alias gcd = mcd"],
    },

    "lcm_4_6": {
        "nombre": "lcm(4, 6) = 12",
        "categoria": CAT,
        "lhs": _lcm_4_6,
        "rhs": lambda: Fraction(12),
        "pasos": ["Alias lcm = mcm"],
    },

    # ============================================================
    # DIVISORES
    # ============================================================

    "phi_euler_9": {
        "nombre": "φ(9) = 6",
        "categoria": CAT,
        "lhs": _phi_euler_9,
        "rhs": lambda: Fraction(6),
        "pasos": ["Coprimos con 9: 1,2,4,5,7,8"],
    },

    "phi_euler_10": {
        "nombre": "φ(10) = 4",
        "categoria": CAT,
        "lhs": _phi_euler_10,
        "rhs": lambda: Fraction(4),
        "pasos": ["Coprimos con 10: 1,3,7,9"],
    },

    "tau_12": {
        "nombre": "τ(12) = 6 divisores",
        "categoria": CAT,
        "lhs": _tau_12,
        "rhs": lambda: Fraction(6),
        "pasos": ["1, 2, 3, 4, 6, 12"],
    },

    "tau_9": {
        "nombre": "τ(9) = 3 divisores",
        "categoria": CAT,
        "lhs": _tau_9,
        "rhs": lambda: Fraction(3),
        "pasos": ["1, 3, 9"],
    },

    "sigma_6": {
        "nombre": "σ(6) = 12",
        "categoria": CAT,
        "lhs": _sigma_6,
        "rhs": lambda: Fraction(12),
        "pasos": ["1+2+3+6 = 12"],
    },

    "sigma_4": {
        "nombre": "σ(4) = 7",
        "categoria": CAT,
        "lhs": _sigma_4,
        "rhs": lambda: Fraction(7),
        "pasos": ["1+2+4 = 7"],
    },

    # ============================================================
    # MODULAR
    # ============================================================

    "mod_inverso_3_7": {
        "nombre": "3⁻¹ (mod 7) = 5",
        "categoria": CAT,
        "lhs": _mod_inverso_3_7,
        "rhs": lambda: Fraction(5),
        "pasos": ["3·5 = 15 ≡ 1 (mod 7)"],
    },

    "mod_inverso_2_9": {
        "nombre": "2⁻¹ (mod 9) = 5",
        "categoria": CAT,
        "lhs": _mod_inverso_2_9,
        "rhs": lambda: Fraction(5),
        "pasos": ["2·5 = 10 ≡ 1 (mod 9)"],
    },

    "chino_restos_23": {
        "nombre": "x ≡ 23 (mod 105)",
        "categoria": CAT,
        "lhs": _chino_restos,
        "rhs": lambda: Fraction(23),
        "pasos": [
            "x ≡ 2 (mod 3)",
            "x ≡ 3 (mod 5)",
            "x ≡ 2 (mod 7)",
            "x = 23 (mod 105)",
        ],
    },

    "diofantina_2_3_7": {
        "nombre": "2x + 3y = 7 resoluble",
        "categoria": CAT,
        "lhs": _diofantina_2_3_7,
        "rhs": lambda: Fraction(1),
        "pasos": ["Existe solución entera"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_base_10": {
        "nombre": "BASE_9 ≠ 10",
        "categoria": CAT,
        "lhs": _base_9,
        "rhs": lambda: Fraction(10),
        "pasos": [
            "El canon usa BASE_9 = 9",
            "NO usa base 10",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_TEORIA_NUMEROS", "CAT"]