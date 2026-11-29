# -*- coding: utf-8 -*-
"""
Teoremas de geofísica del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_geofisica.py
    - geofisica.py

REGLA CRÍTICA:
    - R_T_9 = 729 km₉
    - M_T_9 = 9⁶ = 531441
    - G_T_9 = 9 m/s₉²
    - RHO_T_9 = 9 g/cm₉³
    - OMEGA_T_9 = 1/9
    - C_S9_GEO = 342 m/s
    - NO se usa R_T = 6371 km (euclidiano)
    - NO se usa G = 6.674 (euclidiano)
    - TODOS los valores son Fraction
"""
from fractions import Fraction

from base9.geofisica import (
    R_T_9, M_T_9, G_9, G_T_9, RHO_T_9, OMEGA_T_9, C_S9_GEO,
    CAPAS_TIERRA,
    densidad_media, gravedad_superficial,
    radio_terrestre, masa_terrestre, capa_a_profundidad,
    velocidad_onda_P, velocidad_onda_S_cuadrado,
    relacion_vP_vS_cuadrado,
    magnitud_sismo, energia_sismo_cuadrado, frecuencia_sismo_k,
    tiempo_viaje, ley_snell_sin_theta2,
    campo_geomagnetico, momento_dipolar,
    tiempo_inversion_geomagnetica, declinacion_magnetica_cuadrado,
    gradiente_geotermico, flujo_geotermico, numero_rayleigh,
    distancia_geodesica_cuadrado,
    marea_helicoidal, periodo_marea,
    rotacion_terrestre, periodo_rotacion, tiempo_precesion,
    velocidad_placa, velocidad_subduccion, velocidad_dorsal,
    deriva_continental, ciclo_wilson,
    radio_plano_9, radio_esferico_9,
)
from base9.constantes import PHI9


CAT = "Geofísica"


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _r_t_9_729():
    return R_T_9


def _m_t_9_531441():
    return M_T_9


def _g_t_9_9():
    return G_T_9


def _rho_t_9_9():
    return RHO_T_9


def _omega_t_9_1_9():
    return OMEGA_T_9


def _c_s9_geo_342():
    return C_S9_GEO


def _capas_count_5():
    return Fraction(len(CAPAS_TIERRA))


def _capa_corteza():
    return Fraction(int(capa_a_profundidad(5)["nombre"] == "Corteza"))


def _capa_nucleo_interno():
    return Fraction(int(capa_a_profundidad(700)["nombre"] == "Núcleo interno"))


def _velocidad_p_342():
    return velocidad_onda_P()


def _velocidad_s_cuadrado():
    """v_S² = 342²/3"""
    return velocidad_onda_S_cuadrado()


def _relacion_vp_vs_3():
    return relacion_vP_vS_cuadrado()


def _frecuencia_sismo_k1():
    """f(1) = 23328"""
    return frecuencia_sismo_k(1)


def _tiempo_viaje_1():
    """t(342, 342) = 1"""
    return tiempo_viaje(342, 342)


def _tiempo_viaje_2():
    """t(684) = 2"""
    return tiempo_viaje(684)


def _campo_geomagnetico_9():
    return campo_geomagnetico()


def _momento_dipolar_729():
    return momento_dipolar()


def _tiempo_inversion():
    return tiempo_inversion_geomagnetica()


def _declinacion_magnetica_1():
    """tan²(δ) = (1/1)² = 1"""
    return declinacion_magnetica_cuadrado(1, 1)


def _gradiente_1_9():
    return gradiente_geotermico()


def _flujo_geotermico_neg1():
    """q = -9·(1/9) = -1"""
    return flujo_geotermico(9)


def _rayleigh_1():
    return numero_rayleigh(1, 1, 1, 1, 1, 1, 1)


def _distancia_geodesica_2():
    """ds² = 1² + 1²·1² = 2"""
    return distancia_geodesica_cuadrado(1, 1, 1)


def _rotacion_terrestre():
    return rotacion_terrestre()


def _tiempo_precesion():
    return tiempo_precesion()


def _velocidad_placa_9():
    return velocidad_placa()


def _velocidad_subduccion_9():
    return velocidad_subduccion()


def _velocidad_dorsal_9():
    return velocidad_dorsal()


def _deriva_continental_k0():
    return deriva_continental(0)


def _deriva_continental_k1():
    """v(1) = 9·φ₉ = 9·16/9 = 16"""
    return deriva_continental(1)


def _ciclo_wilson():
    return ciclo_wilson()


def _radio_plano_0():
    return radio_plano_9(0)


def _radio_plano_36():
    """r(36) = 729·φ₉ = 729·16/9 = 1296"""
    return radio_plano_9(36)


