"""
Economía Helicoidal Base 9.
Oferta, demanda, equilibrio y modelos macroeconómicos.

REGLA FUNDAMENTAL:
    - φ₉ = 16/9
    - Funciones de oferta/demanda/equilibrio usan Fraction puro
    - Modelos con exponentes (Cobb-Douglas, Solow) usan ** (float
      permitido para exponentes fraccionarios)
    - NO se usa numpy

EXCEPCIÓN CANON DOCUMENTADA:
    Las funciones cobb_douglas, modelo_solow, estado_estacionario,
    funcion_produccion_cobb_douglas y tasa_interna_retorno usan
    exponentes/float porque el dominio económico lo requiere.
"""

from fractions import Fraction

from .constantes import PHI9


# ============================================================
# OFERTA Y DEMANDA
# ============================================================

def demanda_lineal(a, b, precio):
    """Q_d = a - b·P."""
    return Fraction(a) - Fraction(b) * Fraction(precio)


def oferta_lineal(c, d, precio):
    """Q_s = c + d·P."""
    return Fraction(c) + Fraction(d) * Fraction(precio)


def equilibrio_mercado(a, b, c, d):
    """Punto de equilibrio: Q_d = Q_s. Devuelve (P*, Q*)."""
    a = Fraction(a)
    b = Fraction(b)
    c = Fraction(c)
    d = Fraction(d)
    den = b + d
    if den == 0:
        raise ValueError("b + d no puede ser cero")
    P = (a - c) / den
    Q = a - b * P
    return P, Q


def elasticidad_precio(q1, q2, p1, p2):
    """Elasticidad precio de la demanda: E = (%dQ) / (%dP)."""
    q1 = Fraction(q1)
    q2 = Fraction(q2)
    p1 = Fraction(p1)
    p2 = Fraction(p2)
    if q1 == 0 or p1 == 0:
        raise ValueError("q1 y p1 no pueden ser cero")
    return ((q2 - q1) / q1) / ((p2 - p1) / p1)


def excedente_consumidor(precio_max, precio_eq, cantidad_eq):
    """Excedente del consumidor: EC = (1/2)·(P_max - P_eq)·Q_eq."""
    precio_max = Fraction(precio_max)
    precio_eq = Fraction(precio_eq)
    cantidad_eq = Fraction(cantidad_eq)
    return Fraction(1, 2) * (precio_max - precio_eq) * cantidad_eq


def excedente_productor(precio_min, precio_eq, cantidad_eq):
    """Excedente del productor: EP = (1/2)·(P_eq - P_min)·Q_eq."""
    precio_min = Fraction(precio_min)
    precio_eq = Fraction(precio_eq)
    cantidad_eq = Fraction(cantidad_eq)
    return Fraction(1, 2) * (precio_eq - precio_min) * cantidad_eq


# ============================================================
# MACROECONOMÍA
# ============================================================

def pib(C, I, G, X, M):
    """PIB = C + I + G + (X - M)."""
    return Fraction(C) + Fraction(I) + Fraction(G) + (Fraction(X) - Fraction(M))


def deflactor_pib(PIB_nominal, PIB_real):
    """Deflactor del PIB."""
    PIB_nominal = Fraction(PIB_nominal)
    PIB_real = Fraction(PIB_real)
    if PIB_real == 0:
        raise ValueError("PIB_real no puede ser cero")
    return PIB_nominal / PIB_real * 100


def inflacion(IPC1, IPC2):
    """Tasa de inflación."""
    IPC1 = Fraction(IPC1)
    IPC2 = Fraction(IPC2)
    if IPC1 == 0:
        raise ValueError("IPC1 no puede ser cero")
    return (IPC2 - IPC1) / IPC1 * 100


def tasa_desempleo(desempleados, fuerza_laboral):
    """Tasa de desempleo."""
    desempleados = Fraction(desempleados)
    fuerza_laboral = Fraction(fuerza_laboral)
    if fuerza_laboral == 0:
        raise ValueError("fuerza_laboral no puede ser cero")
    return desempleados / fuerza_laboral * 100


def multiplicador_keynesiano(pmc):
    """Multiplicador keynesiano: k = 1/(1-PMC)."""
    pmc = Fraction(pmc)
    den = 1 - pmc
    if den == 0:
        raise ValueError("1 - pmc no puede ser cero")
    return 1 / den


