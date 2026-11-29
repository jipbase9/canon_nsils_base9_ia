# -*- coding: utf-8 -*-
"""
Teoremas de sólidos NSils del canon Base 9.

Extraídos LITERALMENTE de:
    - base9/solidos_nsils.py

REGLA CRÍTICA:
    - 12 vértices por capa
    - 9 capas trinitarias
    - 108 vértices totales
    - F0_HZ = 81/2 (frecuencia base MI)
    - Aspect 16:9 = φ₉
    - TODOS los valores son Fraction
"""
from fractions import Fraction

from base9.solidos_nsils import (
    SOLIDOS_NSILS,
    listar_solidos,
    obtener_solido,
    indices_capa,
    generar_vertices_nsils,
    generar_aristas_nsils,
    generar_caras_nsils,
    VERTICES_POR_CAPA,
    N_CAPAS_NSILS,
    TOTAL_VERTICES,
    F0_HZ,
)


CAT = "Sólidos NSils"


# ============================================================
# HELPERS
# ============================================================

def _vertices_por_capa_12():
    return Fraction(VERTICES_POR_CAPA)


def _n_capas_9():
    return Fraction(N_CAPAS_NSILS)


def _total_vertices_108():
    return Fraction(TOTAL_VERTICES)


def _f0_hz_81_2():
    return F0_HZ


def _solidos_count_5():
    return Fraction(len(SOLIDOS_NSILS))


def _listar_solidos_count():
    return Fraction(len(listar_solidos()))


def _obtener_eneatetraedro_n_4():
    s = obtener_solido("eneatetraedro")
    return Fraction(s["n"])


def _obtener_eneatacubo_n_6():
    s = obtener_solido("eneatacubo")
    return Fraction(s["n"])


def _obtener_eneataoctaedro_n_8():
    s = obtener_solido("eneataoctaedro")
    return Fraction(s["n"])


def _obtener_eneatadodecaedro_n_12():
    s = obtener_solido("eneatadodecaedro")
    return Fraction(s["n"])


def _obtener_eneataicosaedro_n_20():
    s = obtener_solido("eneataicosaedro")
    return Fraction(s["n"])


def _cada_solido_tiene_108_vertices():
    """Todos los sólidos tienen 108 vértices."""
    for nombre in SOLIDOS_NSILS:
        s = SOLIDOS_NSILS[nombre]
        if s["vertices"] != 108:
            return Fraction(0)
    return Fraction(1)


def _cada_solido_tiene_9_capas():
    """Todos los sólidos tienen 9 capas."""
    for nombre in SOLIDOS_NSILS:
        s = SOLIDOS_NSILS[nombre]
        if s["capas"] != 9:
            return Fraction(0)
    return Fraction(1)


def _cada_solido_aspect_16_9():
    """Todos los sólidos tienen aspect 16:9."""
    for nombre in SOLIDOS_NSILS:
        s = SOLIDOS_NSILS[nombre]
        if s["aspect"] != "16:9":
            return Fraction(0)
    return Fraction(1)


def _indices_capa_0():
    """Indices capa 0 = [0..11]."""
    return Fraction(len(indices_capa(0)))


def _indices_capa_8():
    """Indices capa 8 = [96..107]."""
    idx = indices_capa(8)
    return Fraction(idx[0] + idx[-1])


def _generar_vertices_count():
    """generar_vertices devuelve 108 vértices."""
    vertices = generar_vertices_nsils("eneatetraedro")
    return Fraction(len(vertices))


def _generar_aristas_count():
    """generar_aristas devuelve count > 0."""
    aristas = generar_aristas_nsils("eneatetraedro")
    return Fraction(int(len(aristas) > 0))


