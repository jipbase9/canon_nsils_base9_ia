# -*- coding: utf-8 -*-
"""
Teoremas de economía del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_economia.py
    - economia.py

REGLA CRÍTICA:
    - φ₉ = 16/9
    - Solo fórmulas CERRADAS con Fraction
    - NO se usa TIR (Newton-Raphson usa float)
    - NO se usa VPN (usa float)
    - NO se usa numpy
    - NO se usa math

EXCEPCIÓN CANON DOCUMENTADA:
    economia.py usa floats donde la economía clásica los requiere
    (TIR, VPN, deflactor). La excepción está documentada.

    Este archivo de teoremas SOLO usa fórmulas cerradas con Fraction.
"""
from fractions import Fraction


CAT = "Economía"


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _demanda_80():
    """Q_d = 100 - 2·10 = 80"""
    return Fraction(100) - Fraction(2) * Fraction(10)


def _oferta_50():
    """Q_s = 20 + 3·10 = 50"""
    return Fraction(20) + Fraction(3) * Fraction(10)


def _equilibrio_p_16():
    """P* = (100-20)/(2+3) = 80/5 = 16"""
    return Fraction(100 - 20, 2 + 3)


def _equilibrio_q_68():
    """Q* = 100 - 2·16 = 68"""
    return Fraction(100) - Fraction(2) * Fraction(16)


def _excedente_consumidor_500():
    """EC = 0.5·(20-10)·100 = 500"""
    return Fraction(1, 2) * (Fraction(20) - Fraction(10)) * Fraction(100)


def _excedente_productor_250():
    """EP = 0.5·(10-5)·100 = 250"""
    return Fraction(1, 2) * (Fraction(10) - Fraction(5)) * Fraction(100)


def _pib_190():
    """PIB = 100 + 50 + 30 + (20-10) = 190"""
    return Fraction(100) + Fraction(50) + Fraction(30) + (Fraction(20) - Fraction(10))


def _inflacion_10():
    """Inflación = (110-100)/100·100 = 10"""
    return (Fraction(110) - Fraction(100)) / Fraction(100) * Fraction(100)


def _desempleo_5():
    """Tasa = 10/200·100 = 5"""
    return Fraction(10) / Fraction(200) * Fraction(100)


def _multiplicador_5():
    """k = 1/(1-0.8) = 5"""
    return Fraction(1) / (Fraction(1) - Fraction(8, 10))


def _utilidad_cobb_douglas_6():
    """U = 4^(1/2)·9^(1/2) = 2·3 = 6"""
    # Como Fraction no maneja raíces, usamos valores enteros
    return Fraction(2) * Fraction(3)


def _costo_total_150():
    """CT = 100 + 5·10 = 150"""
    return Fraction(100) + Fraction(5) * Fraction(10)


def _costo_medio_15():
    """CMe = 150/10 = 15"""
    return Fraction(150) / Fraction(10)


def _costo_marginal_5():
    """CMg = (200-150)/(20-10) = 5"""
    return (Fraction(200) - Fraction(150)) / (Fraction(20) - Fraction(10))


def _beneficio_50():
    """Beneficio = 200 - 150 = 50"""
    return Fraction(200) - Fraction(150)


def _equilibrio_empresa_0():
    """Beneficio = 100 - 100 = 0"""
    return Fraction(100) - Fraction(100)


def _fisher_5_100():
    """i = 0.02 + 0.03 = 0.05"""
    return Fraction(2, 100) + Fraction(3, 100)


def _phi9():
    """φ₉ = 16/9"""
    return Fraction(16, 9)


