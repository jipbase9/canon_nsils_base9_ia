"""
Finanzas Helicoidal Base 9.
Interes, opciones, riesgo y portafolios.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con finanzas cuantitativas.
    Requiere numpy para operaciones matriciales (w @ cov @ w),
    percentiles (percentile) y funciones especiales (exp, sqrt).

    El canon interno (constante PHI9) sigue siendo del sistema Base 9.
    Solo las OPERACIONES NUMERICAS usan numpy para interactuar con el
    dominio de las finanzas.

    Misma logica que machine_learning.py, computacion_cuantica.py,
    procesamiento_senales.py, estadistica.py, dinamica_fluidos.py.

REGLA FUNDAMENTAL:
    - phi_9 = 16/9
    - Modelos clasicos (Black-Scholes, CAPM) usan funciones estandar
      de finanzas cuantitativas (no hay version "canonica" de estas).
"""

import numpy as np  # EXCEPCION CANON: dependencia externa

from .constantes import PHI9


# ============================================================
# INTERES
# ============================================================

def interes_simple(P, r, t):
    """I = P * r * t."""
    return P * r * t


def interes_compuesto(P, r, t, n=1):
    """A = P * (1 + r/n)^(n*t)."""
    if n == 0:
        raise ValueError("n no puede ser cero")
    return P * (1 + r / n) ** (n * t)


def interes_continuo(P, r, t):
    """A = P * e^(r*t)."""
    return P * np.exp(r * t)  # EXCEPCION CANON


def tasa_efectiva_anual(r_nominal, n):
    """TEA = (1 + r/n)^n - 1."""
    if n == 0:
        raise ValueError("n no puede ser cero")
    return (1 + r_nominal / n) ** n - 1


def valor_presente(FV, r, t):
    """VP = FV / (1+r)^t."""
    return FV / (1 + r) ** t


def valor_futuro(PV, r, t):
    """VF = PV * (1+r)^t."""
    return PV * (1 + r) ** t


def anualidad_pago(PV, r, n):
    """Pago de una anualidad: PMT = PV*r / (1 - (1+r)^(-n))."""
    if n == 0 or r == 0:
        raise ValueError("n y r no pueden ser cero")
    return PV * r / (1 - (1 + r) ** (-n))


# ============================================================
# PORTAFOLIOS
# ============================================================

def rendimiento_esperado(pesos, rendimientos):
    """E[R] = Sum w_i * E[R_i]."""
    return sum(w * r for w, r in zip(pesos, rendimientos))


def varianza_portafolio(pesos, cov_matrix):
    """sigma^2 = w^T * Sigma * w."""
    w = np.array(pesos)  # EXCEPCION CANON
    return w @ np.array(cov_matrix) @ w  # EXCEPCION CANON


def desviacion_portafolio(pesos, cov_matrix):
    """sigma = sqrt(w^T * Sigma * w)."""
    return np.sqrt(varianza_portafolio(pesos, cov_matrix))  # EXCEPCION CANON


def sharpe_ratio(rendimiento, tasa_libre, desviacion):
    """Sharpe = (E[R] - Rf) / sigma."""
    if desviacion == 0:
        raise ValueError("desviacion no puede ser cero")
    return (rendimiento - tasa_libre) / desviacion


def beta_activo(cov_activo_mercado, var_mercado):
    """beta = Cov(R_i, R_m) / Var(R_m)."""
    if var_mercado == 0:
        raise ValueError("var_mercado no puede ser cero")
    return cov_activo_mercado / var_mercado


def capm(tasa_libre, beta, prima_mercado):
    """CAPM: E[R] = Rf + beta * (E[Rm] - Rf)."""
    return tasa_libre + beta * prima_mercado


# ============================================================
# OPCIONES
# ============================================================

def black_scholes_call(S, K, T, r, sigma):
    """Precio de opcion call europea (Black-Scholes)."""
    from math import log, sqrt, exp, erf  # EXCEPCION CANON

    def N(x):
        return 0.5 * (1 + erf(x / sqrt(2)))  # EXCEPCION CANON

    d1 = (log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * sqrt(T))  # EXCEPCION CANON
    d2 = d1 - sigma * sqrt(T)  # EXCEPCION CANON
    return S * N(d1) - K * exp(-r * T) * N(d2)  # EXCEPCION CANON


def black_scholes_put(S, K, T, r, sigma):
    """Precio de opcion put europea."""
    from math import log, sqrt, exp, erf  # EXCEPCION CANON

    def N(x):
        return 0.5 * (1 + erf(x / sqrt(2)))  # EXCEPCION CANON

    d1 = (log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * sqrt(T))  # EXCEPCION CANON
    d2 = d1 - sigma * sqrt(T)  # EXCEPCION CANON
    return K * exp(-r * T) * N(-d2) - S * N(-d1)  # EXCEPCION CANON


def paridad_call_put(C, P, S, K, r, T):
    """Paridad call-put: C - P = S - K * e^(-rT)."""
    return C - P - (S - K * np.exp(-r * T))  # EXCEPCION CANON


def delta_call(S, K, T, r, sigma):
    """Delta de una opcion call."""
    from math import log, sqrt, erf  # EXCEPCION CANON

    def N(x):
        return 0.5 * (1 + erf(x / sqrt(2)))  # EXCEPCION CANON

    d1 = (log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * sqrt(T))  # EXCEPCION CANON
    return N(d1)


# ============================================================
# RIESGO
# ============================================================

def valor_en_riesgo(rendimiento, desviacion, confianza=0.95):
    """VaR = -(R - z * sigma)."""
    z_scores = {0.90: 1.282, 0.95: 1.645, 0.99: 2.326}
    z = z_scores.get(confianza, 1.645)
    return -(rendimiento - z * desviacion)


def var_historico(rendimientos, confianza=0.95):
    """VaR historico (percentil)."""
    return -np.percentile(rendimientos, (1 - confianza) * 100)  # EXCEPCION CANON


def maximo_drawdown(precios):
    """Maximo drawdown."""
    picos = np.maximum.accumulate(precios)  # EXCEPCION CANON
    drawdowns = (picos - precios) / picos
    return np.max(drawdowns)  # EXCEPCION CANON


# ============================================================
# VALORACION
# ============================================================

def valoracion_dividendos(D, r, g):
    """Modelo de Gordon: P = D / (r - g)."""
    if r == g:
        raise ValueError("r no puede ser igual a g")
    return D / (r - g)


def valoracion_flujos_libres(FCF, WACC, g):
    """Valor terminal = FCF * (1+g) / (WACC - g)."""
    if WACC == g:
        raise ValueError("WACC no puede ser igual a g")
    return FCF * (1 + g) / (WACC - g)


def precio_beneficio(precio, BPA):
    """P/E ratio."""
    if BPA == 0:
        raise ValueError("BPA no puede ser cero")
    return precio / BPA


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Interes
    "interes_simple", "interes_compuesto", "interes_continuo",
    "tasa_efectiva_anual", "valor_presente", "valor_futuro",
    "anualidad_pago",
    # Portafolios
    "rendimiento_esperado", "varianza_portafolio",
    "desviacion_portafolio", "sharpe_ratio",
    "beta_activo", "capm",
    # Opciones
    "black_scholes_call", "black_scholes_put",
    "paridad_call_put", "delta_call",
    # Riesgo
    "valor_en_riesgo", "var_historico", "maximo_drawdown",
    # Valoracion
    "valoracion_dividendos", "valoracion_flujos_libres",
    "precio_beneficio",
]