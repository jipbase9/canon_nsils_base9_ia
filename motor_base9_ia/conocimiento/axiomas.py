# -*- coding: utf-8 -*-
"""
Axiomas del canon Base 9.

Extraídos del Código Fuente, los Tratados y los tests.
TODOS los valores son Fraction puro.

REGLA FUNDAMENTAL:
    - CERO float en axiomas.
    - CERO math/numpy en axiomas.
    - Solo Fraction e int.
    - CS9 = Fraction(684, 2) = 342 = 420₉
"""
from fractions import Fraction

from base9.constantes import (
    PHI9, PSI9, DELTA9, PI9, T9, E9, N09,
    F0, CS9, C9, U9, THETA9,
)


# ============================================================
# CATEGORÍAS DE AXIOMAS
# ============================================================

CATEGORIA_ALGEBRAICA = "algebraica"
CATEGORIA_FISICA = "fisica"
CATEGORIA_ANGULAR = "angular"
CATEGORIA_DERIVADA = "derivada"
CATEGORIA_LOGICA = "logica"
CATEGORIA_TRIG = "trigonometrica"
CATEGORIA_COSMOLOGICA = "cosmologica"
CATEGORIA_CUANTICA = "cuantica"


# ============================================================
# AXIOMAS ALGEBRAICOS
# ============================================================

AXIOMA_PHI9 = {
    "simbolo": "φ₉",
    "alias": ["PHI9", "phi9", "φ9"],
    "valor": PHI9,
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "Razón áurea helicoidal",
    "formula": "16/9",
}

AXIOMA_PSI9 = {
    "simbolo": "ψ₉",
    "alias": ["PSI9", "psi9", "ψ9"],
    "valor": PSI9,
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "Conjugado helicoidal",
    "formula": "3/16",
}

AXIOMA_DELTA9 = {
    "simbolo": "δ₉",
    "alias": ["DELTA9", "delta9", "δ9"],
    "valor": DELTA9,
    "categoria": CATEGORIA_DERIVADA,
    "descripcion": "Discriminante helicoidal",
    "formula": "229/144",
}

AXIOMA_PI9 = {
    "simbolo": "π₉",
    "alias": ["PI9", "pi9", "π9"],
    "valor": PI9,
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "π helicoidal",
    "formula": "256/81",
}

AXIOMA_T9 = {
    "simbolo": "T₉",
    "alias": ["T9", "t9"],
    "valor": T9,
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "Constante temporal",
    "formula": "1/3",
}

AXIOMA_E9 = {
    "simbolo": "e₉",
    "alias": ["E9", "e9"],
    "valor": E9,
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "Constante de escala",
    "formula": "9",
}

AXIOMA_N09 = {
    "simbolo": "N₀₉",
    "alias": ["N09", "n09", "N0_9"],
    "valor": N09,
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "Factor de normalización",
    "formula": "9/10",
}

# ============================================================
# ✅ NUEVOS AXIOMAS — Identidad Maestra
# ============================================================
AXIOMA_GAMMA9 = {
    "simbolo": "γ₉",
    "alias": ["GAMMA9", "gamma9", "γ9"],
    "valor": Fraction(9, 8),
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "Escala complementaria de φ₉",
    "formula": "9/8",
}

AXIOMA_ALPHA9 = {
    "simbolo": "α₉",
    "alias": ["ALPHA9", "alpha9", "α9"],
    "valor": Fraction(8, 121),
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "Estructura fina — recíproca de β₉",
    "formula": "8/121",
}

AXIOMA_BETA9 = {
    "simbolo": "β₉",
    "alias": ["BETA9", "beta9", "β9"],
    "valor": Fraction(121, 8),
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "Escala estructural — recíproca de α₉",
    "formula": "121/8",
}


# --- NUEVO AXIOMA: Unidad Imaginaria ---
AXIOMA_I9 = {
    "simbolo": "i₉",
    "alias": ["I9", "i9"],
    "valor": Fraction(0),  # Parte real de (0, 1)
    "categoria": CATEGORIA_ALGEBRAICA,
    "descripcion": "Unidad imaginaria helicoidal (0, 1)",
    "formula": "(0, 1)",
}


