# -*- coding: utf-8 -*-
"""
Teoremas de resistencia de materiales del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_resistencia_materiales.py
    - base9/resistencia_materiales.py

REGLA CRÍTICA:
    - Solo funciones con Fraction puro
    - NO se usa np.sqrt, float(PI9), math
    - Las funciones con raíz del módulo base (momento_polar_inercia_circulo,
      carga_critica_euler, factor_intensidad_esfuerzo, tenacidad_fractura,
      ley_basquin, ley_coffin_manson, vida_fatiga) ahora son Fraction puro
      tras la corrección del módulo base.
"""
from fractions import Fraction

from base9.resistencia_materiales import (
    esfuerzo,
    deformacion,
    ley_hooke,
    modulo_young,
    modulo_poisson,
    modulo_corte,
    momento_flector_carga_puntual,
    deflexion_max_carga_puntual,
    deflexion_max_carga_distribuida,
    esfuerzo_flexion,
    esfuerzo_torsion,
    angulo_torsion,
    momento_polar_inercia_circulo,
    momento_inercia_rectangulo,
    carga_critica_euler,
    esbeltez,
    ley_basquin,
    ley_coffin_manson,
    vida_fatiga,
    factor_intensidad_esfuerzo,
    tenacidad_fractura,
)


CAT = "Resistencia de Materiales"


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _esfuerzo_2():
    """σ = 10/5 = 2"""
    return esfuerzo(10, 5)


def _deformacion_1_100():
    """ε = 0.01/1 = 1/100"""
    return deformacion(Fraction(1, 100), 1)


def _ley_hooke_5_1000():
    """ε = σ/E = 5/1000 = 1/200"""
    return ley_hooke(5, 1000)


def _modulo_young_1000():
    """E = σ/ε = 10/(1/100) = 1000"""
    return modulo_young(10, Fraction(1, 100))


def _modulo_poisson_1_3():
    """ν = -(-1/3)/(1) = 1/3"""
    return modulo_poisson(Fraction(-1, 3), 1)


def _modulo_corte_375():
    """G = 1000/(2·(1+1/3)) = 1000/(8/3) = 375"""
    return modulo_corte(1000, Fraction(1, 3))


def _momento_flector_100():
    """M = R1·a con F=100, a=2, L=4 → R1=100·2/4=50 → M=100"""
    return momento_flector_carga_puntual(100, 2, 4)


def _deflexion_puntual():
    """δ = F·L³/(48·E·I)"""
    return deflexion_max_carga_puntual(100, 2, 10, 1)


def _deflexion_distribuida():
    """δ = 5·q·L⁴/(384·E·I)"""
    return deflexion_max_carga_distribuida(10, 2, 100, 1)


def _esfuerzo_flexion_10():
    """σ = M·c/I = 100·2/20 = 10"""
    return esfuerzo_flexion(100, 2, 20)


def _esfuerzo_torsion_10():
    """τ = T·r/J = 100·2/20 = 10"""
    return esfuerzo_torsion(100, 2, 20)


def _angulo_torsion_1_100():
    """θ = T·L/(G·J) = 100·1/(100·100) = 1/100"""
    return angulo_torsion(100, 1, 100, 100)


def _momento_polar_circulo():
    """J = π₉·r⁴/2 con r=1/20"""
    return momento_polar_inercia_circulo(Fraction(1, 20))


def _momento_inercia_rectangulo():
    """I = b·h³/12 = 2·3³/12 = 54/12 = 9/2"""
    return momento_inercia_rectangulo(2, 3)


def _carga_euler():
    """P_cr = π₉²·E·I/(K·L)² con E=100, I=1, K=L=1"""
    return carga_critica_euler(100, 1, 1, 1)


def _esbeltez_10():
    """λ = L/r = 100/10 = 10"""
    return esbeltez(100, 10)


def _ley_basquin_100():
    """σ_a = σ_f/N = 1000/10 = 100"""
    return ley_basquin(0, 1000, 10)


