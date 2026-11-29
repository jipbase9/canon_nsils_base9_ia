# -*- coding: utf-8 -*-
"""
Teoremas de mecánica cuántica del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_mecanica_cuantica.py
    - mecanica_cuantica.py

REGLA CRÍTICA:
    - Estados con 3 componentes (trisección)
    - Normalización: T₉ = 1/3 (NO 1/√2)
    - HBAR_9 = 81/16
    - NO se usa numpy, ni complejos, ni float
"""
from fractions import Fraction

from base9.mecanica_cuantica import (
    HBAR_9, ALPHA_9, E9_Q, NORMALIZACION_9, NIVELES_CANON,
    qubit_0, qubit_1, qubit_2,
    qubit_mas, qubit_menos,
    estado_bell,
    niveles_energia_hidrogeno,
    transicion_energia,
    frecuencia_transicion,
    incertidumbre_heisenberg,
    es_entrelazado,
    fidelidad,
)
from base9.constantes import T9, PHI9, THETA9, U9


CAT = "Mecánica Cuántica"


# ============================================================
# HELPERS (sin numpy, sin float)
# ============================================================

def _hbar_9():
    return HBAR_9


def _alpha_9():
    return ALPHA_9


def _e9_q():
    return E9_Q


def _normalizacion_9():
    return NORMALIZACION_9


def _niveles_canon_count():
    return Fraction(len(NIVELES_CANON))


def _qubit_0_3_componentes():
    """Qubit_0 tiene 3 componentes (trisección)."""
    q = qubit_0()
    return Fraction(len(q))


def _qubit_0_valor():
    """qubit_0 = (1, 0, 0)."""
    q = qubit_0()
    correcto = (q[0] == Fraction(1) and q[1] == 0 and q[2] == 0)
    return Fraction(int(correcto))


def _qubit_1_valor():
    """qubit_1 = (0, 1, 0)."""
    q = qubit_1()
    correcto = (q[0] == 0 and q[1] == Fraction(1) and q[2] == 0)
    return Fraction(int(correcto))


def _qubit_2_valor():
    """qubit_2 = (0, 0, 1)."""
    q = qubit_2()
    correcto = (q[0] == 0 and q[1] == 0 and q[2] == Fraction(1))
    return Fraction(int(correcto))


def _qubit_mas_T9():
    """qubit_mas = (T₉, T₉, T₉) = (1/3, 1/3, 1/3)."""
    q = qubit_mas()
    correcto = all(x == T9 for x in q)
    return Fraction(int(correcto))


def _qubit_menos_T9():
    """qubit_menos = (T₉, -T₉, T₉)."""
    q = qubit_menos()
    correcto = (q[0] == T9 and q[1] == -T9 and q[2] == T9)
    return Fraction(int(correcto))


def _estado_bell_9_componentes():
    """El estado de Bell tiene 9 componentes (3×3)."""
    e = estado_bell()
    return Fraction(len(e))


def _estado_bell_diagonal():
    """|Φ⁺₉⟩ = T₉(|00⟩ + |11⟩ + |22⟩)."""
    e = estado_bell()
    correcto = (e[0] == T9 and e[4] == T9 and e[8] == T9)
    return Fraction(int(correcto))


def _entrelazado_bell():
    """El estado de Bell está entrelazado."""
    e = estado_bell()
    return Fraction(int(es_entrelazado(e)))


def _fidelidad_uno():
    """Fidelidad del Bell consigo mismo."""
    e = estado_bell()
    f = fidelidad(e, e)
    # Verificar que sea > 0
    return Fraction(int(f > 0))


def _nivel_n1():
    """E₁ = -1377/320."""
    niveles = niveles_energia_hidrogeno()
    return niveles[1]


def _transicion_3_2():
    """ΔE(3→2)."""
    dE = transicion_energia(3, 2)
    esperado = Fraction(-1377, 320) * (Fraction(1, 9) - Fraction(1, 4))
    return Fraction(int(dE == esperado))


def _frecuencia_transicion():
    """ν(3→2) = ΔE / ℏ₉."""
    nu = frecuencia_transicion(3, 2)
    dE = transicion_energia(3, 2)
    return Fraction(int(nu == dE / HBAR_9))


def _incertidumbre_0():
    """Δx·Δp en theta=0."""
    dp = incertidumbre_heisenberg(1, 0)
    return Fraction(int(dp == HBAR_9 / 2))


