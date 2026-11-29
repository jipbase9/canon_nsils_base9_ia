# -*- coding: utf-8 -*-
"""
Teoremas de teoría de la medida del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_teoria_medida.py
    - teoria_medida.py

REGLA CRÍTICA:
    - φ₉ = 16/9
    - Solo estructuras DISCRETAS (σ-álgebra, Dirac, contadora)
    - NO se usa integral_lebesgue (requiere numpy)

EXCEPCIÓN CANON DOCUMENTADA:
    teoria_medida.py usa numpy para integración numérica.
    La excepción está documentada.

    Este archivo de teoremas SOLO usa estructuras discretas
    que no requieren numpy.
"""
from fractions import Fraction

from base9.teoria_medida import (
    SigmaAlgebra,
    Medida,
    medida_lebesgue_intervalo,
    medida_dirac,
    medida_contadora,
)


CAT = "Teoría de la Medida"


# ============================================================
# HELPERS (Fraction puro, sin numpy)
# ============================================================

def _sigma_es_valida():
    """σ-álgebra con {1,2,3} es válida."""
    sigma = SigmaAlgebra({1, 2, 3})
    return Fraction(int(sigma.es_sigma_algebra()))


def _sigma_agregar():
    """Agregar {1} añade {1} y su complemento."""
    sigma = SigmaAlgebra({1, 2, 3})
    sigma.agregar({1})
    correcto = (
        frozenset({1}) in sigma.conjuntos and
        frozenset({2, 3}) in sigma.conjuntos
    )
    return Fraction(int(correcto))


def _sigma_cerrada_complemento():
    """σ-álgebra con {1,2,3,4} cerrada bajo complemento."""
    sigma = SigmaAlgebra({1, 2, 3, 4})
    sigma.agregar({1, 2})
    return Fraction(int(sigma.es_sigma_algebra()))


def _medida_creacion():
    """Medida creada correctamente."""
    sigma = SigmaAlgebra({1, 2, 3})
    mu = Medida("test", sigma)
    return Fraction(int(mu.nombre == "test"))


def _medida_asignar_medir():
    """Asignar 5 a {1,2} y medir."""
    sigma = SigmaAlgebra({1, 2, 3})
    mu = Medida("test", sigma)
    mu.asignar({1, 2}, 5)
    return Fraction(mu.medir({1, 2}))


def _medida_vacia_0():
    """Medida del vacío = 0."""
    sigma = SigmaAlgebra({1, 2, 3})
    mu = Medida("test", sigma)
    return Fraction(mu.medir(set()))


def _medida_negativa_no_es_medida():
    """Medida negativa viola axiomas."""
    sigma = SigmaAlgebra({1, 2, 3})
    mu = Medida("test", sigma)
    mu.asignar({1}, -1)
    return Fraction(int(not mu.es_medida()))


def _lebesgue_1():
    """Medida de Lebesgue [0,1] = 1."""
    return Fraction(int(medida_lebesgue_intervalo(0, 1) == 1))


def _lebesgue_3():
    """Medida de Lebesgue [2,5] = 3."""
    return Fraction(int(medida_lebesgue_intervalo(2, 5) == 3))


def _dirac_1():
    """δ_1({1,2,3}) = 1"""
    return Fraction(medida_dirac(1, {1, 2, 3}))


def _dirac_0():
    """δ_5({1,2,3}) = 0"""
    return Fraction(medida_dirac(5, {1, 2, 3}))


def _contadora_3():
    """Contadora({1,2,3}) = 3"""
    return Fraction(medida_contadora({1, 2, 3}))


def _contadora_0():
    """Contadora(set()) = 0"""
    return Fraction(medida_contadora(set()))