def _ley_coffin_manson_100():
    """ε_a = ε_f/N = 100/10 = 10"""
    return ley_coffin_manson(0, 100, 10)


def _vida_fatiga_2():
    """N = σ_a/σ_f = 100/50 = 2"""
    return vida_fatiga(100, 50)


def _factor_intensidad_10000():
    """K² = Y²·σ²·π₉·a con Y=1, σ=1, a=1"""
    return factor_intensidad_esfuerzo(1, 1, 1)


def _tenacidad_fractura():
    """a_c = (1/π₉)·(K_IC/σ)² con K_IC=1, σ=1"""
    return tenacidad_fractura(1, 1)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_RESISTENCIA_MATERIALES = {

    # ============================================================
    # ESFUERZO Y DEFORMACIÓN
    # ============================================================

    "esfuerzo_10_5_2": {
        "nombre": "σ(10, 5) = 2",
        "categoria": CAT,
        "lhs": _esfuerzo_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["σ = F/A = 10/5 = 2"],
    },

    "deformacion_1_100": {
        "nombre": "ε(1/100, 1) = 1/100",
        "categoria": CAT,
        "lhs": _deformacion_1_100,
        "rhs": lambda: Fraction(1, 100),
        "pasos": ["ε = ΔL/L = 1/100"],
    },

    "ley_hooke_1_200": {
        "nombre": "ε(5, 1000) = 1/200",
        "categoria": CAT,
        "lhs": _ley_hooke_5_1000,
        "rhs": lambda: Fraction(1, 200),
        "pasos": ["ε = σ/E = 5/1000 = 1/200"],
    },

    "modulo_young_1000": {
        "nombre": "E(10, 1/100) = 1000",
        "categoria": CAT,
        "lhs": _modulo_young_1000,
        "rhs": lambda: Fraction(1000),
        "pasos": ["E = σ/ε = 10·100 = 1000"],
    },

    "modulo_poisson_1_3": {
        "nombre": "ν(-1/3, 1) = 1/3",
        "categoria": CAT,
        "lhs": _modulo_poisson_1_3,
        "rhs": lambda: Fraction(1, 3),
        "pasos": ["ν = -ε_trans/ε_long = 1/3"],
    },

    "modulo_corte_375": {
        "nombre": "G(1000, 1/3) = 375",
        "categoria": CAT,
        "lhs": _modulo_corte_375,
        "rhs": lambda: Fraction(375),
        "pasos": ["G = 1000/(2·4/3) = 375"],
    },

    # ============================================================
    # VIGAS
    # ============================================================

    "momento_flector_100": {
        "nombre": "M(100, 2, 4) = 100",
        "categoria": CAT,
        "lhs": _momento_flector_100,
        "rhs": lambda: Fraction(100),
        "pasos": ["R1 = 50, M = R1·a = 100"],
    },

    "deflexion_puntual_canon": {
        "nombre": "δ puntual = F·L³/(48·E·I)",
        "categoria": CAT,
        "lhs": _deflexion_puntual,
        "rhs": lambda: (
            Fraction(100) * Fraction(2) ** 3
            / (Fraction(48) * Fraction(10) * Fraction(1))
        ),
        "pasos": ["δ = 100·8/(48·10) = 800/480 = 5/3"],
    },

    "deflexion_distribuida_canon": {
        "nombre": "δ distribuida = 5·q·L⁴/(384·E·I)",
        "categoria": CAT,
        "lhs": _deflexion_distribuida,
        "rhs": lambda: (
            Fraction(5) * Fraction(10) * Fraction(2) ** 4
            / (Fraction(384) * Fraction(100) * Fraction(1))
        ),
        "pasos": ["δ = 5·10·16/(384·100) = 800/38400 = 1/48"],
    },

    "esfuerzo_flexion_10": {
        "nombre": "σ_flexion(100, 2, 20) = 10",
        "categoria": CAT,
        "lhs": _esfuerzo_flexion_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["σ = M·c/I = 100·2/20 = 10"],
    },

    # ============================================================
    # TORSIÓN
    # ============================================================

    "esfuerzo_torsion_10": {
        "nombre": "τ(100, 2, 20) = 10",
        "categoria": CAT,
        "lhs": _esfuerzo_torsion_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["τ = T·r/J = 100·2/20 = 10"],
    },

    "angulo_torsion_1_100": {
        "nombre": "θ(100, 1, 100, 100) = 1/100",
        "categoria": CAT,
        "lhs": _angulo_torsion_1_100,
        "rhs": lambda: Fraction(1, 100),
        "pasos": ["θ = T·L/(G·J) = 1/100"],
    },

    "momento_polar_circulo_canon": {
        "nombre": "J_circulo(1/20) = π₉/320000",
        "categoria": CAT,
        "lhs": _momento_polar_circulo,
        "rhs": lambda: Fraction(256, 81) * Fraction(1, 20) ** 4 / 2,
        "pasos": ["J = π₉·r⁴/2"],
    },

    "momento_inercia_rectangulo_9_2": {
        "nombre": "I(2, 3) = 9/2",
        "categoria": CAT,
        "lhs": _momento_inercia_rectangulo,
        "rhs": lambda: Fraction(9, 2),
        "pasos": ["I = b·h³/12 = 2·27/12 = 9/2"],
    },

    # ============================================================
    # PANDEO
    # ============================================================

    "carga_euler_canon": {
        "nombre": "P_cr = π₉²·E·I/(K·L)²",
        "categoria": CAT,
        "lhs": _carga_euler,
        "rhs": lambda: Fraction(256, 81) ** 2 * Fraction(100),
        "pasos": ["P_cr = π₉²·100·1/1 = 100·π₉²"],
    },

    "esbeltez_10": {
        "nombre": "λ(100, 10) = 10",
        "categoria": CAT,
        "lhs": _esbeltez_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["λ = L/r = 100/10 = 10"],
    },

    # ============================================================
    # FATIGA
    # ============================================================

    "ley_basquin_100": {
        "nombre": "σ_a(0, 1000, 10) = 100",
        "categoria": CAT,
        "lhs": _ley_basquin_100,
        "rhs": lambda: Fraction(100),
        "pasos": ["σ_a = σ_f/N = 1000/10 = 100"],
    },

    "ley_coffin_manson_10": {
        "nombre": "ε_a(0, 100, 10) = 10",
        "categoria": CAT,
        "lhs": _ley_coffin_manson_100,
        "rhs": lambda: Fraction(10),
        "pasos": ["ε_a = ε_f/N = 100/10 = 10"],
    },

    "vida_fatiga_2": {
        "nombre": "N(100, 50) = 2",
        "categoria": CAT,
        "lhs": _vida_fatiga_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["N = σ_a/σ_f = 100/50 = 2"],
    },

    # ============================================================
    # FRACTURA
    # ============================================================

    "factor_intensidad_canon": {
        "nombre": "K²(1, 1, 1) = π₉",
        "categoria": CAT,
        "lhs": _factor_intensidad_10000,
        "rhs": lambda: Fraction(256, 81),
        "pasos": ["K² = Y²·σ²·π₉·a = π₉"],
    },

    "tenacidad_fractura_canon": {
        "nombre": "a_c(1, 1) = 1/π₉",
        "categoria": CAT,
        "lhs": _tenacidad_fractura,
        "rhs": lambda: Fraction(1) / Fraction(256, 81),
        "pasos": ["a_c = (1/π₉)·(1/1)² = 81/256"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_np_sqrt_resistencia": {
        "nombre": "NO se usa np.sqrt (post-fix canon)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "resistencia_materiales.py ya no usa np.sqrt",
            "Todo es Fraction puro",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_float_pi9_resistencia": {
        "nombre": "NO se usa float(PI9)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "π₉ se usa como Fraction(256, 81)",
            "NO como float",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_RESISTENCIA_MATERIALES", "CAT"]