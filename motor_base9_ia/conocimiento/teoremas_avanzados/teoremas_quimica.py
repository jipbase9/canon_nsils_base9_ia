# -*- coding: utf-8 -*-
"""
Teoremas de química del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_quimica.py
    - quimica.py

REGLA CRÍTICA:
    - R_9 = K_B_9 = 81/16
    - N_A_9 = 81
    - pH + pOH = 9 (NO 14)
    - pH neutro = 9/2 = 4.5
    - NO se usa R euclidiano (8.314)
    - NO se usa ln euclidiano
    - log9_exacto (solo potencias de 9)
"""
from fractions import Fraction

from base9.quimica import (
    R_9, K_B_9, N_A_9, E_9_Q, E_ION_H_9,
    NIVELES_CANON, PH_NEUTRO_9,
    niveles_energia_atomico,
    configuracion_electronica,
    energia_enlace_covalente_cuadrado,
    longitud_enlace,
    angulo_enlace_helicoidal,
    velocidad_reaccion,
    equilibrio_kc,
    ley_henry,
    ley_raoult,
    entalpia_reaccion,
    entropia_reaccion,
    energia_libre_gibbs,
    espontaneidad,
    ph_desde_concentracion,
    poh_desde_concentracion,
    ph_desde_poh,
    ph_neutro,
    vida_media_segundo_orden,
)


CAT = "Química"


# ============================================================
# HELPERS (sin math, sin float)
# ============================================================

def _r_9():
    return R_9


def _k_b_9():
    return K_B_9


def _n_a_9():
    return N_A_9


def _e_9_q():
    return E_9_Q


def _e_ion_h_9():
    return E_ION_H_9


def _niveles_canon_count():
    return Fraction(len(NIVELES_CANON))


def _ph_neutro_9():
    return PH_NEUTRO_9


def _energia_nivel_1():
    """E₁ = -1377/320"""
    return niveles_energia_atomico(1, Z=1)


def _energia_nivel_1_he():
    """E₁(Z=2) = E₁(Z=1) · 4"""
    return niveles_energia_atomico(1, Z=2)


def _config_carbono():
    """Carbono (6e⁻): 1s² 2s² 2p²"""
    config = configuracion_electronica(6)
    correcto = (
        config[0] == ("1s", 2) and
        config[1] == ("2s", 2) and
        config[2] == ("2p", 2)
    )
    return Fraction(int(correcto))


def _config_vacia():
    """0 electrones → []"""
    return Fraction(len(configuracion_electronica(0)))


def _enlace_covalente_12():
    """E²(A=3, B=4) = 12"""
    return energia_enlace_covalente_cuadrado(3, 4)


def _longitud_enlace_k0():
    """r(k=0) = r₀"""
    return longitud_enlace(5, k=0)


def _angulo_enlace_2():
    """Ángulo para 2 pares = 162°"""
    return angulo_enlace_helicoidal(2)


def _angulo_enlace_3():
    """Ángulo para 3 pares = 108°"""
    return angulo_enlace_helicoidal(3)


def _angulo_enlace_4():
    """Ángulo para 4 pares = 81°"""
    return angulo_enlace_helicoidal(4)


def _velocidad_reaccion_orden1():
    """v(k=2, [A]=3, orden=1) = 6"""
    return velocidad_reaccion(2, [3], [1])


def _velocidad_reaccion_orden2():
    """v(k=2, [A]=3, orden=2) = 18"""
    return velocidad_reaccion(2, [3], [2])


def _equilibrio_kc_6_4():
    """Kc([2,3], [4]) = 6/4"""
    return equilibrio_kc([2, 3], [4])


def _ley_henry_6():
    """C = k_H · P = 2·3 = 6"""
    return ley_henry(k_H=2, presion=3)


def _ley_raoult_5():
    """P = (1 - 1/2)·10 = 5"""
    return ley_raoult(x_soluto=Fraction(1, 2), P_puro=10)