# ============================================================
# AXIOMAS FÍSICOS
# ============================================================

AXIOMA_F0 = {
    "simbolo": "f₀",
    "alias": ["F0", "f0"],
    "valor": F0,
    "categoria": CATEGORIA_FISICA,
    "descripcion": "Frecuencia fundamental MI",
    "formula": "81/2 Hz",
}

AXIOMA_CS9 = {
    "simbolo": "c_s,9",
    "alias": ["CS9", "cs9", "c_s_9"],
    "valor": CS9,
    "categoria": CATEGORIA_FISICA,
    "descripcion": "Velocidad del sonido",
    "formula": "342 m/s = 420₉",
}

AXIOMA_C9 = {
    "simbolo": "c₉",
    "alias": ["C9", "c9"],
    "valor": Fraction(C9),
    "categoria": CATEGORIA_FISICA,
    "descripcion": "Velocidad de la luz helicoidal",
    "formula": "9",
}


# ============================================================
# AXIOMAS ANGULARES
# ============================================================

AXIOMA_THETA9 = {
    "simbolo": "Θ₉",
    "alias": ["THETA9", "theta9", "Θ9"],
    "valor": Fraction(THETA9),
    "categoria": CATEGORIA_ANGULAR,
    "descripcion": "Círculo pleno helicoidal",
    "formula": "324°",
}

AXIOMA_U9 = {
    "simbolo": "u₉",
    "alias": ["U9", "u9"],
    "valor": Fraction(U9),
    "categoria": CATEGORIA_ANGULAR,
    "descripcion": "Unidad angular",
    "formula": "36°",
}


# ============================================================
# AXIOMAS LÓGICOS (LH9)
# ============================================================

AXIOMA_V9 = {
    "simbolo": "V₉",
    "alias": ["V9", "v9"],
    "valor": Fraction(9),
    "categoria": CATEGORIA_LOGICA,
    "descripcion": "Valores de verdad LH9 (elemento neutro)",
    "formula": "9",
}


# ============================================================
# AXIOMAS TRIGONOMÉTRICOS
# ============================================================

# --- sin₉ ---
AXIOMA_SIN9_0 = {
    "simbolo": "sin₉(0)",
    "alias": ["SIN9_0", "sin9_0"],
    "valor": Fraction(0),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 0°",
    "formula": "0",
}

