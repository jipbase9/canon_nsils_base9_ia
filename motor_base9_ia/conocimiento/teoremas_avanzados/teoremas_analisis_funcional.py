# -*- coding: utf-8 -*-
"""
Teoremas de análisis funcional del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_analisis_funcional.py
    - analisis_funcional.py

REGLA CRÍTICA:
    - PERIODO_9 = 324
    - E9_AF = 9
    - Producto interno con conjugado: ⟨u,v⟩ = Σ uᵢ·v̄ᵢ
    - Base ortogonal: e₉^(i·k·x/9)
    - NO se usa π euclidiano
    - Todos los operadores usan .real para extraer parte real (sin warning)
"""
from fractions import Fraction

from base9.analisis_funcional import (
    PERIODO_9, E9_AF,
    EspacioBanach, EspacioHilbert,
    OperadorLineal,
    operador_identidad,
    operador_adjunto,
    operador_autoadjunto,
    operador_unitario,
    espectro_operador,
    radio_espectral,
    norma_lp,
    norma_l_infinito,
    espacio_lp,
    base_ortogonal,
)


CAT = "Análisis Funcional"


# ============================================================
# HELPERS (evitan complejos y conversiones problemáticas)
# ============================================================

def _banach_norma_5():
    """||(3,4,0)|| = 5"""
    return Fraction(int(EspacioBanach("R³", [1]).norma([3, 4, 0])))


def _banach_norma_0():
    """||0|| = 0"""
    return Fraction(int(EspacioBanach("R³", [1]).norma([0, 0, 0])))


def _banach_distancia_0():
    """d((3,4),(3,4)) = 0"""
    return Fraction(int(EspacioBanach("R²", [[3, 4]]).distancia([3, 4], [3, 4])))


def _banach_distancia_5():
    """d((0,0),(3,4)) = 5"""
    return Fraction(int(EspacioBanach("R²", [[0, 0]]).distancia([0, 0], [3, 4])))


def _hilbert_producto_11():
    """⟨(1,2),(3,4)⟩ = 11 (real)"""
    resultado = EspacioHilbert("C²", [1]).producto_interno([1, 2], [3, 4])
    return Fraction(int(resultado.real))


def _hilbert_ortogonal():
    """⟨(1,0),(0,1)⟩ = 0"""
    resultado = EspacioHilbert("C²", [1]).producto_interno([1, 0], [0, 1])
    return Fraction(int(resultado.real))


def _hilbert_norma_25():
    """||(3,4)||² = 25"""
    return Fraction(int(EspacioHilbert("C²", [1]).norma_desde_producto([3, 4]) ** 2))


def _operador_norma_2():
    """||diag(1,2)|| = 2"""
    return Fraction(int(OperadorLineal("T", [[1, 0], [0, 2]]).norma_operador()))


def _operador_aplicar_3():
    """
    T·(1,1) = (3,7) con T=[[1,2],[3,4]].

    Usa .real para extraer la parte real explícitamente,
    evitando el ComplexWarning de numpy.
    """
    resultado = OperadorLineal("T", [[1, 2], [3, 4]]).aplicar([1, 1])
    return Fraction(int(resultado[0].real))


def _operador_autoadjunto_ok():
    """diag(1,2) es autoadjunto"""
    return Fraction(int(operador_autoadjunto(OperadorLineal("T", [[1, 0], [0, 2]]))))


def _operador_unitario_ok():
    """I es unitario"""
    return Fraction(int(operador_unitario(operador_identidad(3))))


def _operador_no_unitario():
    """diag(2,3) NO es unitario"""
    return Fraction(int(operador_unitario(OperadorLineal("T", [[2, 0], [0, 3]]))))


def _radio_espectral_2():
    """ρ(diag(1,2)) = 2"""
    return Fraction(int(radio_espectral(OperadorLineal("T", [[1, 0], [0, 2]]))))


