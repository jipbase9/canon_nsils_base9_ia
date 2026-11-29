# -*- coding: utf-8 -*-
"""
Teoremas de electromagnetismo del canon Base 9.
Reconstruido a partir de test_electromagnetismo.py y mod_electromagnetismo.py
"""
from fractions import Fraction

from base9.electromagnetismo import (
    EPSILON_0_9, MU_0_9, C_9, E_9, Z_0_9, K_E_9,
    fuerza_coulomb, campo_electrico, potencial_electrico,
    energia_potencial_electrica,
    ley_gauss_flujo, ley_gauss_campo,
    campo_magnetico_hilo, campo_magnetico_solenoide,
    campo_magnetico_espira,
    fem_inducida, flujo_magnetico,
    onda_em_1d, campo_magnetico_onda,
    vector_poynting_canonico,
    intensidad_onda_em, longitud_onda_em, frecuencia_corte,
    energia_campo_electrico, energia_campo_magnetico,
    densidad_energia_em, presion_radiacion,
    maxwell_gauss, maxwell_gauss_magnetico,
    maxwell_faraday, maxwell_ampere,
    ley_ohm, ley_kirchhoff_corriente, ley_kirchhoff_voltaje,
    impedancia_rc, impedancia_rl, impedancia_rlc,
    resonancia_lc_cuadrado, potencia_electrica, factor_potencia,
    ley_snell, coeficiente_reflexion, coeficiente_transmision,
    constantes_em,
)


CAT = "Electromagnetismo"


# ============================================================
# HELPERS (extraídos del test)
# ============================================================

def _epsilon_0_9():
    return EPSILON_0_9

def _mu_0_9():
    return MU_0_9

def _c_9_9():
    return C_9

def _e_9_9():
    return E_9

def _z_0_9():
    return Z_0_9

def _k_e_9():
    return K_E_9

def _gauss_flujo_1():
    return ley_gauss_flujo(1)

def _gauss_campo_canon():
    return Fraction(int(ley_gauss_campo(1, 1) > 0))

def _magnetico_hilo_canon():
    return Fraction(int(campo_magnetico_hilo(1, 1) > 0))

def _magnetico_solenoide_10():
    return campo_magnetico_solenoide(10, 1, 1)

def _magnetico_espira_1_2():
    return campo_magnetico_espira(1, 1)

def _fem_inducida_neg5():
    return fem_inducida(10, 2)

def _flujo_magnetico_8_9():
    return flujo_magnetico(1, 1, 0)

def _campo_magnetico_onda_1():
    return campo_magnetico_onda(9)

def _intensidad_onda_2():
    return intensidad_onda_em(2)

def _longitud_onda_9():
    return longitud_onda_em(1)

def _frecuencia_corte_1():
    return frecuencia_corte(9)

def _energia_elec_1_2():
    return energia_campo_electrico(1, 1)

def _energia_mag_1_2():
    return energia_campo_magnetico(1, 1)

def _densidad_em_1():
    return densidad_energia_em(1, 1)

def _presion_radiacion_1():
    return presion_radiacion(9)

def _maxwell_gauss_1():
    return maxwell_gauss(1)

def _maxwell_gauss_mag_0():
    return maxwell_gauss_magnetico()

def _maxwell_faraday_neg1():
    return maxwell_faraday(1)

def _maxwell_ampere_2():
    return maxwell_ampere(1, 1)

def _ley_ohm_3():
    return ley_ohm(9, 3)

def _kirchhoff_i_0():
    return ley_kirchhoff_corriente([1, -1, 2, -2])

def _kirchhoff_v_0():
    return ley_kirchhoff_voltaje([5, -5])

def _impedancia_rc_canon():
    Z = impedancia_rc(1, 1, 1)
    return Fraction(int(Z == (Fraction(1), Fraction(-1))))

def _impedancia_rl_canon():
    Z = impedancia_rl(1, 1, 1)
    return Fraction(int(Z == (Fraction(1), Fraction(1))))

def _impedancia_rlc_canon():
    Z = impedancia_rlc(1, 1, 1, 1)
    return Fraction(int(Z == (Fraction(1), Fraction(0))))

def _resonancia_lc_cuadrado_1():
    return resonancia_lc_cuadrado(1, 1)

def _potencia_electrica_8_9():
    return potencia_electrica(1, 1, 0)

def _factor_potencia_8_9():
    return factor_potencia(0)

def _coeficiente_reflexion_1_9():
    return coeficiente_reflexion(1, 2)

def _coeficiente_transmision_8_9():
    return coeficiente_transmision(1, 2)