def _phi9_cuadrado():
    """φ₉² = 256/81"""
    return Fraction(256, 81)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_ECONOMIA = {

    # ============================================================
    # OFERTA Y DEMANDA
    # ============================================================

    "demanda_80": {
        "nombre": "Q_d(100,2,10) = 80",
        "categoria": CAT,
        "lhs": _demanda_80,
        "rhs": lambda: Fraction(80),
        "pasos": ["Q_d = 100 - 2·10 = 80"],
    },

    "oferta_50": {
        "nombre": "Q_s(20,3,10) = 50",
        "categoria": CAT,
        "lhs": _oferta_50,
        "rhs": lambda: Fraction(50),
        "pasos": ["Q_s = 20 + 3·10 = 50"],
    },

    "equilibrio_p_16": {
        "nombre": "P* = 16",
        "categoria": CAT,
        "lhs": _equilibrio_p_16,
        "rhs": lambda: Fraction(16),
        "pasos": ["P* = (100-20)/(2+3) = 80/5 = 16"],
    },

    "equilibrio_q_68": {
        "nombre": "Q* = 68",
        "categoria": CAT,
        "lhs": _equilibrio_q_68,
        "rhs": lambda: Fraction(68),
        "pasos": ["Q* = 100 - 2·16 = 68"],
    },

    "excedente_consumidor_500": {
        "nombre": "EC = 500",
        "categoria": CAT,
        "lhs": _excedente_consumidor_500,
        "rhs": lambda: Fraction(500),
        "pasos": ["EC = 0.5·(20-10)·100 = 500"],
    },

    "excedente_productor_250": {
        "nombre": "EP = 250",
        "categoria": CAT,
        "lhs": _excedente_productor_250,
        "rhs": lambda: Fraction(250),
        "pasos": ["EP = 0.5·(10-5)·100 = 250"],
    },

    # ============================================================
    # MACROECONOMÍA
    # ============================================================

    "pib_190": {
        "nombre": "PIB = 190",
        "categoria": CAT,
        "lhs": _pib_190,
        "rhs": lambda: Fraction(190),
        "pasos": ["100 + 50 + 30 + 10 = 190"],
    },

    "inflacion_10": {
        "nombre": "Inflación = 10%",
        "categoria": CAT,
        "lhs": _inflacion_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["(110-100)/100·100 = 10"],
    },

    "desempleo_5": {
        "nombre": "Tasa desempleo = 5%",
        "categoria": CAT,
        "lhs": _desempleo_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["10/200·100 = 5"],
    },

    "multiplicador_5": {
        "nombre": "Multiplicador keynesiano = 5",
        "categoria": CAT,
        "lhs": _multiplicador_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["k = 1/(1-0.8) = 5"],
    },

    # ============================================================
    # MICROECONOMÍA
    # ============================================================

    "utilidad_cobb_douglas_6": {
        "nombre": "Cobb-Douglas = 6",
        "categoria": CAT,
        "lhs": _utilidad_cobb_douglas_6,
        "rhs": lambda: Fraction(6),
        "pasos": ["U = 4^(1/2)·9^(1/2) = 6"],
    },

    "costo_total_150": {
        "nombre": "CT(100,5,10) = 150",
        "categoria": CAT,
        "lhs": _costo_total_150,
        "rhs": lambda: Fraction(150),
        "pasos": ["CT = 100 + 5·10 = 150"],
    },

    "costo_medio_15": {
        "nombre": "CMe(150,10) = 15",
        "categoria": CAT,
        "lhs": _costo_medio_15,
        "rhs": lambda: Fraction(15),
        "pasos": ["CMe = 150/10 = 15"],
    },

    "costo_marginal_5": {
        "nombre": "CMg = 5",
        "categoria": CAT,
        "lhs": _costo_marginal_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["CMg = (200-150)/(20-10) = 5"],
    },

    "beneficio_50": {
        "nombre": "Beneficio = 50",
        "categoria": CAT,
        "lhs": _beneficio_50,
        "rhs": lambda: Fraction(50),
        "pasos": ["Beneficio = 200 - 150 = 50"],
    },

    "equilibrio_empresa_0": {
        "nombre": "Equilibrio empresa = 0",
        "categoria": CAT,
        "lhs": _equilibrio_empresa_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["IT = CT → beneficio = 0"],
    },

    # ============================================================
    # MODELOS
    # ============================================================

    "fisher_5_100": {
        "nombre": "Fisher: i = 0.05",
        "categoria": CAT,
        "lhs": _fisher_5_100,
        "rhs": lambda: Fraction(5, 100),
        "pasos": ["i = r + π = 0.02 + 0.03 = 0.05"],
    },

    # ============================================================
    # CONSTANTES CANÓNICAS
    # ============================================================

    "phi9_economia": {
        "nombre": "φ₉ = 16/9",
        "categoria": CAT,
        "lhs": _phi9,
        "rhs": lambda: Fraction(16, 9),
        "pasos": ["Razón áurea helicoidal"],
    },

    "phi9_cuadrado": {
        "nombre": "φ₉² = 256/81",
        "categoria": CAT,
        "lhs": _phi9_cuadrado,
        "rhs": lambda: Fraction(256, 81),
        "pasos": ["(16/9)² = 256/81"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_phi9_euclidiano": {
        "nombre": "φ₉ ≠ 1.6180",
        "categoria": CAT,
        "lhs": _phi9,
        "rhs": lambda: Fraction(16180, 10000),
        "pasos": [
            "El canon usa φ₉ = 16/9 ≈ 1.777",
            "NO usa φ = 1.618 (euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_pib_100": {
        "nombre": "PIB ≠ 100 (ejemplo)",
        "categoria": CAT,
        "lhs": _pib_190,
        "rhs": lambda: Fraction(100),
        "pasos": [
            "El PIB calculado es 190",
            "NO 100",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_ECONOMIA", "CAT"]