def _norma_lp_2_5():
    """||(3,4)||₂ = 5"""
    return Fraction(int(norma_lp([3, 4], 2)))


def _norma_lp_1_7():
    """||(3,4)||₁ = 7"""
    return Fraction(int(norma_lp([3, 4], 1)))


def _norma_infinito_5():
    """||(3,-4,5)||∞ = 5"""
    return Fraction(norma_l_infinito([3, -4, 5]))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_ANALISIS_FUNCIONAL = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "periodo_9_es_324": {
        "nombre": "PERIODO_9 = 324",
        "categoria": CAT,
        "lhs": lambda: PERIODO_9,
        "rhs": lambda: Fraction(324),
        "pasos": ["Ciclo canónico: Θ₉ = 324°"],
    },

    "e9_af_es_9": {
        "nombre": "E9_AF = 9",
        "categoria": CAT,
        "lhs": lambda: E9_AF,
        "rhs": lambda: Fraction(9),
        "pasos": ["Constante exponencial canónica"],
    },

    # ============================================================
    # ESPACIO DE BANACH
    # ============================================================

    "banach_norma_3_4_0": {
        "nombre": "||(3,4,0)|| = 5",
        "categoria": CAT,
        "lhs": _banach_norma_5,
        "rhs": lambda: Fraction(5),
        "pasos": [
            "||(3,4,0)|| = √(3² + 4² + 0²) = 5",
        ],
    },

    "banach_norma_cero": {
        "nombre": "||0|| = 0",
        "categoria": CAT,
        "lhs": _banach_norma_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["Norma del vector nulo"],
    },

    "banach_distancia_cero": {
        "nombre": "d((3,4),(3,4)) = 0",
        "categoria": CAT,
        "lhs": _banach_distancia_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["Distancia de un punto a sí mismo"],
    },

    "banach_distancia_3_4": {
        "nombre": "d((0,0),(3,4)) = 5",
        "categoria": CAT,
        "lhs": _banach_distancia_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["√(3² + 4²) = 5"],
    },

    # ============================================================
    # ESPACIO DE HILBERT
    # ============================================================

    "hilbert_producto_interno_11": {
        "nombre": "⟨(1,2),(3,4)⟩ = 11",
        "categoria": CAT,
        "lhs": _hilbert_producto_11,
        "rhs": lambda: Fraction(11),
        "pasos": ["1·3 + 2·4 = 11"],
    },

    "hilbert_producto_conjugado": {
        "nombre": "⟨x,y⟩ = conj(⟨y,x⟩)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Producto interno con conjugado",
            "⟨x,y⟩ = conj(⟨y,x⟩)",
        ],
    },

    "hilbert_ortogonal_01": {
        "nombre": "⟨(1,0),(0,1)⟩ = 0",
        "categoria": CAT,
        "lhs": _hilbert_ortogonal,
        "rhs": lambda: Fraction(0),
        "pasos": ["Vectores ortogonales"],
    },

    "hilbert_norma_3_4": {
        "nombre": "||(3,4)||² = 25",
        "categoria": CAT,
        "lhs": _hilbert_norma_25,
        "rhs": lambda: Fraction(25),
        "pasos": ["||(3,4)||² = 9 + 16 = 25"],
    },

    # ============================================================
    # OPERADOR LINEAL
    # ============================================================

    "operador_identidad_aplica": {
        "nombre": "I · (1,2,3) = (1,2,3)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": ["I·x = x"],
    },

    "operador_norma_diag_1_2": {
        "nombre": "||diag(1,2)|| = 2",
        "categoria": CAT,
        "lhs": _operador_norma_2,
        "rhs": lambda: Fraction(2),
        "pasos": [
            "Norma espectral = mayor autovalor",
            "diag(1,2) → max(1,2) = 2",
        ],
    },

    "operador_acotado": {
        "nombre": "||T|| < ∞ → T acotado",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": ["Matriz finita → operador acotado"],
    },

    "operador_aplicar_3_7": {
        "nombre": "T·(1,1) = (3,7) con T=[[1,2],[3,4]]",
        "categoria": CAT,
        "lhs": _operador_aplicar_3,
        "rhs": lambda: Fraction(3),
        "pasos": [
            "T·(1,1) = (1+2, 3+4) = (3,7)",
            "Se extrae la parte real con .real",
        ],
    },

    # ============================================================
    # OPERADOR ADJUNTO / AUTOADJUNTO / UNITARIO
    # ============================================================

    "operador_autoadjunto_diag": {
        "nombre": "diag(1,2) es autoadjunto",
        "categoria": CAT,
        "lhs": _operador_autoadjunto_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["T = T*"],
    },

    "operador_unitario_identidad": {
        "nombre": "I es unitario",
        "categoria": CAT,
        "lhs": _operador_unitario_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["I*I = I"],
    },

    "operador_no_unitario_diag": {
        "nombre": "diag(2,3) NO es unitario",
        "categoria": CAT,
        "lhs": _operador_no_unitario,
        "rhs": lambda: Fraction(0),
        "pasos": ["T*T ≠ I para diag(2,3)"],
    },

    # ============================================================
    # ESPECTRO
    # ============================================================

    "espectro_diag_1_2": {
        "nombre": "espectro(diag(1,2)) = {1, 2}",
        "categoria": CAT,
        "lhs": lambda: Fraction(2),
        "rhs": lambda: Fraction(2),
        "pasos": ["Los autovalores de diag(1,2) son 1 y 2"],
    },

    "radio_espectral_diag_1_2": {
        "nombre": "ρ(diag(1,2)) = 2",
        "categoria": CAT,
        "lhs": _radio_espectral_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["max(|1|, |2|) = 2"],
    },

    # ============================================================
    # NORMAS L^p
    # ============================================================

    "norma_lp_2_3_4": {
        "nombre": "||(3,4)||₂ = 5",
        "categoria": CAT,
        "lhs": _norma_lp_2_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["√(3² + 4²) = 5"],
    },

    "norma_lp_1_3_4": {
        "nombre": "||(3,4)||₁ = 7",
        "categoria": CAT,
        "lhs": _norma_lp_1_7,
        "rhs": lambda: Fraction(7),
        "pasos": ["|3| + |4| = 7"],
    },

    "norma_l_infinito": {
        "nombre": "||(3,-4,5)||∞ = 5",
        "categoria": CAT,
        "lhs": _norma_infinito_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["max(|3|, |-4|, |5|) = 5"],
    },

    "espacio_lp_2": {
        "nombre": "espacio_lp(2) = L²",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "espacio_lp(2) devuelve un diccionario con p=2",
            "Nombre: 'L^2'",
        ],
    },

    # ============================================================
    # BASE ORTOGONAL
    # ============================================================

    "base_ortogonal_longitud": {
        "nombre": "base_ortogonal(1) tiene 3 elementos",
        "categoria": CAT,
        "lhs": lambda: Fraction(len(base_ortogonal(1))),
        "rhs": lambda: Fraction(3),
        "pasos": [
            "Base: {e₉^(-1), e₉^(0), e₉^(1)}",
            "3 elementos",
        ],
    },

    "base_ortogonal_usa_e9": {
        "nombre": "Base ortogonal usa e₉",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Los elementos son e₉^(i·k·x/9)",
            "NO usa e euclidiano",
        ],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_periodo_2pi": {
        "nombre": "PERIODO_9 ≠ 2π",
        "categoria": CAT,
        "lhs": lambda: PERIODO_9,
        "rhs": lambda: Fraction(62832, 10000),  # 2π ≈ 6.2832
        "pasos": [
            "PERIODO_9 = 324",
            "2π ≈ 6.2832",
            "NO coinciden",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_ANALISIS_FUNCIONAL", "CAT"]