def _incertidumbre_36():
    """Δx·Δp en theta=36."""
    dp = incertidumbre_heisenberg(1, 36)
    return Fraction(int(dp == HBAR_9 / 2 * PHI9))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_MECANICA_CUANTICA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "hbar_9_81_16": {
        "nombre": "ℏ₉ = 81/16",
        "categoria": CAT,
        "lhs": _hbar_9,
        "rhs": lambda: Fraction(81, 16),
        "pasos": ["Constante de Dirac helicoidal"],
    },

    "alpha_9_8_121": {
        "nombre": "α₉ = 8/121",
        "categoria": CAT,
        "lhs": _alpha_9,
        "rhs": lambda: Fraction(8, 121),
        "pasos": ["Estructura fina helicoidal"],
    },

    "e9_q_9": {
        "nombre": "E9_Q = 9",
        "categoria": CAT,
        "lhs": _e9_q,
        "rhs": lambda: Fraction(9),
        "pasos": ["Constante exponencial"],
    },

    "normalizacion_T9_1_3": {
        "nombre": "NORMALIZACION_9 = T₉ = 1/3",
        "categoria": CAT,
        "lhs": _normalizacion_9,
        "rhs": lambda: T9,
        "pasos": [
            "El canon usa T₉ = 1/3",
            "NO usa 1/√2 (euclidiano)",
            "3 componentes × (1/3)² = 1/3 = T₉",
        ],
    },

    "niveles_canon_12": {
        "nombre": "NIVELES_CANON tiene 12 elementos",
        "categoria": CAT,
        "lhs": _niveles_canon_count,
        "rhs": lambda: Fraction(12),
        "pasos": ["Niveles permitidos del canon"],
    },

    # ============================================================
    # ESTADOS CUÁNTICOS
    # ============================================================

    "qubit_0_3_componentes": {
        "nombre": "qubit_0 tiene 3 componentes",
        "categoria": CAT,
        "lhs": _qubit_0_3_componentes,
        "rhs": lambda: Fraction(3),
        "pasos": ["Trisección: |0⟩, |1⟩, |2⟩"],
    },

    "qubit_0_valor": {
        "nombre": "qubit_0 = (1, 0, 0)",
        "categoria": CAT,
        "lhs": _qubit_0_valor,
        "rhs": lambda: Fraction(1),
        "pasos": ["Estado fundamental"],
    },

    "qubit_1_valor": {
        "nombre": "qubit_1 = (0, 1, 0)",
        "categoria": CAT,
        "lhs": _qubit_1_valor,
        "rhs": lambda: Fraction(1),
        "pasos": ["Primer estado excitado"],
    },

    "qubit_2_valor": {
        "nombre": "qubit_2 = (0, 0, 1)",
        "categoria": CAT,
        "lhs": _qubit_2_valor,
        "rhs": lambda: Fraction(1),
        "pasos": ["Segundo estado excitado"],
    },

    "qubit_mas_T9": {
        "nombre": "qubit_mas = (T₉, T₉, T₉)",
        "categoria": CAT,
        "lhs": _qubit_mas_T9,
        "rhs": lambda: Fraction(1),
        "pasos": ["Superposición con T₉ = 1/3"],
    },

    "qubit_menos_T9": {
        "nombre": "qubit_menos = (T₉, -T₉, T₉)",
        "categoria": CAT,
        "lhs": _qubit_menos_T9,
        "rhs": lambda: Fraction(1),
        "pasos": ["Superposición con signo negativo"],
    },

    # ============================================================
    # ENTRELAZAMIENTO
    # ============================================================

    "bell_9_componentes": {
        "nombre": "Bell tiene 9 componentes",
        "categoria": CAT,
        "lhs": _estado_bell_9_componentes,
        "rhs": lambda: Fraction(9),
        "pasos": ["3×3 = 9 estados"],
    },

    "bell_diagonal": {
        "nombre": "Bell = T₉(|00⟩+|11⟩+|22⟩)",
        "categoria": CAT,
        "lhs": _estado_bell_diagonal,
        "rhs": lambda: Fraction(1),
        "pasos": ["Componentes diagonal = T₉"],
    },

    "bell_entrelazado": {
        "nombre": "Bell está entrelazado",
        "categoria": CAT,
        "lhs": _entrelazado_bell,
        "rhs": lambda: Fraction(1),
        "pasos": ["Estado de Bell es entrelazado"],
    },

    "fidelidad_positiva": {
        "nombre": "Fidelidad(Bell, Bell) > 0",
        "categoria": CAT,
        "lhs": _fidelidad_uno,
        "rhs": lambda: Fraction(1),
        "pasos": ["Fidelidad consigo mismo"],
    },

    # ============================================================
    # HIDRÓGENO
    # ============================================================

    "nivel_n1": {
        "nombre": "E₁ = -1377/320",
        "categoria": CAT,
        "lhs": _nivel_n1,
        "rhs": lambda: Fraction(-1377, 320),
        "pasos": ["Nivel fundamental del hidrógeno"],
    },

    "transicion_3_2": {
        "nombre": "ΔE(3→2) = -1377/320·(1/9-1/4)",
        "categoria": CAT,
        "lhs": _transicion_3_2,
        "rhs": lambda: Fraction(1),
        "pasos": ["Transición 3→2"],
    },

    "frecuencia_transicion_3_2": {
        "nombre": "ν(3→2) = ΔE / ℏ₉",
        "categoria": CAT,
        "lhs": _frecuencia_transicion,
        "rhs": lambda: Fraction(1),
        "pasos": ["ν = ΔE / ℏ₉"],
    },

    # ============================================================
    # INCERTIDUMBRE
    # ============================================================

    "incertidumbre_theta_0": {
        "nombre": "Δx·Δp(θ=0) = ℏ₉/2",
        "categoria": CAT,
        "lhs": _incertidumbre_0,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Principio de incertidumbre",
            "En θ=0 sin factor radial",
        ],
    },

    "incertidumbre_theta_36": {
        "nombre": "Δx·Δp(θ=36) = ℏ₉/2·φ₉",
        "categoria": CAT,
        "lhs": _incertidumbre_36,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "En θ=36 el factor radial es φ₉",
        ],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_normalizacion_1_raiz2": {
        "nombre": "T₉ ≠ 1/√2 (euclidiano)",
        "categoria": CAT,
        "lhs": _normalizacion_9,
        "rhs": lambda: Fraction(707, 1000),
        "pasos": [
            "El canon usa T₉ = 1/3",
            "NO usa 1/√2 ≈ 0.707",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_qubit_2_componentes": {
        "nombre": "Qubit del canon ≠ 2 componentes",
        "categoria": CAT,
        "lhs": _qubit_0_3_componentes,
        "rhs": lambda: Fraction(2),
        "pasos": [
            "El canon usa 3 componentes (trisección)",
            "NO 2 (qubit euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_MECANICA_CUANTICA", "CAT"]