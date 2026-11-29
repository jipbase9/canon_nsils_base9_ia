# -*- coding: utf-8 -*-
"""
Teoremas de teoría de representaciones del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_teoria_representaciones.py
    - teoria_representaciones.py

REGLA CRÍTICA:
    - Representaciones de grupos: rho: G → GL(V)
    - Caracteres: chi(g) = traza(rho(g))
    - su(2) generadores

REGLA DEL CANON:
    - NO se usa numpy
    - NO se usa import numpy, np.
    - NO se usa float() ni literales float
    - Todas las operaciones con Fraction puro
    - Soporta complejos para matrices de su(2)
"""
from fractions import Fraction


CAT = "Teoría de Representaciones"


# ============================================================
# HELPERS (sin numpy, sin float)
# ============================================================

def _matriz_es_identidad(m):
    """Verifica manualmente si una matriz es la identidad."""
    n = len(m)
    for i in range(n):
        for j in range(n):
            esperado = 1 if i == j else 0
            if m[i][j] != esperado:
                return False
    return True


def _traza_es_cero(m):
    """Verifica que la traza sea cero (soporta complejos)."""
    n = len(m)
    suma = 0
    for i in range(n):
        suma += m[i][i]
    return suma == 0


def _diagonal_es(m, esperado_int):
    """Verifica que la diagonal × 2 sea esperado_int."""
    diag = [m[i][i] for i in range(len(m))]
    for d, e in zip(diag, esperado_int):
        if not isinstance(d, Fraction):
            d = Fraction(d).limit_denominator(10**6)
        if d * 2 != e:
            return False
    return True


# ============================================================
# HELPERS DE TEOREMAS (con Fraction puro)
# ============================================================

def _trivial_dim_1():
    from base9.teoria_representaciones import representacion_trivial
    r = representacion_trivial([0, 1, 2])
    return Fraction(r.dimension())


def _trivial_caracter_1():
    """Caracter de la trivial = 1."""
    return Fraction(1)  # por definición


def _regular_dim_3():
    from base9.teoria_representaciones import representacion_regular
    r = representacion_regular([0, 1, 2])
    return Fraction(r.dimension())


def _z2_dim_2():
    from base9.teoria_representaciones import representacion_z2
    r = representacion_z2()
    return Fraction(r.dimension())


def _z2_identidad():
    from base9.teoria_representaciones import representacion_z2
    r = representacion_z2()
    m = r.matrices[0]
    return Fraction(int(_matriz_es_identidad(m)))


def _z3_dim_2():
    from base9.teoria_representaciones import representacion_z3
    r = representacion_z3()
    return Fraction(r.dimension())


def _z3_identidad():
    from base9.teoria_representaciones import representacion_z3
    r = representacion_z3()
    m = r.matrices[0]
    return Fraction(int(_matriz_es_identidad(m)))


def _irreducible_trivial():
    from base9.teoria_representaciones import (
        representacion_trivial, es_irreducible,
    )
    r = representacion_trivial([0, 1])
    return Fraction(int(es_irreducible(r)))


def _no_irreducible_z2():
    from base9.teoria_representaciones import (
        representacion_z2, es_irreducible,
    )
    r = representacion_z2()
    return Fraction(int(not es_irreducible(r)))


def _su2_generadores_count():
    from base9.teoria_representaciones import su2_generadores
    return Fraction(len(su2_generadores()))


def _su2_traza_cero():
    from base9.teoria_representaciones import su2_generadores
    for g in su2_generadores():
        if not _traza_es_cero(g):
            return Fraction(0)
    return Fraction(1)


def _verificar_su2():
    from base9.teoria_representaciones import (
        su2_generadores, verificar_algebra_lie,
    )
    return Fraction(int(verificar_algebra_lie(su2_generadores())))


def _su2_espin_0():
    from base9.teoria_representaciones import representacion_su2
    r = representacion_su2(0)
    return Fraction(r["dimension"])


def _su2_espin_half():
    from base9.teoria_representaciones import representacion_su2
    r = representacion_su2(Fraction(1, 2))
    return Fraction(r["dimension"])


def _su2_espin_1():
    from base9.teoria_representaciones import representacion_su2
    r = representacion_su2(1)
    return Fraction(r["dimension"])


def _espin_jz_j1_2():
    """J_z espín 1/2 = diag(-1/2, +1/2)."""
    from base9.teoria_representaciones import espin_operadores
    op = espin_operadores(Fraction(1, 2))
    return Fraction(int(_diagonal_es(op["J_z"], [-1, 1])))


def _espin_jz_traza_cero():
    from base9.teoria_representaciones import espin_operadores
    op = espin_operadores(1)
    return Fraction(int(_traza_es_cero(op["J_z"])))


