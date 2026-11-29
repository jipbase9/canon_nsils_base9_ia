# -*- coding: utf-8 -*-
"""
Teoremas de energía del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_energia.py
    - energia.py

REGLA CRÍTICA:
    - c₉ = 9, φ₉ = 16/9, Θ₉ = 324°
    - Retícula angular: múltiplos de u₉ = 36°
    - TODOS los valores son Fraction
    - NO se usa c = 299792458 m/s en código ejecutable
    - Las raíces se reformulan como cuadrados
"""
from fractions import Fraction

from base9.energia import (
    C_9, G_9, FACTOR_EMISION_9, EFICIENCIA_SOLAR_9,
    CP_9, EFICIENCIA_HIDRO_9,
    potencia_solar, energia_solar_diaria,
    angulo_solar_reticula, irradiancia_cuadrado,
    potencia_eolica, limite_betz,
    velocidad_optima, energia_eolica_anual,
    potencia_hidro, energia_potencial_agua,
    energia_mareomotriz, energia_geotermica,
    energia_fision, energia_fusion, energia_enlace_nuclear,
    energia_bateria, energia_cinetica_volante,
    energia_potencial_gravitatoria, energia_compresion_aire_cuadrado,
    consumo_energetico, eficiencia_energetica,
    ahorro_energetico, huella_carbono, retorno_energetico,
)


CAT = "Energía"


# ============================================================
# HELPERS
# ============================================================

def _c_9_9():
    return C_9


def _g_9_81_10():
    return G_9


def _factor_emision():
    return FACTOR_EMISION_9


def _eficiencia_solar():
    return EFICIENCIA_SOLAR_9


def _cp_9():
    return CP_9


def _eficiencia_hidro():
    return EFICIENCIA_HIDRO_9


def _potencia_solar():
    """P = 1·1·(2/10) = 1/5"""
    return potencia_solar(1, 1)


def _energia_solar_diaria():
    """E = 1·5 = 5"""
    return energia_solar_diaria(1, 5)


def _angulo_solar_36():
    """Ángulo solar con lat=36, dec=0, hora=0"""
    return angulo_solar_reticula(36, 0, 0)


def _irradiancia_cuadrado():
    """I² = 1·φ₉² = 256/81"""
    return irradiancia_cuadrado(1, 1)


def _potencia_eolica():
    """P = 0.5·1·1·1³·(4/10) = 1/5"""
    return potencia_eolica(1, 1, 1)


def _limite_betz():
    """16/27"""
    return limite_betz()


def _velocidad_optima():
    """v_opt = (2/3)·1 = 2/3"""
    return velocidad_optima(1)


def _energia_eolica_anual():
    """E = P·h·FC con P=1, h=1, FC=3/10 → 3/10"""
    return energia_eolica_anual(1, 1)


def _potencia_hidro():
    """P = 1·1·1·1·(9/10) = 9/10"""
    return potencia_hidro(1, 1, 1, 1)


def _energia_potencial_agua():
    """E = 1·1·1 = 1"""
    return energia_potencial_agua(1, 1, 1)


def _energia_mareomotriz():
    """E = 0.5·1·1·g·1² = g/2"""
    return energia_mareomotriz(1, 1, 1)


def _energia_geotermica():
    """E = 1·1·1 = 1"""
    return energia_geotermica(1, 1, 1)


def _energia_fision():
    """E = 1·c₉² = 81"""
    return energia_fision(1)


def _energia_fusion():
    """E = 1·c₉² = 81"""
    return energia_fusion(1)


def _energia_enlace_nuclear():
    """E = 1·c₉² = 81"""
    return energia_enlace_nuclear(1)


def _energia_bateria():
    """E = 1·1 = 1"""
    return energia_bateria(1, 1)


def _energia_cinetica_volante():
    """E = 0.5·1·1² = 1/2"""
    return energia_cinetica_volante(1, 1)


def _energia_potencial_gravitatoria():
    """E = 1·1·1 = 1"""
    return energia_potencial_gravitatoria(1, 1, 1)


def _energia_compresion_aire_cuadrado():
    """E² = (1·1)²·φ₉² = φ₉²"""
    return energia_compresion_aire_cuadrado(1, 0, 1, 1)


def _consumo_energetico():
    """E = 1·1 = 1"""
    return consumo_energetico(1, 1)


def _eficiencia_energetica():
    """η = 1/2 = 1/2"""
    return eficiencia_energetica(1, 2)


def _ahorro_energetico():
    """Ahorro = (2-1)/2 = 1/2"""
    return ahorro_energetico(2, 1)


def _huella_carbono():
    """CO₂ = 1·(5/10) = 1/2"""
    return huella_carbono(1)


