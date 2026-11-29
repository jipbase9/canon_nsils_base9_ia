# -*- coding: utf-8 -*-
"""
Teoremas de audio del canon Base 9 (Versión 5.0).

Extraídos de la lógica del Tratado v5.0 y del nuevo audio.py.

JERARQUÍA DE TASAS:
    - F_REFRESH_9 = 54 Hz (reloj de refresco)
    - BUFFER_9 = 486 Hz (buffer de generación)
    - FS_CANON_9 = 46656 Hz (Sample Rate canónico de audio)

RANGO COMPLETO DE LA ESPIRAL:
    - F_MIN_9 = 20.25 Hz
    - F_MAX_9 = 20736 Hz

OTRAS CONSTANTES:
    - BITS_9 = 18 = 2 × 9
    - CANALES_9 = 9
    - C_S9 = 342 m/s
    - D_OIDOS_9 = 9 cm

NO se usa:
    - 440 Hz (euclidiano)
    - 2π euclidiano (se usa PI9 = 256/81)
    - SAMPLE_RATE_9 (obsoleto, reemplazado por FS_CANON_9)
    - K_BANDA_AUDIBLE (obsoleto, ya no se aplica k=+3)
    - F_MAX_SEGURA (obsoleto, Nyquist se calcula con FS_CANON_9)
"""
from fractions import Fraction

from base9.audio import (
    F_REFRESH_9,
    BUFFER_9,
    FS_CANON_9,
    F_MIN_9,
    F_MAX_9,
    BITS_9,
    AMPLITUD_MAX_9,
    CANALES_9,
    C_S9,
    D_OIDOS_9,
    F_MIN_AUDIBLE,
    F_MAX_AUDIBLE,
    FS_HARDWARE,
    BITS_HARDWARE,
    CANALES_HARDWARE,
)
from base9.frecuencia import F0, NOTAS, N_OCTAVAS, N_NOTAS


CAT = "Audio"


# ============================================================
# HELPERS (sin math, sin float)
# ============================================================

def _f_refresh_9():
    return Fraction(F_REFRESH_9)


def _buffer_9():
    return Fraction(BUFFER_9)


def _fs_canon_9():
    return Fraction(FS_CANON_9)


def _f_min_9():
    return Fraction(F_MIN_9)


def _f_max_9():
    return Fraction(F_MAX_9)


def _bits_9():
    return Fraction(BITS_9)


def _amplitud_max_9():
    return Fraction(AMPLITUD_MAX_9)


def _canales_9():
    return Fraction(CANALES_9)


def _c_s9():
    return C_S9


def _d_oidos_9():
    return Fraction(D_OIDOS_9)


def _f_min_audible():
    return Fraction(F_MIN_AUDIBLE)


def _f_max_audible():
    return Fraction(F_MAX_AUDIBLE)


def _fs_hardware():
    return Fraction(FS_HARDWARE)


def _bits_hardware():
    return Fraction(BITS_HARDWARE)


def _canales_hardware():
    return Fraction(CANALES_HARDWARE)


def _f0():
    return Fraction(F0)


def _n_octavas():
    return Fraction(N_OCTAVAS)


def _n_notas():
    return Fraction(N_NOTAS)


def _n_notas_total():
    """72 notas = 6 octavas × 12 notas"""
    return Fraction(N_OCTAVAS) * Fraction(N_NOTAS)


def _amplitud_max_9_calculo():
    """2^18 - 1 = 262143"""
    return Fraction(2) ** 18 - 1


def _bits_9_es_2x9():
    """BITS_9 = 2 × 9"""
    return Fraction(int(BITS_9 == 2 * 9))


def _canales_9_es_9():
    """CANALES_9 = 9"""
    return Fraction(int(CANALES_9 == 9))


