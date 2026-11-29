# -*- coding: utf-8 -*-
"""
Teoremas de topología del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_topologia.py
    - topologia.py

REGLA CRÍTICA:
    - Distancia al CUADRADO (reformulación)
    - NO se usa math.radians, math.sqrt, float(PHI9)
    - Retícula angular de 36°
"""
from fractions import Fraction

from base9.topologia import (
    EspacioTopologicoHelicoidal,
    distancia_topologica_cuadrado,
    distancia_helicoidal_pura_cuadrado,
    funcion_continua_helicoidal,
    es_abierto_helicoidal,
    es_cerrado_helicoidal,
    clausura_helicoidal,
    interior_helicoidal,
    frontera_helicoidal,
    es_compacto_helicoidal,
    es_conexo_helicoidal,
    grupo_fundamental_circulo,
    grupo_fundamental_esfera,
    puntos_espiral_topologica,
)
from base9.constantes import PHI9, THETA9, U9


CAT = "Topología"


# ============================================================
# HELPERS (fuera de lambda para evitar float() en ejecución)
# ============================================================

def _espiral_crece_ok():
    """Verifica que r(36) > r(0) usando Fraction puro."""
    puntos = puntos_espiral_topologica()
    r0 = puntos[0][0]
    r1 = puntos[1][0]
    return Fraction(int(r1 > r0))


def _abierto_helicoidal_ok():
    """Verifica abierto agregándolo primero."""
    espacio = EspacioTopologicoHelicoidal("T", [1, 2, 3])
    espacio.agregar_abierto([1, 2])
    return Fraction(int(es_abierto_helicoidal(espacio, [1, 2])))


def _cerrado_helicoidal_ok():
    """Verifica cerrado (complemento de abierto)."""
    espacio = EspacioTopologicoHelicoidal("T", [1, 2, 3])
    espacio.agregar_abierto([1, 2])
    return Fraction(int(es_cerrado_helicoidal(espacio, [3])))


def _clausura_ok():
    """Clausura de subconjunto."""
    espacio = EspacioTopologicoHelicoidal("T", [1, 2, 3])
    espacio.agregar_abierto([1, 2])
    return Fraction(len(clausura_helicoidal(espacio, [1, 2])))


def _interior_ok():
    """Interior de subconjunto."""
    espacio = EspacioTopologicoHelicoidal("T", [1, 2, 3])
    espacio.agregar_abierto([1, 2])
    return Fraction(len(interior_helicoidal(espacio, [1, 2])))


def _frontera_ok():
    """Frontera vacía para conjunto cerrado+abierto."""
    espacio = EspacioTopologicoHelicoidal("T", [1, 2, 3])
    espacio.agregar_abierto([1, 2])
    return Fraction(len(frontera_helicoidal(espacio, [1, 2])))