def _vector_poynting_canon():
    S = vector_poynting_canonico(1, 0, 0, 0, 1, 0)
    return Fraction(int(S == (Fraction(0), Fraction(0), Fraction(1))))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_ELECTROMAGNETISMO = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "epsilon_0_9_1": {
        "nombre": "EPSILON_0_9 = 1",
        "categoria": CAT,
        "lhs": _epsilon_0_9,
        "rhs": lambda: Fraction(1),
        "pasos": ["Permitividad del vacío"],
    },
    "mu_0_9_1": {
        "nombre": "MU_0_9 = 1",
        "categoria": CAT,
        "lhs": _mu_0_9,
        "rhs": lambda: Fraction(1),
        "pasos": ["Permeabilidad del vacío"],
    },
    "c_9_9": {
        "nombre": "C_9 = 9",
        "categoria": CAT,
        "lhs": _c_9_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Velocidad de la luz canónica"],
    },
    "e_9_9": {
        "nombre": "E_9 = 9",
        "categoria": CAT,
        "lhs": _e_9_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Campo eléctrico canónico base"],
    },
    "z_0_9_1": {
        "nombre": "Z_0_9 = 1",
        "categoria": CAT,
        "lhs": _z_0_9,
        "rhs": lambda: Fraction(1),
        "pasos": ["Impedancia del vacío"],
    },
    "k_e_9_1_4": {
        "nombre": "K_E_9 = 1/4",
        "categoria": CAT,
        "lhs": _k_e_9,
        "rhs": lambda: Fraction(1, 4),
        "pasos": ["Constante de Coulomb"],
    },

    # ============================================================
    # GAUSS
    # ============================================================

    "gauss_flujo_1": {
        "nombre": "ley_gauss_flujo(1) = 1",
        "categoria": CAT,
        "lhs": _gauss_flujo_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["Φ = Q/ε₀ = 1/1 = 1"],
    },
    "gauss_campo_canon": {
        "nombre": "ley_gauss_campo(1,1) > 0",
        "categoria": CAT,
        "lhs": _gauss_campo_canon,
        "rhs": lambda: Fraction(1),
        "pasos": ["Campo eléctrico positivo para carga positiva"],
    },

    # ============================================================
    # AMPÈRE
    # ============================================================

    "magnetico_hilo_canon": {
        "nombre": "campo_magnetico_hilo(1,1) > 0",
        "categoria": CAT,
        "lhs": _magnetico_hilo_canon,
        "rhs": lambda: Fraction(1),
        "pasos": ["B positivo para corriente positiva"],
    },
    "magnetico_solenoide_10": {
        "nombre": "campo_magnetico_solenoide(10,1,1) = 10",
        "categoria": CAT,
        "lhs": _magnetico_solenoide_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["B = μ₀·n·I = 10"],
    },
    "magnetico_espira_1_2": {
        "nombre": "campo_magnetico_espira(1,1) = 1/2",
        "categoria": CAT,
        "lhs": _magnetico_espira_1_2,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["B = μ₀·I/(2R) = 1/2"],
    },

    # ============================================================
    # FARADAY
    # ============================================================

    "fem_inducida_neg5": {
        "nombre": "fem_inducida(10,2) = -5",
        "categoria": CAT,
        "lhs": _fem_inducida_neg5,
        "rhs": lambda: Fraction(-5),
        "pasos": ["FEM = -ΔΦ/Δt = -10/2 = -5"],
    },
    "flujo_magnetico_8_9": {
        "nombre": "flujo_magnetico(1,1,0) = 8/9",
        "categoria": CAT,
        "lhs": _flujo_magnetico_8_9,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["Φ = B·A·cos₉(0) = 1·1·(8/9) = 8/9"],
    },

    # ============================================================
    # ONDAS EM
    # ============================================================

    "campo_magnetico_onda_1": {
        "nombre": "campo_magnetico_onda(9) = 1",
        "categoria": CAT,
        "lhs": _campo_magnetico_onda_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["B = E/c = 9/9 = 1"],
    },
    "vector_poynting_canon": {
        "nombre": "vector_poynting(E=(1,0,0), B=(0,1,0)) = (0,0,1)",
        "categoria": CAT,
        "lhs": _vector_poynting_canon,
        "rhs": lambda: Fraction(1),
        "pasos": ["S = (1/μ₀)·E×B = (0,0,1)"],
    },
    "intensidad_onda_2": {
        "nombre": "intensidad_onda_em(2) = 2",
        "categoria": CAT,
        "lhs": _intensidad_onda_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["I = E₀²/2 = 2"],
    },
    "longitud_onda_9": {
        "nombre": "longitud_onda_em(1) = 9",
        "categoria": CAT,
        "lhs": _longitud_onda_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["λ = c/f = 9/1 = 9"],
    },
    "frecuencia_corte_1": {
        "nombre": "frecuencia_corte(9) = 1",
        "categoria": CAT,
        "lhs": _frecuencia_corte_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["f_c = c/λ = 9/9 = 1"],
    },

    # ============================================================
    # ENERGÍA
    # ============================================================

    "energia_elec_1_2": {
        "nombre": "energia_campo_electrico(1,1) = 1/2",
        "categoria": CAT,
        "lhs": _energia_elec_1_2,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["U_E = (1/2)·ε₀·E²·V = 1/2"],
    },
    "energia_mag_1_2": {
        "nombre": "energia_campo_magnetico(1,1) = 1/2",
        "categoria": CAT,
        "lhs": _energia_mag_1_2,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["U_B = (1/2)·B²/μ₀·V = 1/2"],
    },
    "densidad_em_1": {
        "nombre": "densidad_energia_em(1,1) = 1",
        "categoria": CAT,
        "lhs": _densidad_em_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["u = (1/2)(ε₀E² + B²/μ₀) = 1"],
    },
    "presion_radiacion_1": {
        "nombre": "presion_radiacion(9) = 1",
        "categoria": CAT,
        "lhs": _presion_radiacion_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["P = I/c = 9/9 = 1"],
    },

    # ============================================================
    # MAXWELL
    # ============================================================

    "maxwell_gauss_1": {
        "nombre": "maxwell_gauss(1) = 1",
        "categoria": CAT,
        "lhs": _maxwell_gauss_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["∇·E = ρ/ε₀ = 1"],
    },
    "maxwell_gauss_mag_0": {
        "nombre": "maxwell_gauss_magnetico() = 0",
        "categoria": CAT,
        "lhs": _maxwell_gauss_mag_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["∇·B = 0 (no hay monopolos)"],
    },
    "maxwell_faraday_neg1": {
        "nombre": "maxwell_faraday(1) = -1",
        "categoria": CAT,
        "lhs": _maxwell_faraday_neg1,
        "rhs": lambda: Fraction(-1),
        "pasos": ["∇×E = -∂B/∂t = -1"],
    },
    "maxwell_ampere_2": {
        "nombre": "maxwell_ampere(1,1) = 2",
        "categoria": CAT,
        "lhs": _maxwell_ampere_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["∇×B = μ₀J + μ₀ε₀∂E/∂t = 2"],
    },

    # ============================================================
    # CIRCUITOS
    # ============================================================

    "ley_ohm_3": {
        "nombre": "ley_ohm(9,3) = 3",
        "categoria": CAT,
        "lhs": _ley_ohm_3,
        "rhs": lambda: Fraction(3),
        "pasos": ["I = V/R = 9/3 = 3"],
    },
    "kirchhoff_i_0": {
        "nombre": "Σ I = 0",
        "categoria": CAT,
        "lhs": _kirchhoff_i_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["Suma de corrientes = 0"],
    },
    "kirchhoff_v_0": {
        "nombre": "Σ V = 0",
        "categoria": CAT,
        "lhs": _kirchhoff_v_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["Suma de voltajes = 0"],
    },
    "impedancia_rc_canon": {
        "nombre": "impedancia_rc(1,1,1) = (1,-1)",
        "categoria": CAT,
        "lhs": _impedancia_rc_canon,
        "rhs": lambda: Fraction(1),
        "pasos": ["Z = R - j/(ωC) = (1,-1)"],
    },
    "impedancia_rl_canon": {
        "nombre": "impedancia_rl(1,1,1) = (1,1)",
        "categoria": CAT,
        "lhs": _impedancia_rl_canon,
        "rhs": lambda: Fraction(1),
        "pasos": ["Z = R + jωL = (1,1)"],
    },
    "impedancia_rlc_canon": {
        "nombre": "impedancia_rlc(1,1,1,1) = (1,0)",
        "categoria": CAT,
        "lhs": _impedancia_rlc_canon,
        "rhs": lambda: Fraction(1),
        "pasos": ["Z = R + j(ωL-1/ωC) = (1,0)"],
    },
    "resonancia_lc_cuadrado_1": {
        "nombre": "resonancia_lc_cuadrado(1,1) = 1",
        "categoria": CAT,
        "lhs": _resonancia_lc_cuadrado_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["ω₀² = 1/(LC) = 1"],
    },
    "potencia_electrica_8_9": {
        "nombre": "potencia_electrica(1,1,0) = 8/9",
        "categoria": CAT,
        "lhs": _potencia_electrica_8_9,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["P = V·I·cos₉(θ) = 8/9"],
    },
    "factor_potencia_8_9": {
        "nombre": "factor_potencia(0) = 8/9",
        "categoria": CAT,
        "lhs": _factor_potencia_8_9,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["cos₉(0) = 8/9"],
    },
    "coeficiente_reflexion_1_9": {
        "nombre": "coeficiente_reflexion(1,2) = 1/9",
        "categoria": CAT,
        "lhs": _coeficiente_reflexion_1_9,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["R = ((n1-n2)/(n1+n2))² = 1/9"],
    },
    "coeficiente_transmision_8_9": {
        "nombre": "coeficiente_transmision(1,2) = 8/9",
        "categoria": CAT,
        "lhs": _coeficiente_transmision_8_9,
        "rhs": lambda: Fraction(8, 9),
        "pasos": ["T = 1 - R = 8/9"],
    },
}


__all__ = ["TEOREMAS_ELECTROMAGNETISMO", "CAT"]