def _nyquist_canon():
    """FS_CANON_9 / 2 = 23328 Hz"""
    return Fraction(FS_CANON_9 // 2)


def _nyquist_hardware():
    """FS_HARDWARE / 2 = 22050 Hz"""
    return Fraction(FS_HARDWARE // 2)


def _buffer_es_54x9():
    """BUFFER_9 = F_REFRESH_9 × 9"""
    return Fraction(int(BUFFER_9 == F_REFRESH_9 * 9))


def _fs_canon_mayor_hardware():
    """FS_CANON_9 (46656) > FS_HARDWARE (44100)"""
    return Fraction(int(FS_CANON_9 > FS_HARDWARE))


def _fs_canon_cumple_nyquist():
    """FS_CANON_9 / 2 > F_MAX_9"""
    return Fraction(int(FS_CANON_9 // 2 > F_MAX_9))


def _f_min_9_es_f0_medios():
    """F_MIN_9 = F0 / 2"""
    return Fraction(int(F_MIN_9 == F0 / 2))


def _f_max_9_es_f0_x512():
    """F_MAX_9 = F0 × 512"""
    return Fraction(int(F_MAX_9 == F0 * 512))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_AUDIO = {

    # ============================================================
    # CONSTANTES CANÓNICAS (JERARQUÍA DE TASAS)
    # ============================================================

    "f_refresh_9_54": {
        "nombre": "F_REFRESH_9 = 54 Hz",
        "categoria": CAT,
        "lhs": _f_refresh_9,
        "rhs": lambda: Fraction(54),
        "pasos": ["Reloj de refresco = 54 Hz (LA oct 1)"],
    },

    "buffer_9_486": {
        "nombre": "BUFFER_9 = 486 Hz",
        "categoria": CAT,
        "lhs": _buffer_9,
        "rhs": lambda: Fraction(486),
        "pasos": ["Buffer de generación = 54 × 9 = 486 Hz"],
    },

    "fs_canon_9_46656": {
        "nombre": "FS_CANON_9 = 46656 Hz",
        "categoria": CAT,
        "lhs": _fs_canon_9,
        "rhs": lambda: Fraction(46656),
        "pasos": ["Sample Rate canónico = 9³ × 2⁶ = 46656 Hz"],
    },

    "f_min_9_20_25": {
        "nombre": "F_MIN_9 = 20.25 Hz",
        "categoria": CAT,
        "lhs": _f_min_9,
        "rhs": lambda: Fraction(81, 4),
        "pasos": ["Punto de partida de la espiral = 40.5 / 2 = 20.25 Hz"],
    },

    "f_max_9_20736": {
        "nombre": "F_MAX_9 = 20736 Hz",
        "categoria": CAT,
        "lhs": _f_max_9,
        "rhs": lambda: Fraction(20736),
        "pasos": ["Punto máximo de la espiral = 20.25 × 1024 = 20736 Hz"],
    },

    "bits_9_18": {
        "nombre": "BITS_9 = 18",
        "categoria": CAT,
        "lhs": _bits_9,
        "rhs": lambda: Fraction(18),
        "pasos": ["18 = 2 × 9"],
    },

    "amplitud_max_9_262143": {
        "nombre": "AMPLITUD_MAX_9 = 262143",
        "categoria": CAT,
        "lhs": _amplitud_max_9,
        "rhs": lambda: Fraction(2) ** 18 - 1,
        "pasos": ["2^18 - 1 = 262143"],
    },

    "canales_9_9": {
        "nombre": "CANALES_9 = 9",
        "categoria": CAT,
        "lhs": _canales_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 canales canónicos"],
    },

    "c_s9_342": {
        "nombre": "C_S9 = 342 m/s",
        "categoria": CAT,
        "lhs": _c_s9,
        "rhs": lambda: Fraction(342),
        "pasos": ["c_s,9 = 420₉ m/s = 342₁₀"],
    },

    "d_oidos_9_9": {
        "nombre": "D_OIDOS_9 = 9 cm",
        "categoria": CAT,
        "lhs": _d_oidos_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["Distancia entre oídos = 9 cm"],
    },

    "f0_81_2": {
        "nombre": "F0 = 81/2 Hz",
        "categoria": CAT,
        "lhs": _f0,
        "rhs": lambda: Fraction(81, 2),
        "pasos": ["Frecuencia fundamental = 40.5 Hz"],
    },

    "n_octavas_6": {
        "nombre": "N_OCTAVAS = 6",
        "categoria": CAT,
        "lhs": _n_octavas,
        "rhs": lambda: Fraction(6),
        "pasos": ["6 octavas del canon"],
    },

    "n_notas_12": {
        "nombre": "N_NOTAS = 12",
        "categoria": CAT,
        "lhs": _n_notas,
        "rhs": lambda: Fraction(12),
        "pasos": ["12 notas por octava"],
    },

    "n_notas_total_72": {
        "nombre": "Total notas = 72",
        "categoria": CAT,
        "lhs": _n_notas_total,
        "rhs": lambda: Fraction(72),
        "pasos": ["6 octavas × 12 notas = 72"],
    },

    # ============================================================
    # CONSTANTES DE HARDWARE
    # ============================================================

    "fs_hardware_44100": {
        "nombre": "FS_HARDWARE = 44100 Hz",
        "categoria": CAT,
        "lhs": _fs_hardware,
        "rhs": lambda: Fraction(44100),
        "pasos": ["Hardware estándar CD (Base 10)"],
    },

    "bits_hardware_16": {
        "nombre": "BITS_HARDWARE = 16",
        "categoria": CAT,
        "lhs": _bits_hardware,
        "rhs": lambda: Fraction(16),
        "pasos": ["WAV estándar 16 bits"],
    },

    "canales_hardware_2": {
        "nombre": "CANALES_HARDWARE = 2",
        "categoria": CAT,
        "lhs": _canales_hardware,
        "rhs": lambda: Fraction(2),
        "pasos": ["Estéreo para binaural"],
    },

    # ============================================================
    # RANGO AUDIBLE
    # ============================================================

    "f_min_audible_20": {
        "nombre": "F_MIN_AUDIBLE = 20 Hz",
        "categoria": CAT,
        "lhs": _f_min_audible,
        "rhs": lambda: Fraction(20),
        "pasos": ["Límite inferior audible humano"],
    },

    "f_max_audible_20000": {
        "nombre": "F_MAX_AUDIBLE = 20000 Hz",
        "categoria": CAT,
        "lhs": _f_max_audible,
        "rhs": lambda: Fraction(20000),
        "pasos": ["Límite superior audible humano"],
    },

    # ============================================================
    # PROPIEDADES DE LAS CONSTANTES
    # ============================================================

    "bits_9_es_2x9": {
        "nombre": "BITS_9 = 2 × 9",
        "categoria": CAT,
        "lhs": _bits_9_es_2x9,
        "rhs": lambda: Fraction(1),
        "pasos": ["18 = 2 × 9"],
    },

    "canales_9_es_9": {
        "nombre": "CANALES_9 = 9",
        "categoria": CAT,
        "lhs": _canales_9_es_9,
        "rhs": lambda: Fraction(1),
        "pasos": ["9 canales"],
    },

    "buffer_es_54x9": {
        "nombre": "BUFFER_9 = 54 × 9",
        "categoria": CAT,
        "lhs": _buffer_es_54x9,
        "rhs": lambda: Fraction(1),
        "pasos": ["486 = 54 × 9"],
    },

    "fs_canon_mayor_hardware": {
        "nombre": "FS_CANON_9 > FS_HARDWARE",
        "categoria": CAT,
        "lhs": _fs_canon_mayor_hardware,
        "rhs": lambda: Fraction(1),
        "pasos": ["46656 > 44100"],
    },

    "f_min_9_es_f0_medios": {
        "nombre": "F_MIN_9 = F0 / 2",
        "categoria": CAT,
        "lhs": _f_min_9_es_f0_medios,
        "rhs": lambda: Fraction(1),
        "pasos": ["20.25 = 40.5 / 2"],
    },

    "f_max_9_es_f0_x512": {
        "nombre": "F_MAX_9 = F0 × 512",
        "categoria": CAT,
        "lhs": _f_max_9_es_f0_x512,
        "rhs": lambda: Fraction(1),
        "pasos": ["20736 = 40.5 × 512"],
    },

    # ============================================================
    # NYQUIST Y CÁLCULOS
    # ============================================================

    "amplitud_max_9_calculo": {
        "nombre": "2^18 - 1 = 262143",
        "categoria": CAT,
        "lhs": _amplitud_max_9_calculo,
        "rhs": lambda: Fraction(262143),
        "pasos": ["Cálculo de la amplitud máxima"],
    },

    "nyquist_canon_23328": {
        "nombre": "Nyquist(FS_CANON_9) = 23328 Hz",
        "categoria": CAT,
        "lhs": _nyquist_canon,
        "rhs": lambda: Fraction(23328),
        "pasos": ["46656 / 2 = 23328 Hz"],
    },

    "nyquist_hardware_22050": {
        "nombre": "Nyquist(FS_HARDWARE) = 22050 Hz",
        "categoria": CAT,
        "lhs": _nyquist_hardware,
        "rhs": lambda: Fraction(22050),
        "pasos": ["44100 / 2 = 22050 Hz"],
    },

    "fs_canon_cumple_nyquist": {
        "nombre": "FS_CANON_9 cumple Nyquist para la espiral",
        "categoria": CAT,
        "lhs": _fs_canon_cumple_nyquist,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "23328 > 20736 ✅",
            "El Sample Rate canónico cubre toda la espiral",
        ],
    },

    # ============================================================
    # NO-TEOREMAS (para documentar lo que NO se usa)
    # ============================================================

    "no_440_hz": {
        "nombre": "F0 ≠ 440 Hz",
        "categoria": CAT,
        "lhs": _f0,
        "rhs": lambda: Fraction(440),
        "pasos": [
            "El canon usa F0 = 81/2 = 40.5 Hz",
            "NO usa 440 Hz (euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_c_s_343": {
        "nombre": "C_S9 ≠ 343 m/s",
        "categoria": CAT,
        "lhs": _c_s9,
        "rhs": lambda: Fraction(343),
        "pasos": [
            "El canon usa C_S9 = 342 m/s",
            "NO usa 343 m/s (aire euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_bits_16_canon": {
        "nombre": "BITS_9 ≠ 16",
        "categoria": CAT,
        "lhs": _bits_9,
        "rhs": lambda: Fraction(16),
        "pasos": [
            "El canon usa BITS_9 = 18 = 2 × 9",
            "NO usa 16 bits (hardware Base 10)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_canales_2_canon": {
        "nombre": "CANALES_9 ≠ 2",
        "categoria": CAT,
        "lhs": _canales_9,
        "rhs": lambda: Fraction(2),
        "pasos": [
            "El canon usa CANALES_9 = 9",
            "NO usa 2 canales (estéreo euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_44100_canon": {
        "nombre": "FS_CANON_9 ≠ 44100 Hz",
        "categoria": CAT,
        "lhs": _fs_canon_9,
        "rhs": lambda: Fraction(44100),
        "pasos": [
            "El canon usa FS_CANON_9 = 46656 Hz",
            "44100 Hz es hardware Base 10, no canon",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_AUDIO", "CAT"]