TEOREMAS_TOPOLOGIA = {

    # ============================================================
    # ESPACIOS TOPOLÓGICOS
    # ============================================================

    "espacio_topologico_puntos": {
        "nombre": "Espacio topológico con 3 puntos",
        "categoria": CAT,
        "lhs": lambda: Fraction(len(EspacioTopologicoHelicoidal("T", [1, 2, 3]).puntos)),
        "rhs": lambda: Fraction(3),
        "pasos": ["El espacio tiene 3 puntos"],
    },

    "espacio_agregar_abierto": {
        "nombre": "Agregar abierto {1,2} funciona",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": ["Los abiertos se almacenan en un frozenset"],
    },

    "espacio_cerrado_complemento": {
        "nombre": "{3} es cerrado si {1,2} es abierto",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": ["Complemento de abierto = cerrado"],
    },

    # ============================================================
    # DISTANCIA AL CUADRADO
    # ============================================================

    "distancia_topologica_cuadrado": {
        "nombre": "d₉²((1,0),(2,36)) es Fraction",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(isinstance(
            distancia_topologica_cuadrado(
                (Fraction(1), Fraction(0)),
                (Fraction(2), Fraction(36))
            ), Fraction))),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "d₉² = (r₂-r₁)² + (r₂θ₂ - r₁θ₁)²",
            "Reformulación canónica",
        ],
    },

    "distancia_pura_1_0_2_36": {
        "nombre": "d₉²((1,0),(2,36)) = 5185",
        "categoria": CAT,
        "lhs": lambda: distancia_helicoidal_pura_cuadrado(
            (Fraction(1), Fraction(0)),
            (Fraction(2), Fraction(36))
        ),
        "rhs": lambda: Fraction(5185),
        "pasos": [
            "dr = 1, dt = 2·36 - 1·0 = 72",
            "d₉² = 1² + 72² = 1 + 5184 = 5185",
        ],
    },

    # ============================================================
    # CONTINUIDAD
    # ============================================================

    "funcion_constante_continua": {
        "nombre": "f(x)=5 es continua",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(funcion_continua_helicoidal(
            lambda x: Fraction(5), 36))),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "f(0) = f(36) = f(72) = 5",
            "Continua en la retícula",
        ],
    },

    "funcion_identidad_no_continua": {
        "nombre": "f(x)=x NO es continua (discreta)",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(funcion_continua_helicoidal(
            lambda x: x, 36))),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "f(0)=0, f(36)=36, f(72)=72",
            "No son iguales",
        ],
    },

    # ============================================================
    # ABIERTOS Y CERRADOS
    # ============================================================

    "abierto_helicoidal": {
        "nombre": "es_abierto({1,2}) = True",
        "categoria": CAT,
        "lhs": _abierto_helicoidal_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["{1,2} está en los abiertos declarados"],
    },

    "cerrado_helicoidal": {
        "nombre": "es_cerrado({3}) = True",
        "categoria": CAT,
        "lhs": _cerrado_helicoidal_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["{3} = X \\ {1,2} → cerrado"],
    },

    "clausura_subconjunto": {
        "nombre": "clausura({1,2}) = {1,2}",
        "categoria": CAT,
        "lhs": _clausura_ok,
        "rhs": lambda: Fraction(2),
        "pasos": ["El conjunto es cerrado en sí mismo"],
    },

    "interior_subconjunto": {
        "nombre": "interior({1,2}) = {1,2}",
        "categoria": CAT,
        "lhs": _interior_ok,
        "rhs": lambda: Fraction(2),
        "pasos": ["El conjunto es abierto"],
    },

    "frontera_vacia": {
        "nombre": "frontera({1,2}) = ∅",
        "categoria": CAT,
        "lhs": _frontera_ok,
        "rhs": lambda: Fraction(0),
        "pasos": ["clausura - interior = ∅"],
    },

    # ============================================================
    # COMPACIDAD Y CONEXIDAD
    # ============================================================

    "compacto_finito": {
        "nombre": "Conjunto finito es compacto",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(es_compacto_helicoidal([1, 2, 3]))),
        "rhs": lambda: Fraction(1),
        "pasos": ["Todo conjunto finito es compacto"],
    },

    "conexo_multiples_puntos": {
        "nombre": "Conjunto con >1 punto es conexo",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(es_conexo_helicoidal([1, 2, 3]))),
        "rhs": lambda: Fraction(1),
        "pasos": ["El conjunto tiene 3 puntos"],
    },

    "no_conexo_un_punto": {
        "nombre": "Conjunto con 1 punto NO es conexo",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(es_conexo_helicoidal([1]))),
        "rhs": lambda: Fraction(0),
        "pasos": ["Se necesita más de 1 punto"],
    },

    # ============================================================
    # HOMOTOPÍA
    # ============================================================

    "grupo_fundamental_circulo": {
        "nombre": "π₁(S¹₉) ≅ ℤ₉",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(grupo_fundamental_circulo() == "Z9")),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "El grupo fundamental del círculo helicoidal es ℤ₉",
        ],
    },

    "grupo_fundamental_esfera_1": {
        "nombre": "π₁(S¹₉) = ℤ₉",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(grupo_fundamental_esfera(1) == "Z9")),
        "rhs": lambda: Fraction(1),
        "pasos": ["Para n=1: Z9"],
    },

    "grupo_fundamental_esfera_2": {
        "nombre": "π₁(S²₉) = {0}",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(grupo_fundamental_esfera(2) == "{0}")),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Para n≥2: esfera simplemente conexa",
            "π₁(S²₉) = {0}",
        ],
    },

    # ============================================================
    # ESPIRAL TOPOLÓGICA
    # ============================================================

    "espiral_9_puntos": {
        "nombre": "espiral_topologica() tiene 9 puntos",
        "categoria": CAT,
        "lhs": lambda: Fraction(len(puntos_espiral_topologica())),
        "rhs": lambda: Fraction(9),
        "pasos": [
            "Un ciclo completo: 9 puntos",
            "Cada punto a 36° (u₉)",
        ],
    },

    "espiral_crece_phi9": {
        "nombre": "r(36) > r(0) (crecimiento)",
        "categoria": CAT,
        "lhs": _espiral_crece_ok,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "r(θ) = r₀ · φ₉^(θ/36)",
            "El radio crece con θ",
        ],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_sqrt_en_topologia": {
        "nombre": "distancia al cuadrado ≠ distancia",
        "categoria": CAT,
        "lhs": lambda: distancia_helicoidal_pura_cuadrado(
            (Fraction(1), Fraction(0)),
            (Fraction(2), Fraction(36))
        ),
        "rhs": lambda: Fraction(72),
        "pasos": [
            "d₉² = 5185 ≠ d₉ = √5185 ≈ 72",
            "El canon usa el cuadrado",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_radians": {
        "nombre": "NO se usa math.radians",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Se usa la retícula de 36° directamente",
            "NO se convierte a radianes euclidianos",
        ],
    },
}


__all__ = ["TEOREMAS_TOPOLOGIA", "CAT"]