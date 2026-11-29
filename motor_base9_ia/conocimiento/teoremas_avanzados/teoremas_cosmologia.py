# -*- coding: utf-8 -*-
"""
Teoremas de cosmología del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_cosmologia.py
    - cosmologia.py

REGLA CRÍTICA:
    - H0_9 = 1/9 (constante de Hubble)
    - G_9 = 81/256
    - C_9 = 9
    - T_CMB_9 = 9/4 (temperatura CMB)
    - Ω_materia = 1/4, Ω_vacio = 3/4
    - N_ESPECTRAL = 1 (índice espectral ENTERO, Harrison-Zel'dovich)
    - NO se usa H0 euclidiano (70 km/s/Mpc)
    - NO se usa T_CMB euclidiana (2.725 K)
    - Todos los valores son Fraction puro
"""
from fractions import Fraction

from base9.cosmologia import (
    H0_9, G_9, C_9, T_CMB_9,
    OMEGA_MATERIA, OMEGA_RADIACION, OMEGA_VACIO, OMEGA_TOTAL,
    N_ESPECTRAL, X_HIDROGENO, Y_HELIO,
    constante_hubble,
    densidad_critica,
    parametro_densidad_materia,
    parametro_densidad_radiacion,
    parametro_densidad_vacio,
    densidad_total,
    edad_universo,
    redshift,
    factor_escala_desde_z,
    temperatura_cmb,
    temperatura_universo,
    abundancia_hidrogeno,
    abundancia_helio,
    horizonte_particula,
    horizonte_evento,
    distancia_comovil,
)


CAT = "Cosmología"


# ============================================================
# HELPERS (sin math.sqrt, sin float)
# ============================================================

def _h0_9():
    return H0_9


def _g_9():
    return G_9


def _c_9():
    return C_9


def _t_cmb_9():
    return T_CMB_9


def _omega_materia():
    return OMEGA_MATERIA


def _omega_radiacion():
    return OMEGA_RADIACION


def _omega_vacio():
    return OMEGA_VACIO


def _omega_total():
    return OMEGA_TOTAL


def _omega_total_suma():
    """Ω_m + Ω_Λ = 1"""
    return OMEGA_MATERIA + OMEGA_VACIO


def _n_espectral():
    return N_ESPECTRAL


def _x_hidrogeno():
    return X_HIDROGENO


def _y_helio():
    return Y_HELIO


def _x_mas_y():
    """X + Y = 1"""
    return X_HIDROGENO + Y_HELIO


def _constante_hubble():
    return constante_hubble()


def _edad_universo():
    """t₀ = 1/H₀ = 9"""
    return edad_universo()


def _redshift_1():
    """z(1) = 1/a - 1 = 0"""
    return redshift(1)


def _redshift_medio():
    """z(1/2) = 2 - 1 = 1"""
    return redshift(Fraction(1, 2))


def _factor_escala_z1():
    """a(z=1) = 1/(1+1) = 1/2"""
    return factor_escala_desde_z(1)


def _temperatura_cmb():
    return temperatura_cmb()


def _temperatura_universo_1():
    """T(a=1) = 9/4"""
    return temperatura_universo(1)


def _temperatura_universo_medio():
    """T(a=1/2) = (9/4)/(1/2) = 9/2"""
    return temperatura_universo(Fraction(1, 2))


def _abundancia_hidrogeno():
    return abundancia_hidrogeno()


def _abundancia_helio():
    return abundancia_helio()


def _horizonte_particula_1():
    """d_H = c·t = 9·1 = 9"""
    return horizonte_particula(1)


def _horizonte_evento():
    """d_evento = c/H0 = 9/(1/9) = 81"""
    return horizonte_evento()