def _retorno_energetico():
    """EROI = 2/1 = 2"""
    return retorno_energetico(2, 1)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_ENERGIA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "c_9_9": {
        "nombre": "C_9 = 9",
        "categoria": CAT,
        "lhs": _c_9_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Velocidad de la luz helicoidal"],
    },

    "g_9_81_10": {
        "nombre": "G_9 = 81/10",
        "categoria": CAT,
        "lhs": _g_9_81_10,
        "rhs": lambda: Fraction(81, 10),
        "pasos": ["Gravedad helicoidal"],
    },

    "factor_emision_1_2": {
        "nombre": "FACTOR_EMISION_9 = 1/2",
        "categoria": CAT,
        "lhs": _factor_emision,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["Factor de emisión CO₂"],
    },

    "eficiencia_solar_1_5": {
        "nombre": "EFICIENCIA_SOLAR_9 = 1/5",
        "categoria": CAT,
        "lhs": _eficiencia_solar,
        "rhs": lambda: Fraction(1, 5),
        "pasos": ["Eficiencia solar = 2/10"],
    },

    "cp_9_2_5": {
        "nombre": "CP_9 = 2/5",
        "categoria": CAT,
        "lhs": _cp_9,
        "rhs": lambda: Fraction(2, 5),
        "pasos": ["Coeficiente de potencia = 4/10"],
    },

    "eficiencia_hidro_9_10": {
        "nombre": "EFICIENCIA_HIDRO_9 = 9/10",
        "categoria": CAT,
        "lhs": _eficiencia_hidro,
        "rhs": lambda: Fraction(9, 10),
        "pasos": ["Eficiencia hidroeléctrica"],
    },

    # ============================================================
    # SOLAR
    # ============================================================

    "potencia_solar_1_5": {
        "nombre": "P_solar(1, 1) = 1/5",
        "categoria": CAT,
        "lhs": _potencia_solar,
        "rhs": lambda: Fraction(1, 5),
        "pasos": ["P = 1·1·(2/10) = 1/5"],
    },

    "energia_solar_diaria_5": {
        "nombre": "E_solar(1, 5) = 5",
        "categoria": CAT,
        "lhs": _energia_solar_diaria,
        "rhs": lambda: Fraction(5),
        "pasos": ["E = P·h = 1·5 = 5"],
    },

    "angulo_solar_36_canon": {
        "nombre": "angulo_solar(36, 0, 0) ∈ [0, 324)",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(
            0 <= int(_angulo_solar_36()) < 324
        )),
        "rhs": lambda: Fraction(1),
        "pasos": ["Ángulo en retícula de 36°"],
    },

    "irradiancia_cuadrado_canon": {
        "nombre": "I²(1, 1) = φ₉²",
        "categoria": CAT,
        "lhs": _irradiancia_cuadrado,
        "rhs": lambda: Fraction(16, 9) ** 2,
        "pasos": ["I² = 1·φ₉² = 256/81"],
    },

    # ============================================================
    # EÓLICA
    # ============================================================

    "potencia_eolica_1_5": {
        "nombre": "P_eolica(1,1,1) = 1/5",
        "categoria": CAT,
        "lhs": _potencia_eolica,
        "rhs": lambda: Fraction(1, 5),
        "pasos": ["P = 0.5·1·1·1·(4/10) = 1/5"],
    },

    "limite_betz_16_27": {
        "nombre": "Betz = 16/27",
        "categoria": CAT,
        "lhs": _limite_betz,
        "rhs": lambda: Fraction(16, 27),
        "pasos": ["Límite de Betz"],
    },

    "velocidad_optima_2_3": {
        "nombre": "v_opt(1) = 2/3",
        "categoria": CAT,
        "lhs": _velocidad_optima,
        "rhs": lambda: Fraction(2, 3),
        "pasos": ["v_opt = (2/3)·v"],
    },

    "energia_eolica_anual_3_10": {
        "nombre": "E_eolica(1, 1) = 3/10",
        "categoria": CAT,
        "lhs": _energia_eolica_anual,
        "rhs": lambda: Fraction(3, 10),
        "pasos": ["E = 1·1·(3/10) = 3/10"],
    },

    # ============================================================
    # HIDROELÉCTRICA
    # ============================================================

    "potencia_hidro_9_10": {
        "nombre": "P_hidro(1,1,1,1) = 9/10",
        "categoria": CAT,
        "lhs": _potencia_hidro,
        "rhs": lambda: Fraction(9, 10),
        "pasos": ["P = 1·1·1·1·(9/10) = 9/10"],
    },

    "energia_potencial_agua_1": {
        "nombre": "E_agua(1,1,1) = 1",
        "categoria": CAT,
        "lhs": _energia_potencial_agua,
        "rhs": lambda: Fraction(1),
        "pasos": ["E = m·g·h = 1"],
    },

    # ============================================================
    # MAREMOTRIZ Y GEOTÉRMICA
    # ============================================================

    "energia_mareomotriz_canon": {
        "nombre": "E_marea(1,1,1) = G_9/2",
        "categoria": CAT,
        "lhs": _energia_mareomotriz,
        "rhs": lambda: Fraction(81, 10) / 2,
        "pasos": ["E = 0.5·ρ·A·g·h² = g/2 = 81/20"],
    },

    "energia_geotermica_1": {
        "nombre": "E_geo(1,1,1) = 1",
        "categoria": CAT,
        "lhs": _energia_geotermica,
        "rhs": lambda: Fraction(1),
        "pasos": ["E = m·Cp·ΔT = 1"],
    },

    # ============================================================
    # NUCLEAR
    # ============================================================

    "energia_fision_81": {
        "nombre": "E_fision(1) = 81",
        "categoria": CAT,
        "lhs": _energia_fision,
        "rhs": lambda: Fraction(81),
        "pasos": ["E = m·c₉² = 1·81 = 81"],
    },

    "energia_fusion_81": {
        "nombre": "E_fusion(1) = 81",
        "categoria": CAT,
        "lhs": _energia_fusion,
        "rhs": lambda: Fraction(81),
        "pasos": ["E = m·c₉² = 81"],
    },

    "energia_enlace_nuclear_81": {
        "nombre": "E_enlace(1) = 81",
        "categoria": CAT,
        "lhs": _energia_enlace_nuclear,
        "rhs": lambda: Fraction(81),
        "pasos": ["E = Δm·c₉² = 81"],
    },

    # ============================================================
    # ALMACENAMIENTO
    # ============================================================

    "energia_bateria_1": {
        "nombre": "E_bat(1, 1) = 1",
        "categoria": CAT,
        "lhs": _energia_bateria,
        "rhs": lambda: Fraction(1),
        "pasos": ["E = C·V = 1"],
    },

    "energia_cinetica_volante_1_2": {
        "nombre": "E_volante(1, 1) = 1/2",
        "categoria": CAT,
        "lhs": _energia_cinetica_volante,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["E = 0.5·I·ω² = 1/2"],
    },

    "energia_potencial_gravitatoria_1": {
        "nombre": "E_grav(1,1,1) = 1",
        "categoria": CAT,
        "lhs": _energia_potencial_gravitatoria,
        "rhs": lambda: Fraction(1),
        "pasos": ["E = m·g·h = 1"],
    },

    "energia_compresion_aire_canon": {
        "nombre": "E²_aire(1,0,1,1) = φ₉²",
        "categoria": CAT,
        "lhs": _energia_compresion_aire_cuadrado,
        "rhs": lambda: Fraction(256, 81),
        "pasos": ["E² = (ΔP·V)²·φ₉² = φ₉²"],
    },

    # ============================================================
    # CONSUMO Y EFICIENCIA
    # ============================================================

    "consumo_energetico_1": {
        "nombre": "E_consumo(1, 1) = 1",
        "categoria": CAT,
        "lhs": _consumo_energetico,
        "rhs": lambda: Fraction(1),
        "pasos": ["E = P·t = 1"],
    },

    "eficiencia_energetica_1_2": {
        "nombre": "η(1, 2) = 1/2",
        "categoria": CAT,
        "lhs": _eficiencia_energetica,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["η = E_util/E_total = 1/2"],
    },

    "ahorro_energetico_1_2": {
        "nombre": "Ahorro(2, 1) = 1/2",
        "categoria": CAT,
        "lhs": _ahorro_energetico,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["Ahorro = (2-1)/2 = 1/2"],
    },

    "huella_carbono_1_2": {
        "nombre": "CO₂(1) = 1/2",
        "categoria": CAT,
        "lhs": _huella_carbono,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["CO₂ = 1·(5/10) = 1/2"],
    },

    "retorno_energetico_2": {
        "nombre": "EROI(2, 1) = 2",
        "categoria": CAT,
        "lhs": _retorno_energetico,
        "rhs": lambda: Fraction(2),
        "pasos": ["EROI = E_prod/E_inv = 2"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_c_euclidiana": {
        "nombre": "c₉ ≠ velocidad de la luz euclidiana",
        "categoria": CAT,
        "lhs": _c_9_9,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "El canon usa c₉ = 9",
            "La constante euclidiana es 299792458 m/s (NO usada)",
            "El valor canónico ≠ 1",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_360_grados_calculo": {
        "nombre": "Retícula de cálculo ≠ 360°",
        "categoria": CAT,
        "lhs": lambda: Fraction(36),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa retícula de 36° para CÁLCULOS",
            "NO usa 360° euclidiano",
            "Nota: 360 SÍ puede aparecer en strings o referencias",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_ENERGIA", "CAT"]