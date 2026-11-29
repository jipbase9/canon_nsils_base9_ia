# -*- coding: utf-8 -*-
"""
Teoremas de telecomunicaciones del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_telecomunicaciones.py
    - telecomunicaciones.py

REGLA CRÍTICA:
    - π₉ = 256/81
    - log₉ en lugar de log2/log10
    - Retícula angular: múltiplos de u₉ = 36°
    - Las raíces se reformulan como cuadrados
    - TODOS los valores son Fraction
"""
from fractions import Fraction

from base9.telecomunicaciones import (
    SEMILLA_9_TELECOM, F_REF_9,
    modulacion_am, modulacion_fm, modulacion_pm,
    modulacion_ask, modulacion_fsk, modulacion_psk, modulacion_qam,
    ancho_banda_am, ancho_banda_fm,
    capacidad_shannon_helicoidal,
    relacion_snr, snr_db_helicoidal, figura_ruido_db,
    ganancia_antena, ganancia_db_telecom_helicoidal,
    potencia_recibida, apertura_antena, dipolo_longitud,
    perdida_espacio_libre_cuadrado,
    modelo_hata_simplificado,
    eficiencia_espectral, throughput,
)


CAT = "Telecomunicaciones"


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _semilla_42():
    return Fraction(SEMILLA_9_TELECOM)


def _f_ref_40():
    return F_REF_9


def _am_len():
    """modulacion_am([1,2],[1,2]) tiene 2 elementos."""
    return Fraction(len(modulacion_am([1, 2], [1, 2])))


def _am_valor():
    """AM: (1+1)·1 = 2"""
    return modulacion_am([1], [1])[0]


def _fm_len():
    """modulacion_fm tiene 9 elementos por defecto."""
    return Fraction(len(modulacion_fm(1, 1, 1)))


def _pm_len():
    """modulacion_pm tiene 9 elementos por defecto."""
    return Fraction(len(modulacion_pm(1, 1, [0, 0, 0, 0, 0, 0, 0, 0, 0])))


def _ask_len():
    return Fraction(len(modulacion_ask([1, 0], 1)))


def _fsk_len():
    return Fraction(len(modulacion_fsk([1, 0], 1, 2)))


def _psk_len():
    return Fraction(len(modulacion_psk([1, 0], 1)))


def _qam_len():
    return Fraction(len(modulacion_qam([1, 0], [1, 0], 1)))


def _ancho_banda_am_10():
    """BW = 2·5 = 10"""
    return ancho_banda_am(5)


def _ancho_banda_fm_20():
    """BW = 2·(1+1)·5 = 20"""
    return ancho_banda_fm(1, 5)


def _capacidad_shannon():
    """C = B·log₉(1+SNR) con B=1, SNR=8 → 1·1 = 1"""
    return capacidad_shannon_helicoidal(1, 8)


def _relacion_snr_4():
    """SNR = 8/2 = 4"""
    return relacion_snr(8, 2)


def _snr_db():
    """10·log₉(9) = 10·1 = 10"""
    return snr_db_helicoidal(9)


def _figura_ruido():
    """10·log₉(9) = 10"""
    return figura_ruido_db(9)


def _ganancia_antena():
    """G = 4·π₉·1/1 = 4·π₉"""
    return ganancia_antena(1, 1)


def _ganancia_db():
    """10·log₉(9) = 10"""
    return ganancia_db_telecom_helicoidal(9)


def _potencia_recibida():
    """Friis: P_r = P_t·G_t·G_r·(λ/(4π₉d))²"""
    return potencia_recibida(1, 1, 1, 1, 1)


def _apertura_antena():
    """A_ef = G·λ²/(4·π₉) = 1/(4·π₉)"""
    return apertura_antena(1, 1)


def _dipolo_longitud():
    """λ/2 = 1/2"""
    return dipolo_longitud(1)


def _perdida_espacio_libre_cuadrado():
    """(d·f)² = (1·1)² = 1"""
    return perdida_espacio_libre_cuadrado(1, 1)


