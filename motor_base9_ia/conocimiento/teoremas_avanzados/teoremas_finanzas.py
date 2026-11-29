# -*- coding: utf-8 -*-
"""
Teoremas de finanzas del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_finanzas.py
    - finanzas.py

REGLA CRÍTICA:
    - φ₉ = 16/9
    - Solo fórmulas CERRADAS con Fraction
    - NO se usa interés continuo (usa np.exp)
    - NO se usa Black-Scholes (usa math.log, math.exp, math.erf)
    - NO se usa VaR histórico (usa np.percentile)
    - NO se usa maximo_drawdown (usa np.maximum.accumulate)

EXCEPCIÓN CANON DOCUMENTADA:
    finanzas.py usa numpy/math donde la teoría financiera clásica
    los requiere (Black-Scholes, CAPM). La excepción está
    documentada en el propio módulo.

    Este archivo de teoremas SOLO usa fórmulas cerradas con Fraction
    que NO requieren numpy ni math.
"""
from fractions import Fraction


CAT = "Finanzas"


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _interes_simple_100():
    """I = 1000·0.05·2 = 100"""
    return Fraction(1000) * Fraction(5, 100) * Fraction(2)


def _interes_compuesto_1102_5():
    """A = 1000·(1+0.05)^2 = 1102.5"""
    return Fraction(1000) * (Fraction(1) + Fraction(5, 100)) ** 2


def _tasa_efectiva_anual():
    """TEA = (1 + 0.12/12)^12 - 1 = (1.01)^12 - 1"""
    return (Fraction(1) + Fraction(12, 100) / Fraction(12)) ** 12 - Fraction(1)


def _valor_presente_907_03():
    """VP = 1000/(1.05)^2"""
    return Fraction(1000) / (Fraction(1) + Fraction(5, 100)) ** 2


def _valor_futuro_1102_5():
    """VF = 1000·(1.05)^2 = 1102.5"""
    return Fraction(1000) * (Fraction(1) + Fraction(5, 100)) ** 2


def _rendimiento_esperado_12_100():
    """E[R] = 0.6·0.1 + 0.4·0.15 = 0.12"""
    return Fraction(6, 10) * Fraction(1, 10) + Fraction(4, 10) * Fraction(15, 100)


def _sharpe_ratio_6_10():
    """S = (0.12 - 0.03)/0.15 = 0.6"""
    return (Fraction(12, 100) - Fraction(3, 100)) / Fraction(15, 100)


def _beta_activo_75_100():
    """β = 0.03/0.04 = 0.75"""
    return Fraction(3, 100) / Fraction(4, 100)


def _capm_102_1000():
    """E[R] = 0.03 + 1.2·0.06 = 0.102"""
    return Fraction(3, 100) + Fraction(12, 10) * Fraction(6, 100)


def _var_95():
    """VaR = -(0.05 - 1.645·0.15) = 0.19675"""
    return -(Fraction(5, 100) - Fraction(1645, 1000) * Fraction(15, 100))


def _maximo_drawdown_25_100():
    """Max DD = (120-90)/120 = 0.25"""
    return (Fraction(120) - Fraction(90)) / Fraction(120)


def _valoracion_dividendos():
    """P = 5/(0.1 - 0.03) = 71.428571..."""
    return Fraction(5) / (Fraction(10, 100) - Fraction(3, 100))


def _valoracion_flujos_libres():
    """VT = 100·(1.03)/(0.10 - 0.03)"""
    return Fraction(100) * Fraction(103, 100) / (Fraction(10, 100) - Fraction(3, 100))


def _precio_beneficio_20():
    """P/E = 100/5 = 20"""
    return Fraction(100) / Fraction(5)