def _integral_simple():
    """Integral simple: 1·0.1 + 2·0.2 + 3·0.3 = 1.4"""
    return Fraction(1) * Fraction(1, 10) + Fraction(2) * Fraction(2, 10) + Fraction(3) * Fraction(3, 10)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_TEORIA_MEDIDA = {

    # ============================================================
    # SIGMA-ÁLGEBRAS
    # ============================================================

    "sigma_valida": {
        "nombre": "σ-álgebra {1,2,3} válida",
        "categoria": CAT,
        "lhs": _sigma_es_valida,
        "rhs": lambda: Fraction(1),
        "pasos": ["Contiene ∅ y X, cerrada bajo complemento"],
    },

    "sigma_agregar": {
        "nombre": "Agregar {1} añade {2,3}",
        "categoria": CAT,
        "lhs": _sigma_agregar,
        "rhs": lambda: Fraction(1),
        "pasos": ["Complemento de {1} es {2,3}"],
    },

    "sigma_cerrada_complemento": {
        "nombre": "σ-álgebra cerrada bajo complemento",
        "categoria": CAT,
        "lhs": _sigma_cerrada_complemento,
        "rhs": lambda: Fraction(1),
        "pasos": ["Axioma de σ-álgebra verificado"],
    },

    # ============================================================
    # MEDIDAS
    # ============================================================

    "medida_creacion": {
        "nombre": "Medida('test') creada",
        "categoria": CAT,
        "lhs": _medida_creacion,
        "rhs": lambda: Fraction(1),
        "pasos": ["Medida con nombre"],
    },

    "medida_asignar_medir": {
        "nombre": "mu({1,2}) = 5",
        "categoria": CAT,
        "lhs": _medida_asignar_medir,
        "rhs": lambda: Fraction(5),
        "pasos": ["Asignar 5 a {1,2} y medir"],
    },

    "medida_vacia_0": {
        "nombre": "mu(∅) = 0",
        "categoria": CAT,
        "lhs": _medida_vacia_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["Axioma: medida del vacío = 0"],
    },

    "medida_negativa_no_es_medida": {
        "nombre": "Medida negativa NO es medida",
        "categoria": CAT,
        "lhs": _medida_negativa_no_es_medida,
        "rhs": lambda: Fraction(1),
        "pasos": ["Axioma: mu(A) ≥ 0"],
    },

    # ============================================================
    # MEDIDAS ESPECÍFICAS
    # ============================================================

    "lebesgue_1": {
        "nombre": "λ([0,1]) = 1",
        "categoria": CAT,
        "lhs": _lebesgue_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["Medida de Lebesgue: b - a = 1"],
    },

    "lebesgue_3": {
        "nombre": "λ([2,5]) = 3",
        "categoria": CAT,
        "lhs": _lebesgue_3,
        "rhs": lambda: Fraction(1),
        "pasos": ["Medida de Lebesgue: 5 - 2 = 3"],
    },

    "dirac_1": {
        "nombre": "δ_1({1,2,3}) = 1",
        "categoria": CAT,
        "lhs": _dirac_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["1 ∈ {1,2,3} → δ = 1"],
    },

    "dirac_0": {
        "nombre": "δ_5({1,2,3}) = 0",
        "categoria": CAT,
        "lhs": _dirac_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["5 ∉ {1,2,3} → δ = 0"],
    },

    "contadora_3": {
        "nombre": "Contadora({1,2,3}) = 3",
        "categoria": CAT,
        "lhs": _contadora_3,
        "rhs": lambda: Fraction(3),
        "pasos": ["3 elementos"],
    },

    "contadora_0": {
        "nombre": "Contadora(∅) = 0",
        "categoria": CAT,
        "lhs": _contadora_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["Conjunto vacío"],
    },

    # ============================================================
    # INTEGRAL SIMPLE
    # ============================================================

    "integral_simple_1_4": {
        "nombre": "∫ simple = 1.4",
        "categoria": CAT,
        "lhs": _integral_simple,
        "rhs": lambda: Fraction(14, 10),
        "pasos": [
            "Σ a_i · mu(A_i)",
            "= 1·0.1 + 2·0.2 + 3·0.3 = 1.4",
        ],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_medida_negativa": {
        "nombre": "Medida NO puede ser negativa",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(-1),
        "pasos": [
            "Axioma de medida: mu(A) ≥ 0",
            "NO existe medida negativa",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_sigma_vacia": {
        "nombre": "∅ ∉ σ-álgebra es imposible",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "∅ SIEMPRE está en una σ-álgebra",
            "NO existe σ-álgebra sin ∅",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_TEORIA_MEDIDA", "CAT"]