def _generar_caras_count():
    """generar_caras devuelve count > 0."""
    caras = generar_caras_nsils("eneatetraedro")
    return Fraction(int(len(caras) > 0))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_SOLIDOS_NSILS = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "vertices_por_capa_12": {
        "nombre": "VERTICES_POR_CAPA = 12",
        "categoria": CAT,
        "lhs": _vertices_por_capa_12,
        "rhs": lambda: Fraction(12),
        "pasos": ["Retícula cromática de 12 notas"],
    },

    "n_capas_9": {
        "nombre": "N_CAPAS_NSILS = 9",
        "categoria": CAT,
        "lhs": _n_capas_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 capas trinitarias"],
    },

    "total_vertices_108": {
        "nombre": "TOTAL_VERTICES = 108",
        "categoria": CAT,
        "lhs": _total_vertices_108,
        "rhs": lambda: Fraction(108),
        "pasos": ["12 × 9 = 108"],
    },

    "f0_hz_81_2": {
        "nombre": "F0_HZ = 81/2 = 40.5",
        "categoria": CAT,
        "lhs": _f0_hz_81_2,
        "rhs": lambda: Fraction(81, 2),
        "pasos": ["Frecuencia fundamental del canon"],
    },

    # ============================================================
    # SÓLIDOS
    # ============================================================

    "solidos_count_5": {
        "nombre": "SOLIDOS_NSILS tiene 5 sólidos",
        "categoria": CAT,
        "lhs": _solidos_count_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["tetraedro, cubo, octaedro, dodecaedro, icosaedro"],
    },

    "listar_solidos_count_5": {
        "nombre": "listar_solidos() = 5",
        "categoria": CAT,
        "lhs": _listar_solidos_count,
        "rhs": lambda: Fraction(5),
        "pasos": ["Lista de 5 sólidos"],
    },

    "eneatetraedro_n_4": {
        "nombre": "Eneatetraedro: n = 4",
        "categoria": CAT,
        "lhs": _obtener_eneatetraedro_n_4,
        "rhs": lambda: Fraction(4),
        "pasos": ["Tetraedro = 4 caras"],
    },

    "eneatacubo_n_6": {
        "nombre": "Eneatacubo: n = 6",
        "categoria": CAT,
        "lhs": _obtener_eneatacubo_n_6,
        "rhs": lambda: Fraction(6),
        "pasos": ["Cubo = 6 caras"],
    },

    "eneataoctaedro_n_8": {
        "nombre": "Eneataoctaedro: n = 8",
        "categoria": CAT,
        "lhs": _obtener_eneataoctaedro_n_8,
        "rhs": lambda: Fraction(8),
        "pasos": ["Octaedro = 8 caras"],
    },

    "eneatadodecaedro_n_12": {
        "nombre": "Eneatadodecaedro: n = 12",
        "categoria": CAT,
        "lhs": _obtener_eneatadodecaedro_n_12,
        "rhs": lambda: Fraction(12),
        "pasos": ["Dodecaedro = 12 caras"],
    },

    "eneataicosaedro_n_20": {
        "nombre": "Eneataicosaedro: n = 20",
        "categoria": CAT,
        "lhs": _obtener_eneataicosaedro_n_20,
        "rhs": lambda: Fraction(20),
        "pasos": ["Icosaedro = 20 caras"],
    },

    # ============================================================
    # PROPIEDADES COMUNES
    # ============================================================

    "cada_solido_108_vertices": {
        "nombre": "Todos los sólidos tienen 108 vértices",
        "categoria": CAT,
        "lhs": _cada_solido_tiene_108_vertices,
        "rhs": lambda: Fraction(1),
        "pasos": ["12 × 9 = 108"],
    },

    "cada_solido_9_capas": {
        "nombre": "Todos los sólidos tienen 9 capas",
        "categoria": CAT,
        "lhs": _cada_solido_tiene_9_capas,
        "rhs": lambda: Fraction(1),
        "pasos": ["Estructura trinitaria"],
    },

    "cada_solido_aspect_16_9": {
        "nombre": "Todos los sólidos: aspect 16:9",
        "categoria": CAT,
        "lhs": _cada_solido_aspect_16_9,
        "rhs": lambda: Fraction(1),
        "pasos": ["Aspect ratio = φ₉"],
    },

    # ============================================================
    # ÍNDICES DE CAPA
    # ============================================================

    "indices_capa_0_12": {
        "nombre": "indices_capa(0) = 12 elementos",
        "categoria": CAT,
        "lhs": _indices_capa_0,
        "rhs": lambda: Fraction(12),
        "pasos": ["Capa 0: índices 0..11"],
    },

    "indices_capa_8_extremos": {
        "nombre": "indices_capa(8): 96 + 107 = 203",
        "categoria": CAT,
        "lhs": _indices_capa_8,
        "rhs": lambda: Fraction(203),
        "pasos": [
            "Capa 8: índices 96..107",
            "96 + 107 = 203",
        ],
    },

    # ============================================================
    # GENERACIÓN
    # ============================================================

    "generar_vertices_108": {
        "nombre": "generar_vertices_nsils devuelve 108",
        "categoria": CAT,
        "lhs": _generar_vertices_count,
        "rhs": lambda: Fraction(108),
        "pasos": ["12 vértices × 9 capas = 108"],
    },

    "generar_aristas_mayor_0": {
        "nombre": "generar_aristas_nsils > 0",
        "categoria": CAT,
        "lhs": _generar_aristas_count,
        "rhs": lambda: Fraction(1),
        "pasos": ["Aristas horizontales + verticales"],
    },

    "generar_caras_mayor_0": {
        "nombre": "generar_caras_nsils > 0",
        "categoria": CAT,
        "lhs": _generar_caras_count,
        "rhs": lambda: Fraction(1),
        "pasos": ["Caras triangulares por capa"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_360_grados": {
        "nombre": "Retícula ≠ 360°",
        "categoria": CAT,
        "lhs": lambda: Fraction(36),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa retícula de 36°",
            "NO usa 360° euclidiano",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_SOLIDOS_NSILS", "CAT"]