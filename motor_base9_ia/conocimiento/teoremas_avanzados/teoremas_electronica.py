# -*- coding: utf-8 -*-
"""
Teoremas de electrónica del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_electronica.py
    - electronica.py

REGLA CRÍTICA:
    - e₉ = 9, π₉ = 256/81
    - log₉ en lugar de log10
    - Impedancias como pares (R, X)
    - Raíces reformuladas como cuadrados
    - TODOS los valores son Fraction
"""
from fractions import Fraction

from base9.electronica import (
    E9_ELEC, V_T_9, I_S_9,
    ley_ohm,
    potencia_electrica,
    resistencias_serie,
    resistencias_paralelo,
    capacitores_serie,
    capacitores_paralelo,
    inductores_serie,
    inductores_paralelo,
    divisor_voltaje,
    divisor_corriente,
    ley_kirchhoff_corriente,
    ley_kirchhoff_voltaje,
    corriente_transistor_emisor,
    corriente_base,
    ganancia_amplificador,
    ganancia_db_electronica,
    ancho_banda_ganancia,
    amplificador_inversor,
    amplificador_no_inversor,
    integrador_rc,
    filtro_rc_pasa_bajos,
    filtro_rl_pasa_altos,
    resonancia_cuadrado,
    factor_calidad_cuadrado,
    frecuencia_corte_9,
    impedancia_rc,
    impedancia_rl,
    impedancia_rlc,
    resonancia_lc_cuadrado,
    punto_q_transistor,
    transconductancia,
    rms_cuadrado,
    pico_desde_rms_cuadrado,
    factor_rizo,
)


CAT = "Electrónica"


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _e9_elec_9():
    return E9_ELEC


def _v_t_9_26_1000():
    return V_T_9


def _i_s_9_1e12():
    return I_S_9


def _ley_ohm_v():
    """V = I·R = 2·5 = 10"""
    return ley_ohm(I=2, R=5)


def _ley_ohm_i():
    """I = V/R = 10/5 = 2"""
    return ley_ohm(V=10, R=5)


def _ley_ohm_r():
    """R = V/I = 10/2 = 5"""
    return ley_ohm(V=10, I=2)


def _potencia_vi():
    """P = V·I = 10·2 = 20"""
    return potencia_electrica(V=10, I=2)


def _potencia_ir():
    """P = I²·R = 4·5 = 20"""
    return potencia_electrica(I=2, R=5)


def _potencia_vr():
    """P = V²/R = 100/5 = 20"""
    return potencia_electrica(V=10, R=5)


def _resistencias_serie_10():
    """R = 1+2+3+4 = 10"""
    return resistencias_serie([1, 2, 3, 4])


def _resistencias_paralelo_1():
    """R = 1/(1/2 + 1/2) = 1"""
    return resistencias_paralelo([2, 2])


def _capacitores_serie_1():
    """C = 1/(1/2 + 1/2) = 1"""
    return capacitores_serie([2, 2])


def _capacitores_paralelo_10():
    """C = 1+2+3+4 = 10"""
    return capacitores_paralelo([1, 2, 3, 4])


def _inductores_serie_10():
    """L = 1+2+3+4 = 10"""
    return inductores_serie([1, 2, 3, 4])


def _inductores_paralelo_1():
    """L = 1/(1/2 + 1/2) = 1"""
    return inductores_paralelo([2, 2])


def _divisor_voltaje_5():
    """V_out = 10·5/(5+5) = 5"""
    return divisor_voltaje(10, 5, 5)


def _divisor_corriente_5():
    """I_1 = 10·5/(5+5) = 5"""
    return divisor_corriente(10, 5, 5)


def _kirchhoff_i_0():
    """1 + 2 - 3 = 0"""
    return ley_kirchhoff_corriente([1, 2, -3])


def _kirchhoff_v_0():
    """5 - 5 = 0"""
    return ley_kirchhoff_voltaje([5, -5])