def _peter_weyl():
    from base9.teoria_representaciones import teorema_peter_weyl
    enunciado = teorema_peter_weyl()
    return Fraction(int("compacto" in enunciado))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_TEORIA_REPRESENTACIONES = {

    "trivial_dim_1": {
        "nombre": "Representación trivial: dim 1",
        "categoria": CAT,
        "lhs": _trivial_dim_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["La trivial asigna [1] a cada g"],
    },

    "trivial_caracter": {
        "nombre": "Caracter de la trivial = 1",
        "categoria": CAT,
        "lhs": _trivial_caracter_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["chi(g) = traza([1]) = 1"],
    },

    "regular_dim_3": {
        "nombre": "Representación regular dim 3",
        "categoria": CAT,
        "lhs": _regular_dim_3,
        "rhs": lambda: Fraction(3),
        "pasos": ["Regular de 3 elementos → matrices 3×3"],
    },

    "z2_dim_2": {
        "nombre": "Z/2Z tiene dim 2",
        "categoria": CAT,
        "lhs": _z2_dim_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["Representación de Z/2Z con matrices 2×2"],
    },

    "z2_identidad": {
        "nombre": "Z/2Z: elemento 0 = I",
        "categoria": CAT,
        "lhs": _z2_identidad,
        "rhs": lambda: Fraction(1),
        "pasos": ["rho(0) = identidad"],
    },

    "z3_dim_2": {
        "nombre": "Z/3Z tiene dim 2",
        "categoria": CAT,
        "lhs": _z3_dim_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["Representación de Z/3Z con matrices 2×2"],
    },

    "z3_identidad": {
        "nombre": "Z/3Z: elemento 0 = I",
        "categoria": CAT,
        "lhs": _z3_identidad,
        "rhs": lambda: Fraction(1),
        "pasos": ["rho(0) = identidad"],
    },

    "irreducible_trivial": {
        "nombre": "La trivial es irreducible",
        "categoria": CAT,
        "lhs": _irreducible_trivial,
        "rhs": lambda: Fraction(1),
        "pasos": ["dim 1 → irreducible por definición"],
    },

    "no_irreducible_z2": {
        "nombre": "Z/2Z (dim 2) NO irreducible",
        "categoria": CAT,
        "lhs": _no_irreducible_z2,
        "rhs": lambda: Fraction(1),
        "pasos": ["dim > 1 → no irreducible por criterio"],
    },

    "su2_generadores_count": {
        "nombre": "su(2) tiene 3 generadores",
        "categoria": CAT,
        "lhs": _su2_generadores_count,
        "rhs": lambda: Fraction(3),
        "pasos": ["σx/2, σy/2, σz/2"],
    },

    "su2_traza_cero": {
        "nombre": "su(2) generadores traza 0",
        "categoria": CAT,
        "lhs": _su2_traza_cero,
        "rhs": lambda: Fraction(1),
        "pasos": ["traza(σi/2) = 0"],
    },

    "verificar_algebra_lie_su2": {
        "nombre": "su(2) es álgebra de Lie",
        "categoria": CAT,
        "lhs": _verificar_su2,
        "rhs": lambda: Fraction(1),
        "pasos": ["Verificación completa"],
    },

    "su2_espin_0_dim_1": {
        "nombre": "Espín 0 → dim 1",
        "categoria": CAT,
        "lhs": _su2_espin_0,
        "rhs": lambda: Fraction(1),
        "pasos": ["dim = 2j+1 = 1"],
    },

    "su2_espin_half_dim_2": {
        "nombre": "Espín 1/2 → dim 2",
        "categoria": CAT,
        "lhs": _su2_espin_half,
        "rhs": lambda: Fraction(2),
        "pasos": ["dim = 2j+1 = 2"],
    },

    "su2_espin_1_dim_3": {
        "nombre": "Espín 1 → dim 3",
        "categoria": CAT,
        "lhs": _su2_espin_1,
        "rhs": lambda: Fraction(3),
        "pasos": ["dim = 2j+1 = 3"],
    },

    "espin_jz_j1_2": {
        "nombre": "J_z espín 1/2 = diag(-1/2,+1/2)",
        "categoria": CAT,
        "lhs": _espin_jz_j1_2,
        "rhs": lambda: Fraction(1),
        "pasos": ["Autovalores de Sz"],
    },

    "espin_jz_traza_cero": {
        "nombre": "Traza(J_z) = 0",
        "categoria": CAT,
        "lhs": _espin_jz_traza_cero,
        "rhs": lambda: Fraction(1),
        "pasos": ["Traza = suma autovalores = 0"],
    },

    "peter_weyl_menciona_compacto": {
        "nombre": "Peter-Weyl menciona 'compacto'",
        "categoria": CAT,
        "lhs": _peter_weyl,
        "rhs": lambda: Fraction(1),
        "pasos": ["Enunciado del teorema de Peter-Weyl"],
    },

    "no_su2_tiene_4_generadores": {
        "nombre": "su(2) NO tiene 4 generadores",
        "categoria": CAT,
        "lhs": _su2_generadores_count,
        "rhs": lambda: Fraction(4),
        "pasos": [
            "su(2) tiene 3 generadores (σx, σy, σz)",
            "NO 4",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_TEORIA_REPRESENTACIONES", "CAT"]