def _radio_esferico_0_0():
    return radio_esferico_9(0, 0)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_GEOFISICA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "r_t_9_729": {
        "nombre": "R_T_9 = 729 km₉",
        "categoria": CAT,
        "lhs": _r_t_9_729,
        "rhs": lambda: Fraction(729),
        "pasos": ["Radio terrestre = 9³ km₉"],
    },

    "m_t_9_531441": {
        "nombre": "M_T_9 = 531441",
        "categoria": CAT,
        "lhs": _m_t_9_531441,
        "rhs": lambda: Fraction(531441),
        "pasos": ["Masa terrestre = 9⁶"],
    },

    "g_t_9_9": {
        "nombre": "G_T_9 = 9 m/s₉²",
        "categoria": CAT,
        "lhs": _g_t_9_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Gravedad superficial"],
    },

    "rho_t_9_9": {
        "nombre": "RHO_T_9 = 9 g/cm₉³",
        "categoria": CAT,
        "lhs": _rho_t_9_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Densidad media"],
    },

    "omega_t_9_1_9": {
        "nombre": "OMEGA_T_9 = 1/9",
        "categoria": CAT,
        "lhs": _omega_t_9_1_9,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["Rotación terrestre"],
    },

    "c_s9_geo_342": {
        "nombre": "C_S9_GEO = 342 m/s",
        "categoria": CAT,
        "lhs": _c_s9_geo_342,
        "rhs": lambda: Fraction(342),
        "pasos": ["Velocidad del sonido"],
    },

    # ============================================================
    # ESTRUCTURA INTERNA
    # ============================================================

    "capas_count_5": {
        "nombre": "CAPAS_TIERRA tiene 5 capas",
        "categoria": CAT,
        "lhs": _capas_count_5,
        "rhs": lambda: Fraction(5),
        "pasos": [
            "Corteza, manto sup., manto inf., núcleo ext., núcleo int.",
        ],
    },

    "capa_corteza": {
        "nombre": "capa_a_profundidad(5) = Corteza",
        "categoria": CAT,
        "lhs": _capa_corteza,
        "rhs": lambda: Fraction(1),
        "pasos": ["z=5 → Corteza (0-9)"],
    },

    "capa_nucleo_interno": {
        "nombre": "capa_a_profundidad(700) = Núcleo interno",
        "categoria": CAT,
        "lhs": _capa_nucleo_interno,
        "rhs": lambda: Fraction(1),
        "pasos": ["z=700 → Núcleo interno (648-729)"],
    },

    # ============================================================
    # SISMOLOGÍA
    # ============================================================

    "velocidad_p_342": {
        "nombre": "v_P = 342 m/s",
        "categoria": CAT,
        "lhs": _velocidad_p_342,
        "rhs": lambda: Fraction(342),
        "pasos": ["v_P = c_s,9 = 342"],
    },

    "velocidad_s_cuadrado": {
        "nombre": "v_S² = 342²/3",
        "categoria": CAT,
        "lhs": _velocidad_s_cuadrado,
        "rhs": lambda: Fraction(342) ** 2 / Fraction(3),
        "pasos": ["v_S² = v_P²/3"],
    },

    "relacion_vp_vs_3": {
        "nombre": "(v_P/v_S)² = 3",
        "categoria": CAT,
        "lhs": _relacion_vp_vs_3,
        "rhs": lambda: Fraction(3),
        "pasos": ["Reformulación canónica"],
    },

    "frecuencia_sismo_k1_23328": {
        "nombre": "f_sismo(k=1) = 23328",
        "categoria": CAT,
        "lhs": _frecuencia_sismo_k1,
        "rhs": lambda: Fraction(23328),
        "pasos": [
            "f = (81/2)·324·1·φ₉^1",
            "= 81·162·16/9 = 23328",
        ],
    },

    "tiempo_viaje_1": {
        "nombre": "t(342, 342) = 1",
        "categoria": CAT,
        "lhs": _tiempo_viaje_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["t = d/v = 342/342 = 1"],
    },

    "tiempo_viaje_2": {
        "nombre": "t(684) = 2",
        "categoria": CAT,
        "lhs": _tiempo_viaje_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["t = 684/342 = 2"],
    },

    # ============================================================
    # GEOMAGNETISMO
    # ============================================================

    "campo_geomagnetico_9": {
        "nombre": "B_T,9 = 9 μT₉",
        "categoria": CAT,
        "lhs": _campo_geomagnetico_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Campo geomagnético"],
    },

    "momento_dipolar_729": {
        "nombre": "m_T,9 = 729 Am₉²",
        "categoria": CAT,
        "lhs": _momento_dipolar_729,
        "rhs": lambda: Fraction(729),
        "pasos": ["Momento dipolar = 9³"],
    },

    "tiempo_inversion_9_5": {
        "nombre": "T_inversion = 9⁵",
        "categoria": CAT,
        "lhs": _tiempo_inversion,
        "rhs": lambda: Fraction(9 ** 5),
        "pasos": ["59049 años"],
    },

    "declinacion_magnetica_1": {
        "nombre": "tan²(δ)(1,1) = 1",
        "categoria": CAT,
        "lhs": _declinacion_magnetica_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["tan²(δ) = (1/1)² = 1"],
    },

    # ============================================================
    # GEOTERMIA
    # ============================================================

    "gradiente_1_9": {
        "nombre": "dT/dz = 1/9 K/km₉",
        "categoria": CAT,
        "lhs": _gradiente_1_9,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["Gradiente geotérmico"],
    },

    "flujo_geotermico_neg1": {
        "nombre": "q(9) = -1",
        "categoria": CAT,
        "lhs": _flujo_geotermico_neg1,
        "rhs": lambda: Fraction(-1),
        "pasos": ["q = -9·(1/9) = -1"],
    },

    "rayleigh_1": {
        "nombre": "Ra(1,...,1) = 1",
        "categoria": CAT,
        "lhs": _rayleigh_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["Ra = 1·1·1·1·1³/(1·1) = 1"],
    },

    # ============================================================
    # GEODESIA
    # ============================================================

    "distancia_geodesica_2": {
        "nombre": "ds²(1,1,1) = 2",
        "categoria": CAT,
        "lhs": _distancia_geodesica_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["ds² = 1² + 1²·1² = 2"],
    },

    # ============================================================
    # MAREAS Y ROTACIÓN
    # ============================================================

    "rotacion_terrestre_1_9": {
        "nombre": "Ω_T,9 = 1/9",
        "categoria": CAT,
        "lhs": _rotacion_terrestre,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["Rotación terrestre"],
    },

    "tiempo_precesion_9_5": {
        "nombre": "T_precesion = 9⁵",
        "categoria": CAT,
        "lhs": _tiempo_precesion,
        "rhs": lambda: Fraction(9 ** 5),
        "pasos": ["Precesión de equinoccios"],
    },

    # ============================================================
    # TECTÓNICA
    # ============================================================

    "velocidad_placa_9": {
        "nombre": "v_placa = 9 cm/año₉",
        "categoria": CAT,
        "lhs": _velocidad_placa_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Velocidad de placa"],
    },

    "velocidad_subduccion_9": {
        "nombre": "v_subduccion = 9",
        "categoria": CAT,
        "lhs": _velocidad_subduccion_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Velocidad de subducción"],
    },

    "velocidad_dorsal_9": {
        "nombre": "v_dorsal = 9",
        "categoria": CAT,
        "lhs": _velocidad_dorsal_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Velocidad de dorsal"],
    },

    "deriva_continental_k0_9": {
        "nombre": "deriva(k=0) = 9",
        "categoria": CAT,
        "lhs": _deriva_continental_k0,
        "rhs": lambda: Fraction(9),
        "pasos": ["v·φ₉⁰ = 9·1 = 9"],
    },

    "deriva_continental_k1_16": {
        "nombre": "deriva(k=1) = 16",
        "categoria": CAT,
        "lhs": _deriva_continental_k1,
        "rhs": lambda: Fraction(16),
        "pasos": ["v·φ₉¹ = 9·16/9 = 16"],
    },

    "ciclo_wilson_9_5": {
        "nombre": "Ciclo Wilson = 9⁵",
        "categoria": CAT,
        "lhs": _ciclo_wilson,
        "rhs": lambda: Fraction(9 ** 5),
        "pasos": ["59049 años"],
    },

    # ============================================================
    # DUALIDAD GEOMÉTRICA
    # ============================================================

    "radio_plano_0_729": {
        "nombre": "radio_plano(0) = 729",
        "categoria": CAT,
        "lhs": _radio_plano_0,
        "rhs": lambda: Fraction(729),
        "pasos": ["r(0) = 729·φ₉⁰ = 729"],
    },

    "radio_plano_36_1296": {
        "nombre": "radio_plano(36) = 1296",
        "categoria": CAT,
        "lhs": _radio_plano_36,
        "rhs": lambda: Fraction(1296),
        "pasos": ["r(36) = 729·φ₉¹ = 729·16/9 = 1296"],
    },

    "radio_esferico_0_0_729": {
        "nombre": "radio_esferico(0,0) = 729",
        "categoria": CAT,
        "lhs": _radio_esferico_0_0,
        "rhs": lambda: Fraction(729),
        "pasos": ["r(0,0) = 729·φ₉⁰·φ₉⁰ = 729"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_r_t_6371": {
        "nombre": "R_T_9 ≠ 6371 km",
        "categoria": CAT,
        "lhs": _r_t_9_729,
        "rhs": lambda: Fraction(6371),
        "pasos": [
            "El canon usa R_T,9 = 729 km₉",
            "NO usa 6371 km (euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_g_6_674": {
        "nombre": "G_T_9 ≠ 6.674",
        "categoria": CAT,
        "lhs": _g_t_9_9,
        "rhs": lambda: Fraction(6674, 1000),
        "pasos": [
            "El canon usa G_T,9 = 9",
            "NO usa 6.674 (euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_c_s_1540": {
        "nombre": "c_s,9 ≠ 1540 m/s",
        "categoria": CAT,
        "lhs": _c_s9_geo_342,
        "rhs": lambda: Fraction(1540),
        "pasos": [
            "El canon usa c_s,9 = 342 m/s",
            "NO usa 1540 m/s (tejido euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_360_grados": {
        "nombre": "Retícula ≠ 360°",
        "categoria": CAT,
        "lhs": lambda: Fraction(36),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa retícula de 36°",
            "NO usa 360° (euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_GEOFISICA", "CAT"]