def _modelo_hata():
    """L = d/(h_b·h_m·f) = 1/(1·1·1) = 1"""
    return modelo_hata_simplificado(1, 1, 1, 1)


def _eficiencia_espectral():
    """η = R_b/B = 10/2 = 5"""
    return eficiencia_espectral(10, 2)


def _throughput():
    """Th = 10·(1-0.1) = 9"""
    return throughput(10, Fraction(1, 10))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_TELECOMUNICACIONES = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "semilla_9_telecom_42": {
        "nombre": "SEMILLA_9_TELECOM = 42",
        "categoria": CAT,
        "lhs": _semilla_42,
        "rhs": lambda: Fraction(42),
        "pasos": ["Semilla por defecto"],
    },

    "f_ref_9_40": {
        "nombre": "F_REF_9 = 40",
        "categoria": CAT,
        "lhs": _f_ref_40,
        "rhs": lambda: Fraction(40),
        "pasos": ["Frecuencia de referencia"],
    },

    # ============================================================
    # MODULACIÓN
    # ============================================================

    "modulacion_am_len_2": {
        "nombre": "modulacion_am([1,2],[1,2]) = 2 elementos",
        "categoria": CAT,
        "lhs": _am_len,
        "rhs": lambda: Fraction(2),
        "pasos": ["AM produce misma longitud que entradas"],
    },

    "modulacion_am_valor_2": {
        "nombre": "AM: (1+1)·1 = 2",
        "categoria": CAT,
        "lhs": _am_valor,
        "rhs": lambda: Fraction(2),
        "pasos": ["AM = (1+m)·portadora"],
    },

    "modulacion_fm_len_9": {
        "nombre": "modulacion_fm tiene 9 elementos",
        "categoria": CAT,
        "lhs": _fm_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 pasos por defecto"],
    },

    "modulacion_pm_len_9": {
        "nombre": "modulacion_pm tiene 9 elementos",
        "categoria": CAT,
        "lhs": _pm_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 pasos por defecto"],
    },

    "modulacion_ask_len_9": {
        "nombre": "modulacion_ask tiene 9 elementos",
        "categoria": CAT,
        "lhs": _ask_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 pasos por defecto"],
    },

    "modulacion_fsk_len_9": {
        "nombre": "modulacion_fsk tiene 9 elementos",
        "categoria": CAT,
        "lhs": _fsk_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 pasos por defecto"],
    },

    "modulacion_psk_len_9": {
        "nombre": "modulacion_psk tiene 9 elementos",
        "categoria": CAT,
        "lhs": _psk_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 pasos por defecto"],
    },

    "modulacion_qam_len_9": {
        "nombre": "modulacion_qam tiene 9 elementos",
        "categoria": CAT,
        "lhs": _qam_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 pasos por defecto"],
    },

    # ============================================================
    # ANCHO DE BANDA
    # ============================================================

    "ancho_banda_am_10": {
        "nombre": "BW_AM(5) = 10",
        "categoria": CAT,
        "lhs": _ancho_banda_am_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["BW = 2·f_m = 2·5 = 10"],
    },

    "ancho_banda_fm_20": {
        "nombre": "BW_FM(1,5) = 20",
        "categoria": CAT,
        "lhs": _ancho_banda_fm_20,
        "rhs": lambda: Fraction(20),
        "pasos": ["Carson: BW = 2·(β+1)·f_m = 2·2·5 = 20"],
    },

    # ============================================================
    # CANAL
    # ============================================================

    "capacidad_shannon_1": {
        "nombre": "C(1, 8) = 1",
        "categoria": CAT,
        "lhs": _capacidad_shannon,
        "rhs": lambda: Fraction(1),
        "pasos": ["C = B·log₉(1+SNR) = 1·log₉(9) = 1"],
    },

    "relacion_snr_4": {
        "nombre": "SNR(8, 2) = 4",
        "categoria": CAT,
        "lhs": _relacion_snr_4,
        "rhs": lambda: Fraction(4),
        "pasos": ["SNR = 8/2 = 4"],
    },

    "snr_db_10": {
        "nombre": "SNR_dB₉(9) = 10",
        "categoria": CAT,
        "lhs": _snr_db,
        "rhs": lambda: Fraction(10),
        "pasos": ["10·log₉(9) = 10·1 = 10"],
    },

    "figura_ruido_10": {
        "nombre": "NF_dB₉(9) = 10",
        "categoria": CAT,
        "lhs": _figura_ruido,
        "rhs": lambda: Fraction(10),
        "pasos": ["10·log₉(9) = 10"],
    },

    # ============================================================
    # ANTENAS
    # ============================================================

    "ganancia_antena_canon": {
        "nombre": "G(1, 1) = 4·π₉",
        "categoria": CAT,
        "lhs": _ganancia_antena,
        "rhs": lambda: 4 * Fraction(256, 81),
        "pasos": ["G = 4·π₉·A_ef/λ² = 4·π₉"],
    },

    "ganancia_db_10": {
        "nombre": "G_dB₉(9) = 10",
        "categoria": CAT,
        "lhs": _ganancia_db,
        "rhs": lambda: Fraction(10),
        "pasos": ["10·log₉(9) = 10"],
    },

    "potencia_recibida_canon": {
        "nombre": "Friis(1,1,1,1,1) > 0",
        "categoria": CAT,
        "lhs": lambda: Fraction(int(
            potencia_recibida(1, 1, 1, 1, 1) > 0
        )),
        "rhs": lambda: Fraction(1),
        "pasos": ["Ecuación de Friis"],
    },

    "apertura_antena_canon": {
        "nombre": "A_ef(1, 1) = 1/(4·π₉)",
        "categoria": CAT,
        "lhs": _apertura_antena,
        "rhs": lambda: Fraction(1) / (4 * Fraction(256, 81)),
        "pasos": ["A_ef = G·λ²/(4·π₉)"],
    },

    "dipolo_longitud_1_2": {
        "nombre": "dipolo(1) = 1/2",
        "categoria": CAT,
        "lhs": _dipolo_longitud,
        "rhs": lambda: Fraction(1, 2),
        "pasos": ["λ/2 = 1/2"],
    },

    # ============================================================
    # PROPAGACIÓN
    # ============================================================

    "perdida_espacio_libre_1": {
        "nombre": "(d·f)²(1,1) = 1",
        "categoria": CAT,
        "lhs": _perdida_espacio_libre_cuadrado,
        "rhs": lambda: Fraction(1),
        "pasos": ["FSPL² = (d·f)² = 1"],
    },

    "modelo_hata_1": {
        "nombre": "Hata(1,1,1,1) = 1",
        "categoria": CAT,
        "lhs": _modelo_hata,
        "rhs": lambda: Fraction(1),
        "pasos": ["L = d/(h_b·h_m·f) = 1"],
    },

    # ============================================================
    # SISTEMAS
    # ============================================================

    "eficiencia_espectral_5": {
        "nombre": "η(10, 2) = 5",
        "categoria": CAT,
        "lhs": _eficiencia_espectral,
        "rhs": lambda: Fraction(5),
        "pasos": ["η = R_b/B = 10/2 = 5"],
    },

    "throughput_9": {
        "nombre": "Th(10, 1/10) = 9",
        "categoria": CAT,
        "lhs": _throughput,
        "rhs": lambda: Fraction(9),
        "pasos": ["Th = R_b·(1-PER) = 10·(1-1/10) = 9"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_log2_canon": {
        "nombre": "log₉ ≠ log2",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa log₉",
            "NO usa log2",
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

    "no_rayleigh_canon": {
        "nombre": "Rayleigh NO es canon puro",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Desvanecimiento Rayleigh usa math.sqrt",
            "NO es Fraction puro",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_TELECOMUNICACIONES", "CAT"]