def _entalpia_17():
    """ΔH([10,20], [5,8]) = 17"""
    return entalpia_reaccion([10, 20], [5, 8])


def _entropia_5():
    """ΔS([10], [5]) = 5"""
    return entropia_reaccion([10], [5])


def _gibbs_4():
    """ΔG(H=10, T=2, S=3) = 4"""
    return energia_libre_gibbs(H=10, T=2, S=3)


def _espontanea():
    """ΔG < 0 → espontánea"""
    return Fraction(int(espontaneidad(-1) == "espontánea"))


def _equilibrio_gibbs():
    """ΔG = 0 → equilibrio"""
    return Fraction(int(espontaneidad(0) == "equilibrio"))


def _no_espontanea():
    """ΔG > 0 → no espontánea"""
    return Fraction(int(espontaneidad(1) == "no espontánea"))


def _ph_1():
    """[H+] = 1/9 → pH = 1"""
    return ph_desde_concentracion(Fraction(1, 9))


def _poh_1():
    """[OH-] = 1/9 → pOH = 1"""
    return poh_desde_concentracion(Fraction(1, 9))


def _ph_desde_poh_8():
    """pH + pOH = 9 → pH = 8 si pOH = 1"""
    return ph_desde_poh(1)


def _ph_neutro():
    return ph_neutro()