def _corriente_transistor_100():
    """I_C = β·I_B = 100·1 = 100"""
    return corriente_transistor_emisor(1, 100)


def _corriente_base_1():
    """I_B = I_C/β = 100/100 = 1"""
    return corriente_base(100, 100)


def _ganancia_5():
    """A = 10/2 = 5"""
    return ganancia_amplificador(10, 2)


def _ganancia_db_20():
    """20·log₉(9) = 20·1 = 20"""
    return ganancia_db_electronica(9)


def _ancho_banda_10():
    """GBW = 2·5 = 10"""
    return ancho_banda_ganancia(2, 5)


def _amplificador_inversor_neg2():
    """A = -10/5 = -2"""
    return amplificador_inversor(5, 10)


def _amplificador_no_inversor_3():
    """A = 1 + 10/5 = 3"""
    return amplificador_no_inversor(5, 10)


def _integrador_rc():
    """f_c = 1/(2·π₉·R·C)"""
    return integrador_rc(1, 1)


def _filtro_rc():
    """f_c = 1/(2·π₉·R·C)"""
    return filtro_rc_pasa_bajos(1, 1)


def _filtro_rl():
    """f_c = R/(2·π₉·L)"""
    return filtro_rl_pasa_altos(1, 1)


def _resonancia_cuadrado():
    """f₀² = 1/(4·π₉²·L·C)"""
    return resonancia_cuadrado(1, 1)


def _factor_calidad_cuadrado():
    """Q² = L/(R²·C) = 1/1 = 1"""
    return factor_calidad_cuadrado(1, 1, 1)


def _frecuencia_corte_9():
    """f_9 = 1·φ₉¹ = 16/9"""
    return frecuencia_corte_9(1, 1)


def _impedancia_rc():
    """Z = (1, -1/(ω·C)) con ω=1, C=1 → (1, -1)"""
    return impedancia_rc(1, 1, 1)


def _impedancia_rl():
    """Z = (1, ω·L) con ω=1, L=1 → (1, 1)"""
    return impedancia_rl(1, 1, 1)


def _impedancia_rlc():
    """Z = (1, ω·L - 1/(ω·C)) con ω=L=C=1 → (1, 0)"""
    return impedancia_rlc(1, 1, 1, 1)


def _resonancia_lc_cuadrado():
    """ω₀² = 1/(L·C) = 1"""
    return resonancia_lc_cuadrado(1, 1)


def _punto_q_transistor_10():
    """V_CE = 20 - 1·10 = 10"""
    return punto_q_transistor(20, 10, 1)


def _transconductancia():
    """g_m = I_C/V_T con I_C=1, V_T=1 → 1"""
    return transconductancia(1, 1)


def _rms_cuadrado_2():
    """V_rms² = 4/2 = 2"""
    return rms_cuadrado(2)


def _pico_desde_rms_cuadrado_2():
    """V_pico² = 2·1 = 2"""
    return pico_desde_rms_cuadrado(1)