def _distancia_comovil_z1():
    """d_C ≈ (c/H0)·z = 81·1 = 81"""
    return distancia_comovil(1)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_COSMOLOGIA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "h0_9_1_9": {
        "nombre": "H0_9 = 1/9",
        "categoria": CAT,
        "lhs": _h0_9,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["Constante de Hubble helicoidal"],
    },

    "g_9_81_256": {
        "nombre": "G_9 = 81/256",
        "categoria": CAT,
        "lhs": _g_9,
        "rhs": lambda: Fraction(81, 256),
        "pasos": ["Constante gravitacional"],
    },

    "c_9_9": {
        "nombre": "C_9 = 9",
        "categoria": CAT,
        "lhs": _c_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Velocidad de la luz helicoidal"],
    },

    "t_cmb_9_9_4": {
        "nombre": "T_CMB_9 = 9/4",
        "categoria": CAT,
        "lhs": _t_cmb_9,
        "rhs": lambda: Fraction(9, 4),
        "pasos": ["Temperatura CMB del canon"],
    },

    # ─────────────────────────────────────────────────────────
    # N_ESPECTRAL: índice espectral ENTERO (Harrison-Zel'dovich)
    # El canon restringe exponentes a enteros: n_s = 1.
    # Si fuera 9/10, espectro_potencia(k) rompería con ValueError.
    # ─────────────────────────────────────────────────────────
    "n_espectral_entero": {
        "nombre": "N_ESPECTRAL = 1 (Harrison-Zel'dovich)",
        "categoria": CAT,
        "lhs": _n_espectral,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Índice espectral entero del canon: n_s = 1",
            "El canon restringe exponentes a enteros (base 9)",
            "NO se usa 9/10 (violaría espectro_potencia)",
        ],
    },

    # ============================================================
    # PARÁMETROS DE DENSIDAD
    # ============================================================

    "omega_materia_1_4": {
        "nombre": "Ω_materia = 1/4",
        "categoria": CAT,
        "lhs": _omega_materia,
        "rhs": lambda: Fraction(1, 4),
        "pasos": ["Densidad de materia"],
    },

    "omega_radiacion_0": {
        "nombre": "Ω_radiacion = 0",
        "categoria": CAT,
        "lhs": _omega_radiacion,
        "rhs": lambda: Fraction(0),
        "pasos": ["Radiación despreciable"],
    },

    "omega_vacio_3_4": {
        "nombre": "Ω_vacio = 3/4",
        "categoria": CAT,
        "lhs": _omega_vacio,
        "rhs": lambda: Fraction(3, 4),
        "pasos": ["Densidad de energía oscura"],
    },

    "omega_total_1": {
        "nombre": "Ω_total = 1",
        "categoria": CAT,
        "lhs": _omega_total,
        "rhs": lambda: Fraction(1),
        "pasos": ["Universo plano"],
    },

    "omega_suma_1": {
        "nombre": "Ω_m + Ω_Λ = 1",
        "categoria": CAT,
        "lhs": _omega_total_suma,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "1/4 + 3/4 = 1",
            "Universo plano",
        ],
    },

    # ============================================================
    # NUCLEOSÍNTESIS
    # ============================================================

    "x_hidrogeno_3_4": {
        "nombre": "X_hidrogeno = 3/4",
        "categoria": CAT,
        "lhs": _x_hidrogeno,
        "rhs": lambda: Fraction(3, 4),
        "pasos": ["Fracción de hidrógeno primordial"],
    },

    "y_helio_1_4": {
        "nombre": "Y_helio = 1/4",
        "categoria": CAT,
        "lhs": _y_helio,
        "rhs": lambda: Fraction(1, 4),
        "pasos": ["Fracción de helio primordial"],
    },

    "x_mas_y_1": {
        "nombre": "X + Y = 1",
        "categoria": CAT,
        "lhs": _x_mas_y,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "3/4 + 1/4 = 1",
            "Fracciones primordiales suman 1",
        ],
    },

    # ============================================================
    # HUBBLE Y EDAD
    # ============================================================

    "constante_hubble": {
        "nombre": "constante_hubble() = 1/9",
        "categoria": CAT,
        "lhs": _constante_hubble,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["Alias de H0_9"],
    },

    "edad_universo_9": {
        "nombre": "t₀ = 1/H₀ = 9",
        "categoria": CAT,
        "lhs": _edad_universo,
        "rhs": lambda: Fraction(9),
        "pasos": [
            "t₀ = 1/(1/9) = 9",
        ],
    },

    # ============================================================
    # REDSHIFT
    # ============================================================

    "redshift_z0": {
        "nombre": "z(1) = 0",
        "categoria": CAT,
        "lhs": _redshift_1,
        "rhs": lambda: Fraction(0),
        "pasos": ["z = 1/a - 1", "En a=1: z = 0"],
    },

    "redshift_z1": {
        "nombre": "z(1/2) = 1",
        "categoria": CAT,
        "lhs": _redshift_medio,
        "rhs": lambda: Fraction(1),
        "pasos": ["z = 2 - 1 = 1"],
    },

    "factor_escala_z1": {
        "nombre": "a(z=1) = 1/2",
        "categoria": CAT,
        "lhs": _factor_escala_z1,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["a = 1/(1+z) = 1/2"],
    },

    # ============================================================
    # TEMPERATURA
    # ============================================================

    "temperatura_cmb": {
        "nombre": "temperatura_cmb() = 9/4",
        "categoria": CAT,
        "lhs": _temperatura_cmb,
        "rhs": lambda: Fraction(9, 4),
        "pasos": ["Alias de T_CMB_9"],
    },

    "temperatura_universo_1": {
        "nombre": "T(a=1) = 9/4",
        "categoria": CAT,
        "lhs": _temperatura_universo_1,
        "rhs": lambda: Fraction(9, 4),
        "pasos": ["T = T₀/a = 9/4"],
    },

    "temperatura_universo_medio": {
        "nombre": "T(a=1/2) = 9/2",
        "categoria": CAT,
        "lhs": _temperatura_universo_medio,
        "rhs": lambda: Fraction(9, 2),
        "pasos": ["T = (9/4)/(1/2) = 9/2"],
    },

    # ============================================================
    # HORIZONTE
    # ============================================================

    "horizonte_particula_9": {
        "nombre": "d_H(t=1) = 9",
        "categoria": CAT,
        "lhs": _horizonte_particula_1,
        "rhs": lambda: Fraction(9),
        "pasos": ["d_H = c₉·t = 9·1 = 9"],
    },

    "horizonte_evento_81": {
        "nombre": "d_evento = 81",
        "categoria": CAT,
        "lhs": _horizonte_evento,
        "rhs": lambda: Fraction(81),
        "pasos": ["d = c₉/H₀ = 9/(1/9) = 81"],
    },

    "distancia_comovil_81": {
        "nombre": "d_C(z=1) = 81",
        "categoria": CAT,
        "lhs": _distancia_comovil_z1,
        "rhs": lambda: Fraction(81),
        "pasos": ["d_C = (c₉/H₀)·z = 81·1 = 81"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_h0_euclidiano": {
        "nombre": "H0_9 ≠ 70 km/s/Mpc",
        "categoria": CAT,
        "lhs": _h0_9,
        "rhs": lambda: Fraction(70),
        "pasos": [
            "El canon usa H0_9 = 1/9",
            "NO usa 70 km/s/Mpc",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_t_cmb_euclidiano": {
        "nombre": "T_CMB_9 ≠ 2.725 K",
        "categoria": CAT,
        "lhs": _t_cmb_9,
        "rhs": lambda: Fraction(2725, 1000),
        "pasos": [
            "El canon usa T_CMB_9 = 9/4 = 2.25",
            "NO usa 2.725 K",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_COSMOLOGIA", "CAT"]