AXIOMA_SIN9_36 = {
    "simbolo": "sin₉(36)",
    "alias": ["SIN9_36", "sin9_36"],
    "valor": Fraction(4, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 36°",
    "formula": "4/9",
}

AXIOMA_SIN9_72 = {
    "simbolo": "sin₉(72)",
    "alias": ["SIN9_72", "sin9_72"],
    "valor": Fraction(8, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 72°",
    "formula": "8/9",
}

AXIOMA_SIN9_108 = {
    "simbolo": "sin₉(108)",
    "alias": ["SIN9_108", "sin9_108"],
    "valor": Fraction(8, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 108°",
    "formula": "8/9",
}

AXIOMA_SIN9_144 = {
    "simbolo": "sin₉(144)",
    "alias": ["SIN9_144", "sin9_144"],
    "valor": Fraction(4, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 144°",
    "formula": "4/9",
}

AXIOMA_SIN9_162 = {
    "simbolo": "sin₉(162)",
    "alias": ["SIN9_162", "sin9_162"],
    "valor": Fraction(-4, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 162°",
    "formula": "-4/9",
}

AXIOMA_SIN9_180 = {
    "simbolo": "sin₉(180)",
    "alias": ["SIN9_180", "sin9_180"],
    "valor": Fraction(-4, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 180°",
    "formula": "-4/9",
}

AXIOMA_SIN9_216 = {
    "simbolo": "sin₉(216)",
    "alias": ["SIN9_216", "sin9_216"],
    "valor": Fraction(-8, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 216°",
    "formula": "-8/9",
}

AXIOMA_SIN9_243 = {
    "simbolo": "sin₉(243)",
    "alias": ["SIN9_243", "sin9_243"],
    "valor": Fraction(-1),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 243°",
    "formula": "-1",
}

AXIOMA_SIN9_288 = {
    "simbolo": "sin₉(288)",
    "alias": ["SIN9_288", "sin9_288"],
    "valor": Fraction(-8, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 288°",
    "formula": "-8/9",
}

AXIOMA_SIN9_324 = {
    "simbolo": "sin₉(324)",
    "alias": ["SIN9_324", "sin9_324"],
    "valor": Fraction(0),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Seno helicoidal de 324°",
    "formula": "0",
}

# --- cos₉ ---
AXIOMA_COS9_0 = {
    "simbolo": "cos₉(0)",
    "alias": ["COS9_0", "cos9_0"],
    "valor": Fraction(1),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 0°",
    "formula": "1",
}

AXIOMA_COS9_36 = {
    "simbolo": "cos₉(36)",
    "alias": ["COS9_36", "cos9_36"],
    "valor": Fraction(8, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 36°",
    "formula": "8/9",
}

AXIOMA_COS9_72 = {
    "simbolo": "cos₉(72)",
    "alias": ["COS9_72", "cos9_72"],
    "valor": Fraction(4, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 72°",
    "formula": "4/9",
}

AXIOMA_COS9_108 = {
    "simbolo": "cos₉(108)",
    "alias": ["COS9_108", "cos9_108"],
    "valor": Fraction(-4, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 108°",
    "formula": "-4/9",
}

AXIOMA_COS9_144 = {
    "simbolo": "cos₉(144)",
    "alias": ["COS9_144", "cos9_144"],
    "valor": Fraction(-8, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 144°",
    "formula": "-8/9",
}

AXIOMA_COS9_162 = {
    "simbolo": "cos₉(162)",
    "alias": ["COS9_162", "cos9_162"],
    "valor": Fraction(-4, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 162°",
    "formula": "-4/9",
}

AXIOMA_COS9_180 = {
    "simbolo": "cos₉(180)",
    "alias": ["COS9_180", "cos9_180"],
    "valor": Fraction(-8, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 180°",
    "formula": "-8/9",
}

AXIOMA_COS9_216 = {
    "simbolo": "cos₉(216)",
    "alias": ["COS9_216", "cos9_216"],
    "valor": Fraction(-4, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 216°",
    "formula": "-4/9",
}

AXIOMA_COS9_243 = {
    "simbolo": "cos₉(243)",
    "alias": ["COS9_243", "cos9_243"],
    "valor": Fraction(0),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 243°",
    "formula": "0",
}

AXIOMA_COS9_288 = {
    "simbolo": "cos₉(288)",
    "alias": ["COS9_288", "cos9_288"],
    "valor": Fraction(4, 9),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 288°",
    "formula": "4/9",
}

AXIOMA_COS9_324 = {
    "simbolo": "cos₉(324)",
    "alias": ["COS9_324", "cos9_324"],
    "valor": Fraction(1),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Coseno helicoidal de 324°",
    "formula": "1",
}

# --- tan₉ ---
AXIOMA_TAN9_0 = {
    "simbolo": "tan₉(0)",
    "alias": ["TAN9_0", "tan9_0"],
    "valor": Fraction(0),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Tangente helicoidal de 0°",
    "formula": "0",
}

AXIOMA_TAN9_36 = {
    "simbolo": "tan₉(36)",
    "alias": ["TAN9_36", "tan9_36"],
    "valor": Fraction(1, 2),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Tangente helicoidal de 36°",
    "formula": "1/2",
}

AXIOMA_TAN9_72 = {
    "simbolo": "tan₉(72)",
    "alias": ["TAN9_72", "tan9_72"],
    "valor": Fraction(2),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Tangente helicoidal de 72°",
    "formula": "2",
}

AXIOMA_TAN9_162 = {
    "simbolo": "tan₉(162)",
    "alias": ["TAN9_162", "tan9_162"],
    "valor": Fraction(1),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Tangente helicoidal de 162°",
    "formula": "1",
}

# Identidad pitagórica del canon
AXIOMA_IDENTIDAD_PITAGORICA_9 = {
    "simbolo": "sin₉²+cos₉²",
    "alias": ["IDENTIDAD_PITAGORICA_9"],
    "valor": Fraction(80, 81),
    "categoria": CATEGORIA_TRIG,
    "descripcion": "Identidad pitagórica (NO 1)",
    "formula": "80/81",
}


# ============================================================
# AXIOMAS COSMOLÓGICOS
# ============================================================

AXIOMA_H0_9 = {
    "simbolo": "H₀,₉",
    "alias": ["H0_9"],
    "valor": Fraction(1, 9),
    "categoria": CATEGORIA_COSMOLOGICA,
    "descripcion": "Constante de Hubble helicoidal",
    "formula": "1/9",
}

AXIOMA_T_CMB_9 = {
    "simbolo": "T_CMB,₉",
    "alias": ["T_CMB_9"],
    "valor": Fraction(81, 4),
    "categoria": CATEGORIA_COSMOLOGICA,
    "descripcion": "Temperatura CMB helicoidal",
    "formula": "81/4",
}


# ============================================================
# AXIOMAS CUÁNTICOS
# ============================================================

AXIOMA_HBAR_9 = {
    "simbolo": "ℏ₉",
    "alias": ["HBAR_9"],
    "valor": Fraction(81, 16),
    "categoria": CATEGORIA_CUANTICA,
    "descripcion": "Constante de Dirac",
    "formula": "81/16",
}

AXIOMA_H_9 = {
    "simbolo": "H₉",
    "alias": ["H_9"],
    "valor": Fraction(81, 16),
    "categoria": CATEGORIA_CUANTICA,
    "descripcion": "Alias de ℏ₉",
    "formula": "81/16",
}


# ============================================================
# DICCIONARIO COMPLETO
# ============================================================

AXIOMAS = {
    # Álgebra
    "φ₉": AXIOMA_PHI9,
    "ψ₉": AXIOMA_PSI9,
    "δ₉": AXIOMA_DELTA9,
    "π₉": AXIOMA_PI9,
    "T₉": AXIOMA_T9,
    "e₉": AXIOMA_E9,
    "N₀₉": AXIOMA_N09,
    "i₉": AXIOMA_I9,  # <-- AÑADIDO
    "γ₉": AXIOMA_GAMMA9,
    "α₉": AXIOMA_ALPHA9,
    "β₉": AXIOMA_BETA9,
    # Física
    "f₀": AXIOMA_F0,
    "c_s,9": AXIOMA_CS9,
    "c₉": AXIOMA_C9,
    # Angular
    "Θ₉": AXIOMA_THETA9,
    "u₉": AXIOMA_U9,
    # Lógica
    "V₉": AXIOMA_V9,
    # Trigonometría (sin₉)
    "sin₉(0)":   AXIOMA_SIN9_0,
    "sin₉(36)":  AXIOMA_SIN9_36,
    "sin₉(72)":  AXIOMA_SIN9_72,
    "sin₉(108)": AXIOMA_SIN9_108,
    "sin₉(144)": AXIOMA_SIN9_144,
    "sin₉(162)": AXIOMA_SIN9_162,
    "sin₉(180)": AXIOMA_SIN9_180,
    "sin₉(216)": AXIOMA_SIN9_216,
    "sin₉(243)": AXIOMA_SIN9_243,
    "sin₉(288)": AXIOMA_SIN9_288,
    "sin₉(324)": AXIOMA_SIN9_324,
    # Trigonometría (cos₉)
    "cos₉(0)":   AXIOMA_COS9_0,
    "cos₉(36)":  AXIOMA_COS9_36,
    "cos₉(72)":  AXIOMA_COS9_72,
    "cos₉(108)": AXIOMA_COS9_108,
    "cos₉(144)": AXIOMA_COS9_144,
    "cos₉(162)": AXIOMA_COS9_162,
    "cos₉(180)": AXIOMA_COS9_180,
    "cos₉(216)": AXIOMA_COS9_216,
    "cos₉(243)": AXIOMA_COS9_243,
    "cos₉(288)": AXIOMA_COS9_288,
    "cos₉(324)": AXIOMA_COS9_324,
    # Trigonometría (tan₉)
    "tan₉(0)":   AXIOMA_TAN9_0,
    "tan₉(36)":  AXIOMA_TAN9_36,
    "tan₉(72)":  AXIOMA_TAN9_72,
    "tan₉(162)": AXIOMA_TAN9_162,
    # Identidad pitagórica
    "sin₉²+cos₉²": AXIOMA_IDENTIDAD_PITAGORICA_9,
    # Cosmología
    "H₀,₉":     AXIOMA_H0_9,
    "T_CMB,₉":  AXIOMA_T_CMB_9,
    # Cuántica
    "ℏ₉": AXIOMA_HBAR_9,
    "H₉": AXIOMA_H_9,
}


# ============================================================
# ÍNDICE DE ALIAS
# ============================================================

ALIAS_A_SIMBOLO = {}
for simbolo, info in AXIOMAS.items():
    ALIAS_A_SIMBOLO[simbolo] = simbolo
    for alias in info["alias"]:
        ALIAS_A_SIMBOLO[alias] = simbolo


# ============================================================
# FUNCIONES DE ACCESO
# ============================================================

def obtener_valor(simbolo):
    """Devuelve el Fraction del axioma."""
    if simbolo in AXIOMAS:
        return AXIOMAS[simbolo]["valor"]
    if simbolo in ALIAS_A_SIMBOLO:
        return AXIOMAS[ALIAS_A_SIMBOLO[simbolo]]["valor"]
    raise ValueError(f"Axioma desconocido: {simbolo}")


def obtener_info(simbolo):
    """Devuelve la info completa del axioma."""
    if simbolo in AXIOMAS:
        return AXIOMAS[simbolo]
    if simbolo in ALIAS_A_SIMBOLO:
        return AXIOMAS[ALIAS_A_SIMBOLO[simbolo]]
    raise ValueError(f"Axioma desconocido: {simbolo}")


def listar_axiomas():
    """Lista los símbolos oficiales."""
    return list(AXIOMAS.keys())


def listar_por_categoria(categoria):
    """Filtra axiomas por categoría."""
    return [s for s, info in AXIOMAS.items()
            if info["categoria"] == categoria]


def categorias():
    """Lista todas las categorías."""
    return sorted(set(info["categoria"] for info in AXIOMAS.values()))


def es_axioma(simbolo):
    """Verifica si un símbolo es axioma o alias."""
    return simbolo in AXIOMAS or simbolo in ALIAS_A_SIMBOLO


def valor_neg9(x):
    """
    Negación helicoidal: ¬₉(x) = 8 - x.
    """
    return Fraction(8) - Fraction(x)


def validar_pureza():
    """Verifica que todos los axiomas son Fraction o int."""
    for simbolo, info in AXIOMAS.items():
        v = info["valor"]
        if not isinstance(v, (Fraction, int)):
            raise ValueError(f"Axioma {simbolo} no es Fraction/int: {type(v).__name__}")
        if isinstance(v, float):
            raise ValueError(f"Axioma {simbolo} es float (PROHIBIDO)")
    return True


validar_pureza()


__all__ = [
    "AXIOMAS", "ALIAS_A_SIMBOLO",
    "obtener_valor", "obtener_info",
    "listar_axiomas", "listar_por_categoria", "categorias",
    "es_axioma", "validar_pureza", "valor_neg9",
    "CATEGORIA_ALGEBRAICA", "CATEGORIA_FISICA",
    "CATEGORIA_ANGULAR", "CATEGORIA_DERIVADA",
    "CATEGORIA_LOGICA", "CATEGORIA_TRIG",
    "CATEGORIA_COSMOLOGICA", "CATEGORIA_CUANTICA",
]