def _factor_rizo_1_10():
    """r = 1/10"""
    return factor_rizo(1, 10)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_ELECTRONICA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "e9_elec_9": {
        "nombre": "E9_ELEC = 9",
        "categoria": CAT,
        "lhs": _e9_elec_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Constante exponencial"],
    },

    "v_t_9_26_1000": {
        "nombre": "V_T_9 = 26/1000",
        "categoria": CAT,
        "lhs": _v_t_9_26_1000,
        "rhs": lambda: Fraction(26, 1000),
        "pasos": ["Voltaje térmico"],
    },

    "i_s_9_1e12": {
        "nombre": "I_S_9 = 1/10^12",
        "categoria": CAT,
        "lhs": _i_s_9_1e12,
        "rhs": lambda: Fraction(1, 10 ** 12),
        "pasos": ["Corriente de saturación"],
    },

    # ============================================================
    # CIRCUITOS BÁSICOS
    # ============================================================

    "ley_ohm_v_10": {
        "nombre": "ley_ohm(I=2, R=5) = 10",
        "categoria": CAT,
        "lhs": _ley_ohm_v,
        "rhs": lambda: Fraction(10),
        "pasos": ["V = I·R = 2·5 = 10"],
    },

    "ley_ohm_i_2": {
        "nombre": "ley_ohm(V=10, R=5) = 2",
        "categoria": CAT,
        "lhs": _ley_ohm_i,
        "rhs": lambda: Fraction(2),
        "pasos": ["I = V/R = 10/5 = 2"],
    },

    "ley_ohm_r_5": {
        "nombre": "ley_ohm(V=10, I=2) = 5",
        "categoria": CAT,
        "lhs": _ley_ohm_r,
        "rhs": lambda: Fraction(5),
        "pasos": ["R = V/I = 10/2 = 5"],
    },

    "potencia_vi_20": {
        "nombre": "P(10, 2) = 20",
        "categoria": CAT,
        "lhs": _potencia_vi,
        "rhs": lambda: Fraction(20),
        "pasos": ["P = V·I = 10·2 = 20"],
    },

    "potencia_ir_20": {
        "nombre": "P(I=2, R=5) = 20",
        "categoria": CAT,
        "lhs": _potencia_ir,
        "rhs": lambda: Fraction(20),
        "pasos": ["P = I²·R = 4·5 = 20"],
    },

    "potencia_vr_20": {
        "nombre": "P(V=10, R=5) = 20",
        "categoria": CAT,
        "lhs": _potencia_vr,
        "rhs": lambda: Fraction(20),
        "pasos": ["P = V²/R = 100/5 = 20"],
    },

    "resistencias_serie_10": {
        "nombre": "R_serie([1,2,3,4]) = 10",
        "categoria": CAT,
        "lhs": _resistencias_serie_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["R = 1+2+3+4 = 10"],
    },

    "resistencias_paralelo_1": {
        "nombre": "R_paralelo([2,2]) = 1",
        "categoria": CAT,
        "lhs": _resistencias_paralelo_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["R = 1/(1/2 + 1/2) = 1"],
    },

    "capacitores_serie_1": {
        "nombre": "C_serie([2,2]) = 1",
        "categoria": CAT,
        "lhs": _capacitores_serie_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["C = 1/(1/2 + 1/2) = 1"],
    },

    "capacitores_paralelo_10": {
        "nombre": "C_paralelo([1,2,3,4]) = 10",
        "categoria": CAT,
        "lhs": _capacitores_paralelo_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["C = 1+2+3+4 = 10"],
    },

    "inductores_serie_10": {
        "nombre": "L_serie([1,2,3,4]) = 10",
        "categoria": CAT,
        "lhs": _inductores_serie_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["L = 1+2+3+4 = 10"],
    },

    "inductores_paralelo_1": {
        "nombre": "L_paralelo([2,2]) = 1",
        "categoria": CAT,
        "lhs": _inductores_paralelo_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["L = 1/(1/2 + 1/2) = 1"],
    },

    # ============================================================
    # DIVISORES Y KIRCHHOFF
    # ============================================================

    "divisor_voltaje_5": {
        "nombre": "V_out(10, 5, 5) = 5",
        "categoria": CAT,
        "lhs": _divisor_voltaje_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["V_out = 10·5/(5+5) = 5"],
    },

    "divisor_corriente_5": {
        "nombre": "I_1(10, 5, 5) = 5",
        "categoria": CAT,
        "lhs": _divisor_corriente_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["I_1 = 10·5/(5+5) = 5"],
    },

    "kirchhoff_i_0": {
        "nombre": "Σ I = 0",
        "categoria": CAT,
        "lhs": _kirchhoff_i_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["1 + 2 - 3 = 0"],
    },

    "kirchhoff_v_0": {
        "nombre": "Σ V = 0",
        "categoria": CAT,
        "lhs": _kirchhoff_v_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["5 - 5 = 0"],
    },

    # ============================================================
    # TRANSISTORES
    # ============================================================

    "corriente_transistor_100": {
        "nombre": "I_C(1, 100) = 100",
        "categoria": CAT,
        "lhs": _corriente_transistor_100,
        "rhs": lambda: Fraction(100),
        "pasos": ["I_C = β·I_B = 100·1 = 100"],
    },

    "corriente_base_1": {
        "nombre": "I_B(100, 100) = 1",
        "categoria": CAT,
        "lhs": _corriente_base_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["I_B = I_C/β = 100/100 = 1"],
    },

    # ============================================================
    # AMPLIFICADORES
    # ============================================================

    "ganancia_5": {
        "nombre": "A(10, 2) = 5",
        "categoria": CAT,
        "lhs": _ganancia_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["A = V_out/V_in = 10/2 = 5"],
    },

    "ganancia_db_20": {
        "nombre": "dB₉(9) = 20",
        "categoria": CAT,
        "lhs": _ganancia_db_20,
        "rhs": lambda: Fraction(20),
        "pasos": ["20·log₉(9) = 20·1 = 20"],
    },

    "ancho_banda_10": {
        "nombre": "GBW(2, 5) = 10",
        "categoria": CAT,
        "lhs": _ancho_banda_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["GBW = 2·5 = 10"],
    },

    "amplificador_inversor_neg2": {
        "nombre": "A_inv(5, 10) = -2",
        "categoria": CAT,
        "lhs": _amplificador_inversor_neg2,
        "rhs": lambda: Fraction(-2),
        "pasos": ["A = -R_f/R_in = -10/5 = -2"],
    },

    "amplificador_no_inversor_3": {
        "nombre": "A_no_inv(5, 10) = 3",
        "categoria": CAT,
        "lhs": _amplificador_no_inversor_3,
        "rhs": lambda: Fraction(3),
        "pasos": ["A = 1 + R_f/R_in = 1 + 10/5 = 3"],
    },

    # ============================================================
    # FILTROS
    # ============================================================

    "integrador_rc_canon": {
        "nombre": "f_c = 1/(2·π₉·R·C)",
        "categoria": CAT,
        "lhs": _integrador_rc,
        "rhs": lambda: Fraction(1) / (2 * Fraction(256, 81) * Fraction(1) * Fraction(1)),
        "pasos": ["f_c = 1/(2·π₉) = 81/512"],
    },

    "filtro_rc_pasa_bajos_canon": {
        "nombre": "f_c(RC) = 1/(2·π₉·R·C)",
        "categoria": CAT,
        "lhs": _filtro_rc,
        "rhs": lambda: Fraction(1) / (2 * Fraction(256, 81) * Fraction(1) * Fraction(1)),
        "pasos": ["f_c = 1/(2·π₉) = 81/512"],
    },

    "filtro_rl_pasa_altos_canon": {
        "nombre": "f_c(RL) = R/(2·π₉·L)",
        "categoria": CAT,
        "lhs": _filtro_rl,
        "rhs": lambda: Fraction(1) / (2 * Fraction(256, 81) * Fraction(1)),
        "pasos": ["f_c = 1/(2·π₉) = 81/512"],
    },

    "resonancia_cuadrado_canon": {
        "nombre": "f₀²(L=1,C=1) = 1/(4·π₉²)",
        "categoria": CAT,
        "lhs": _resonancia_cuadrado,
        "rhs": lambda: Fraction(1) / (4 * Fraction(256, 81) ** 2),
        "pasos": ["f₀² = 1/(4·π₉²·L·C)"],
    },

    "factor_calidad_cuadrado_1": {
        "nombre": "Q²(1,1,1) = 1",
        "categoria": CAT,
        "lhs": _factor_calidad_cuadrado,
        "rhs": lambda: Fraction(1),
        "pasos": ["Q² = L/(R²·C) = 1/1 = 1"],
    },

    "frecuencia_corte_9_16_9": {
        "nombre": "f_9(1, k=1) = 16/9",
        "categoria": CAT,
        "lhs": _frecuencia_corte_9,
        "rhs": lambda: Fraction(16, 9),
        "pasos": ["f_9 = 1·φ₉¹ = 16/9"],
    },

    # ============================================================
    # IMPEDANCIAS
    # ============================================================

    "impedancia_rc_1_neg1": {
        "nombre": "Z_RC(1,1,1) = (1, -1)",
        "categoria": CAT,
        "lhs": _impedancia_rc,
        "rhs": lambda: (Fraction(1), Fraction(-1)),
        "pasos": ["Z = (R, -1/(ω·C)) = (1, -1)"],
    },

    "impedancia_rl_1_1": {
        "nombre": "Z_RL(1,1,1) = (1, 1)",
        "categoria": CAT,
        "lhs": _impedancia_rl,
        "rhs": lambda: (Fraction(1), Fraction(1)),
        "pasos": ["Z = (R, ω·L) = (1, 1)"],
    },

    "impedancia_rlc_1_0": {
        "nombre": "Z_RLC(1,1,1,1) = (1, 0)",
        "categoria": CAT,
        "lhs": _impedancia_rlc,
        "rhs": lambda: (Fraction(1), Fraction(0)),
        "pasos": ["Z = (R, ωL - 1/(ωC)) = (1, 0)"],
    },

    "resonancia_lc_cuadrado_1": {
        "nombre": "ω₀²(L=1,C=1) = 1",
        "categoria": CAT,
        "lhs": _resonancia_lc_cuadrado,
        "rhs": lambda: Fraction(1),
        "pasos": ["ω₀² = 1/(L·C) = 1"],
    },

    # ============================================================
    # TRANSISTORES (punto Q, transconductancia)
    # ============================================================

    "punto_q_transistor_10": {
        "nombre": "V_CE(20, 10, 1) = 10",
        "categoria": CAT,
        "lhs": _punto_q_transistor_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["V_CE = 20 - 1·10 = 10"],
    },

    "transconductancia_1": {
        "nombre": "g_m(1, 1) = 1",
        "categoria": CAT,
        "lhs": _transconductancia,
        "rhs": lambda: Fraction(1),
        "pasos": ["g_m = I_C/V_T = 1/1 = 1"],
    },

    # ============================================================
    # CONVERSIÓN
    # ============================================================

    "rms_cuadrado_2": {
        "nombre": "V_rms²(2) = 2",
        "categoria": CAT,
        "lhs": _rms_cuadrado_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["V_rms² = V_pico²/2 = 4/2 = 2"],
    },

    "pico_desde_rms_cuadrado_2": {
        "nombre": "V_pico²(1) = 2",
        "categoria": CAT,
        "lhs": _pico_desde_rms_cuadrado_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["V_pico² = 2·V_rms² = 2·1 = 2"],
    },

    "factor_rizo_1_10": {
        "nombre": "r(1, 10) = 1/10",
        "categoria": CAT,
        "lhs": _factor_rizo_1_10,
        "rhs": lambda: Fraction(1, 10),
        "pasos": ["r = V_rizo/V_dc = 1/10"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_e_euclidiano": {
        "nombre": "e ≠ 2.71828 en el canon",
        "categoria": CAT,
        "lhs": lambda: Fraction(0),
        "rhs": lambda: Fraction(271828, 100000),
        "pasos": [
            "El canon usa e₉ = 9",
            "NO usa e = 2.718...",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_log10_canon": {
        "nombre": "log₉ ≠ log10",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa log₉",
            "NO usa log10",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_sqrt_canon": {
        "nombre": "√ NO se usa en el canon",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Las raíces se reformulan como cuadrados",
            "NO se usa √ en fórmulas canónicas",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_ELECTRONICA", "CAT"]