def _vida_media_segundo_orden():
    """t_1/2 = 1/(k·A0) = 1/(2·3) = 1/6"""
    return vida_media_segundo_orden(k=2, A0=3)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_QUIMICA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "r_9_81_16": {
        "nombre": "R_9 = 81/16",
        "categoria": CAT,
        "lhs": _r_9,
        "rhs": lambda: Fraction(81, 16),
        "pasos": ["Constante de gases helicoidal"],
    },

    "k_b_9_81_16": {
        "nombre": "K_B_9 = 81/16",
        "categoria": CAT,
        "lhs": _k_b_9,
        "rhs": lambda: Fraction(81, 16),
        "pasos": ["Constante de Boltzmann helicoidal"],
    },

    "n_a_9_81": {
        "nombre": "N_A_9 = 81",
        "categoria": CAT,
        "lhs": _n_a_9,
        "rhs": lambda: Fraction(81),
        "pasos": ["Número de Avogadro helicoidal"],
    },

    "e_9_q_9": {
        "nombre": "E_9_Q = 9",
        "categoria": CAT,
        "lhs": _e_9_q,
        "rhs": lambda: Fraction(9),
        "pasos": ["Carga elemental helicoidal"],
    },

    "e_ion_h_9": {
        "nombre": "E_ION_H_9 = (68/5)·(81/256)",
        "categoria": CAT,
        "lhs": _e_ion_h_9,
        "rhs": lambda: Fraction(68, 5) * Fraction(81, 256),
        "pasos": ["Energía de ionización del H"],
    },

    "niveles_canon_count": {
        "nombre": "NIVELES_CANON tiene 12 elementos",
        "categoria": CAT,
        "lhs": _niveles_canon_count,
        "rhs": lambda: Fraction(12),
        "pasos": ["Niveles permitidos del canon"],
    },

    "ph_neutro_9_2": {
        "nombre": "PH_NEUTRO_9 = 9/2",
        "categoria": CAT,
        "lhs": _ph_neutro_9,
        "rhs": lambda: Fraction(9, 2),
        "pasos": [
            "pH neutro del canon = 4.5",
            "NO 7 (euclidiano)",
        ],
    },

    # ============================================================
    # ESTRUCTURA ATÓMICA
    # ============================================================

    "nivel_n1": {
        "nombre": "E₁(Z=1) = -1377/320",
        "categoria": CAT,
        "lhs": _energia_nivel_1,
        "rhs": lambda: Fraction(-1377, 320),
        "pasos": [
            "E_n = -68/5 · Z²/n² · 81/256",
            "E₁ = -1377/320",
        ],
    },

    "nivel_n1_Z2": {
        "nombre": "E₁(Z=2) = 4·E₁(Z=1)",
        "categoria": CAT,
        "lhs": _energia_nivel_1_he,
        "rhs": lambda: Fraction(-1377, 320) * 4,
        "pasos": [
            "E_n ∝ Z²",
            "Z=2 → factor 4",
        ],
    },

    "config_carbono": {
        "nombre": "C(6e⁻): 1s² 2s² 2p²",
        "categoria": CAT,
        "lhs": _config_carbono,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "1s² (2e⁻)",
            "2s² (2e⁻)",
            "2p² (2e⁻)",
        ],
    },

    "config_vacia": {
        "nombre": "0 electrones → []",
        "categoria": CAT,
        "lhs": _config_vacia,
        "rhs": lambda: Fraction(0),
        "pasos": ["Sin electrones → configuración vacía"],
    },

    # ============================================================
    # ENLACES
    # ============================================================

    "enlace_covalente_12": {
        "nombre": "E²(A=3,B=4) = 12",
        "categoria": CAT,
        "lhs": _enlace_covalente_12,
        "rhs": lambda: Fraction(12),
        "pasos": [
            "E² = E_A · E_B",
            "= 3·4 = 12",
        ],
    },

    "longitud_enlace_k0": {
        "nombre": "r(k=0) = r₀ = 5",
        "categoria": CAT,
        "lhs": _longitud_enlace_k0,
        "rhs": lambda: Fraction(5),
        "pasos": ["r = r₀ · φ₉^0 = r₀"],
    },

    "angulo_enlace_2": {
        "nombre": "Ángulo(2 pares) = 162°",
        "categoria": CAT,
        "lhs": _angulo_enlace_2,
        "rhs": lambda: Fraction(162),
        "pasos": ["Ángulo recto del canon"],
    },

    "angulo_enlace_3": {
        "nombre": "Ángulo(3 pares) = 108°",
        "categoria": CAT,
        "lhs": _angulo_enlace_3,
        "rhs": lambda: Fraction(108),
        "pasos": ["324/3 = 108"],
    },

    "angulo_enlace_4": {
        "nombre": "Ángulo(4 pares) = 81°",
        "categoria": CAT,
        "lhs": _angulo_enlace_4,
        "rhs": lambda: Fraction(81),
        "pasos": ["324/4 = 81"],
    },

    # ============================================================
    # REACCIONES
    # ============================================================

    "velocidad_reaccion_1": {
        "nombre": "v(k=2, [A]=3, orden=1) = 6",
        "categoria": CAT,
        "lhs": _velocidad_reaccion_orden1,
        "rhs": lambda: Fraction(6),
        "pasos": ["v = k·[A]^1 = 2·3 = 6"],
    },

    "velocidad_reaccion_2": {
        "nombre": "v(k=2, [A]=3, orden=2) = 18",
        "categoria": CAT,
        "lhs": _velocidad_reaccion_orden2,
        "rhs": lambda: Fraction(18),
        "pasos": ["v = k·[A]^2 = 2·9 = 18"],
    },

    "equilibrio_kc_6_4": {
        "nombre": "Kc([2,3], [4]) = 6/4",
        "categoria": CAT,
        "lhs": _equilibrio_kc_6_4,
        "rhs": lambda: Fraction(6, 4),
        "pasos": [
            "Kc = productos/reactivos",
            "= (2·3)/4 = 6/4",
        ],
    },

    "ley_henry_6": {
        "nombre": "C = k_H·P = 6",
        "categoria": CAT,
        "lhs": _ley_henry_6,
        "rhs": lambda: Fraction(6),
        "pasos": ["C = 2·3 = 6"],
    },

    "ley_raoult_5": {
        "nombre": "P = (1-x)·P° = 5",
        "categoria": CAT,
        "lhs": _ley_raoult_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["P = (1 - 1/2)·10 = 5"],
    },

    # ============================================================
    # TERMOQUÍMICA
    # ============================================================

    "entalpia_17": {
        "nombre": "ΔH = 17",
        "categoria": CAT,
        "lhs": _entalpia_17,
        "rhs": lambda: Fraction(17),
        "pasos": [
            "ΔH = (10+20) - (5+8)",
            "= 30 - 13 = 17",
        ],
    },

    "entropia_5": {
        "nombre": "ΔS = 5",
        "categoria": CAT,
        "lhs": _entropia_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["ΔS = 10 - 5 = 5"],
    },

    "gibbs_4": {
        "nombre": "ΔG = 4",
        "categoria": CAT,
        "lhs": _gibbs_4,
        "rhs": lambda: Fraction(4),
        "pasos": [
            "ΔG = ΔH - T·ΔS",
            "= 10 - 2·3 = 4",
        ],
    },

    "espontanea": {
        "nombre": "ΔG < 0 → espontánea",
        "categoria": CAT,
        "lhs": _espontanea,
        "rhs": lambda: Fraction(1),
        "pasos": ["ΔG = -1 < 0"],
    },

    "equilibrio_gibbs": {
        "nombre": "ΔG = 0 → equilibrio",
        "categoria": CAT,
        "lhs": _equilibrio_gibbs,
        "rhs": lambda: Fraction(1),
        "pasos": ["ΔG = 0"],
    },

    "no_espontanea": {
        "nombre": "ΔG > 0 → no espontánea",
        "categoria": CAT,
        "lhs": _no_espontanea,
        "rhs": lambda: Fraction(1),
        "pasos": ["ΔG = 1 > 0"],
    },

    # ============================================================
    # ÁCIDOS Y BASES
    # ============================================================

    "ph_1": {
        "nombre": "[H+] = 1/9 → pH = 1",
        "categoria": CAT,
        "lhs": _ph_1,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "pH = -log₉([H+])",
            "= -log₉(1/9) = 1",
        ],
    },

    "poh_1": {
        "nombre": "[OH-] = 1/9 → pOH = 1",
        "categoria": CAT,
        "lhs": _poh_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["pOH = -log₉(1/9) = 1"],
    },

    "ph_desde_poh_8": {
        "nombre": "pH + pOH = 9 → pH = 8",
        "categoria": CAT,
        "lhs": _ph_desde_poh_8,
        "rhs": lambda: Fraction(8),
        "pasos": [
            "pH = 9 - pOH",
            "= 9 - 1 = 8",
        ],
    },

    "ph_neutro_4_5": {
        "nombre": "pH neutro = 4.5",
        "categoria": CAT,
        "lhs": _ph_neutro,
        "rhs": lambda: Fraction(9, 2),
        "pasos": [
            "El canon usa 4.5 (NO 7)",
            "9/2 = 4.5",
        ],
    },

    # ============================================================
    # CINÉTICA
    # ============================================================

    "vida_media_segundo_orden_1_6": {
        "nombre": "t_1/2 = 1/(k·A0) = 1/6",
        "categoria": CAT,
        "lhs": _vida_media_segundo_orden,
        "rhs": lambda: Fraction(1, 6),
        "pasos": [
            "t_1/2 = 1/(2·3)",
            "= 1/6",
        ],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_ph_neutro_7": {
        "nombre": "pH neutro ≠ 7",
        "categoria": CAT,
        "lhs": _ph_neutro,
        "rhs": lambda: Fraction(7),
        "pasos": [
            "El canon usa pH neutro = 4.5",
            "NO usa 7 (euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_pka_euclidiano": {
        "nombre": "R_9 ≠ 8.314",
        "categoria": CAT,
        "lhs": _r_9,
        "rhs": lambda: Fraction(8314, 1000),
        "pasos": [
            "El canon usa R_9 = 81/16",
            "NO usa 8.314 J/(mol·K)",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_QUIMICA", "CAT"]