def curva_phillips(desempleo, inflacion_esperada, alpha):
    """Curva de Phillips: π = π_e - α·(u - u_n)."""
    desempleo = Fraction(desempleo)
    inflacion_esperada = Fraction(inflacion_esperada)
    alpha = Fraction(alpha)
    return inflacion_esperada - alpha * desempleo


# ============================================================
# MICROECONOMÍA
# ============================================================

def utilidad_cobb_douglas(x, y, alpha, beta):
    """
    U = x^α · y^β.

    α y β pueden ser fraccionarios.

    EXCEPCIÓN CANON: exponentes fraccionarios permitidos.
    """
    return x ** alpha * y ** beta


def costo_total(CF, CV, Q):
    """CT = CF + CV·Q."""
    return Fraction(CF) + Fraction(CV) * Fraction(Q)


def costo_medio(CT, Q):
    """CMe = CT / Q."""
    CT = Fraction(CT)
    Q = Fraction(Q)
    if Q == 0:
        raise ValueError("Q no puede ser cero")
    return CT / Q


def costo_marginal(CT1, CT2, Q1, Q2):
    """CMg = dCT / dQ."""
    CT1 = Fraction(CT1)
    CT2 = Fraction(CT2)
    Q1 = Fraction(Q1)
    Q2 = Fraction(Q2)
    if Q2 == Q1:
        raise ValueError("Q2 no puede ser igual a Q1")
    return (CT2 - CT1) / (Q2 - Q1)


def beneficio(IT, CT):
    """Beneficio = IT - CT."""
    return Fraction(IT) - Fraction(CT)


def punto_equilibrio_empresa(IT, CT):
    """Beneficio cero: IT = CT."""
    return Fraction(IT) - Fraction(CT)


# ============================================================
# MODELOS ECONÓMICOS
# ============================================================

def modelo_solow(k, s, delta, alpha, n, g):
    """
    Modelo de Solow: dk = s·k^α - (δ + n + g)·k.

    EXCEPCIÓN CANON: exponentes fraccionarios permitidos.
    """
    return s * k ** alpha - (delta + n + g) * k


def estado_estacionario(s, delta, alpha, n, g):
    """
    Estado estacionario: k* = (s / (δ + n + g))^(1/(1-α)).

    EXCEPCIÓN CANON: exponentes fraccionarios permitidos.
    """
    den = delta + n + g
    if den == 0:
        raise ValueError("δ + n + g no puede ser cero")
    exponente = 1 / (1 - alpha)
    return (s / den) ** exponente


def funcion_produccion_cobb_douglas(K, L, A, alpha):
    """
    Y = A · K^α · L^(1-α).

    EXCEPCIÓN CANON: exponentes fraccionarios permitidos.
    """
    return A * K ** alpha * L ** (1 - alpha)


def ecuacion_fisher(nominal, real, inflacion):
    """i = r + π."""
    return real + inflacion


def valor_presente_neto(flujos, tasa):
    """VPN = Σ CF_t / (1+r)^t."""
    return sum(cf / (1 + tasa) ** t for t, cf in enumerate(flujos))


def tasa_interna_retorno(flujos, tol=None, max_iter=1000):
    """
    TIR por Newton-Raphson.

    EXCEPCIÓN CANON: usa float para convergencia numérica.
    """
    if tol is None:
        tol = Fraction(1, 10**6)

    r = Fraction(1, 10)
    for _ in range(max_iter):
        vpn = valor_presente_neto(flujos, r)
        if abs(vpn) < tol:
            return r
        delta = Fraction(1, 10**6)
        vpn_d = (valor_presente_neto(flujos, r + delta) - vpn) / delta
        if vpn_d == 0:
            break
        r -= vpn / vpn_d
    return r


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "demanda_lineal", "oferta_lineal", "equilibrio_mercado",
    "elasticidad_precio",
    "excedente_consumidor", "excedente_productor",
    "pib", "deflactor_pib", "inflacion", "tasa_desempleo",
    "multiplicador_keynesiano", "curva_phillips",
    "utilidad_cobb_douglas", "costo_total", "costo_medio",
    "costo_marginal", "beneficio", "punto_equilibrio_empresa",
    "modelo_solow", "estado_estacionario",
    "funcion_produccion_cobb_douglas", "ecuacion_fisher",
    "valor_presente_neto", "tasa_interna_retorno",
]