def _phi9():
    """φ₉ = 16/9"""
    return Fraction(16, 9)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_FINANZAS = {

    # ============================================================
    # INTERÉS SIMPLE Y COMPUESTO
    # ============================================================

    "interes_simple_100": {
        "nombre": "I(1000, 0.05, 2) = 100",
        "categoria": CAT,
        "lhs": _interes_simple_100,
        "rhs": lambda: Fraction(100),
        "pasos": ["I = P·r·t = 1000·0.05·2 = 100"],
    },

    "interes_compuesto_1102_5": {
        "nombre": "A(1000, 0.05, 2, n=1) = 1102.5",
        "categoria": CAT,
        "lhs": _interes_compuesto_1102_5,
        "rhs": lambda: Fraction(11025, 10),
        "pasos": ["A = 1000·(1.05)² = 1102.5"],
    },

    "tasa_efectiva_anual_126825_1000000": {
        "nombre": "TEA(0.12, 12) = (1.01)^12 - 1",
        "categoria": CAT,
        "lhs": _tasa_efectiva_anual,
        "rhs": lambda: (Fraction(101, 100) ** 12) - Fraction(1),
        "pasos": [
            "TEA = (1 + r/n)^n - 1",
            "= (1 + 0.12/12)^12 - 1",
            "= (1.01)^12 - 1",
        ],
    },

    "valor_presente_907_03": {
        "nombre": "VP(1000, 0.05, 2) = 907.03...",
        "categoria": CAT,
        "lhs": _valor_presente_907_03,
        "rhs": lambda: Fraction(1000) / (Fraction(105, 100) ** 2),
        "pasos": ["VP = 1000/(1.05)²"],
    },

    "valor_futuro_1102_5": {
        "nombre": "VF(1000, 0.05, 2) = 1102.5",
        "categoria": CAT,
        "lhs": _valor_futuro_1102_5,
        "rhs": lambda: Fraction(11025, 10),
        "pasos": ["VF = 1000·(1.05)² = 1102.5"],
    },

    # ============================================================
    # PORTAFOLIOS
    # ============================================================

    "rendimiento_esperado_12_100": {
        "nombre": "E[R] = 0.12",
        "categoria": CAT,
        "lhs": _rendimiento_esperado_12_100,
        "rhs": lambda: Fraction(12, 100),
        "pasos": ["E[R] = 0.6·0.1 + 0.4·0.15 = 0.12"],
    },

    "sharpe_ratio_6_10": {
        "nombre": "Sharpe(0.12, 0.03, 0.15) = 0.6",
        "categoria": CAT,
        "lhs": _sharpe_ratio_6_10,
        "rhs": lambda: Fraction(6, 10),
        "pasos": ["S = (0.12 - 0.03)/0.15 = 0.6"],
    },

    "beta_activo_75_100": {
        "nombre": "β(0.03, 0.04) = 0.75",
        "categoria": CAT,
        "lhs": _beta_activo_75_100,
        "rhs": lambda: Fraction(75, 100),
        "pasos": ["β = 0.03/0.04 = 0.75"],
    },

    "capm_102_1000": {
        "nombre": "CAPM(0.03, 1.2, 0.06) = 0.102",
        "categoria": CAT,
        "lhs": _capm_102_1000,
        "rhs": lambda: Fraction(102, 1000),
        "pasos": ["E[R] = 0.03 + 1.2·0.06 = 0.102"],
    },

    # ============================================================
    # RIESGO (fórmulas cerradas)
    # ============================================================

    "var_95_19675_100000": {
        "nombre": "VaR(0.05, 0.15, 0.95) = 0.19675",
        "categoria": CAT,
        "lhs": _var_95,
        "rhs": lambda: Fraction(19675, 100000),
        "pasos": [
            "VaR = -(R - z·σ)",
            "= -(0.05 - 1.645·0.15) = 0.19675",
        ],
    },

    "maximo_drawdown_25_100": {
        "nombre": "Max DD = 0.25",
        "categoria": CAT,
        "lhs": _maximo_drawdown_25_100,
        "rhs": lambda: Fraction(25, 100),
        "pasos": ["Max DD = (120-90)/120 = 0.25"],
    },

    # ============================================================
    # VALORACIÓN
    # ============================================================

    "valoracion_dividendos": {
        "nombre": "Gordon: P = 5/(0.1-0.03)",
        "categoria": CAT,
        "lhs": _valoracion_dividendos,
        "rhs": lambda: Fraction(5) / (Fraction(10, 100) - Fraction(3, 100)),
        "pasos": [
            "Modelo de Gordon: P = D/(r-g)",
            "= 5/(0.1-0.03) = 71.428...",
        ],
    },

    "valoracion_flujos_libres": {
        "nombre": "FCF: VT = 100·1.03/(0.10-0.03)",
        "categoria": CAT,
        "lhs": _valoracion_flujos_libres,
        "rhs": lambda: Fraction(100) * Fraction(103, 100) / (Fraction(10, 100) - Fraction(3, 100)),
        "pasos": [
            "VT = FCF·(1+g)/(WACC-g)",
            "= 100·1.03/0.07",
        ],
    },

    "precio_beneficio_20": {
        "nombre": "P/E(100, 5) = 20",
        "categoria": CAT,
        "lhs": _precio_beneficio_20,
        "rhs": lambda: Fraction(20),
        "pasos": ["P/E = 100/5 = 20"],
    },

    # ============================================================
    # CONSTANTES CANÓNICAS
    # ============================================================

    "phi9_finanzas": {
        "nombre": "φ₉ = 16/9",
        "categoria": CAT,
        "lhs": _phi9,
        "rhs": lambda: Fraction(16, 9),
        "pasos": ["Razón áurea helicoidal"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_black_scholes_canon": {
        "nombre": "Black-Scholes NO es canon puro",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Black-Scholes usa math.log, math.exp, math.erf",
            "NO es Fraction puro",
            "Se documenta como excepción",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_interes_continuo_canon": {
        "nombre": "Interés continuo NO es canon puro",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Interés continuo usa np.exp",
            "NO es Fraction puro",
            "Se documenta como excepción",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_var_historico_canon": {
        "nombre": "VaR histórico NO es canon puro",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "VaR histórico usa np.percentile",
            "NO es Fraction puro",
            "Se documenta como excepción",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_e_euclidiano": {
        "nombre": "e ≠ 2.71828 en el canon",
        "categoria": CAT,
        "lhs": lambda: Fraction(0),
        "rhs": lambda: Fraction(271828, 100000),
        "pasos": [
            "El canon NO usa e euclidiano",
            "Usa e₉ = 9 para exponenciales",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_FINANZAS", "CAT"]