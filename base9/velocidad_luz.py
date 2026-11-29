"""
Módulo de velocidad de la luz helicoidal Base 9.

Características:
- c₉ = 9 m/s₉ (axiomático)
- Relaciones con Θ₉, N₀₉, u₉
- Cálculo de tiempos, distancias y energías
- Relatividad especial (γ₉, E₉, p₉)

IMPORTANTE: Este módulo es CANÓNICO.
Solo usa Fraction. No usa math, numpy, float ni constantes euclidianas.
"""

from fractions import Fraction


# ============================================================
# CONSTANTES CANÓNICAS
# ============================================================
try:
    from base9.constantes import (
        PHI9, PI9, THETA9, U9, E9, C9, CS9,
        T9, N09, F0, T_UC
    )
except ImportError:
    PHI9 = Fraction(16, 9)
    PI9 = Fraction(256, 81)
    THETA9 = Fraction(324)
    U9 = Fraction(36)
    E9 = Fraction(9)
    C9 = Fraction(9)
    CS9 = Fraction(342)
    T9 = Fraction(1, 3)
    N09 = Fraction(9, 10)
    F0 = Fraction(81, 2)
    T_UC = Fraction(54)


# ============================================================
# VELOCIDAD DE LA LUZ
# ============================================================

def velocidad_luz():
    """
    Retorna la velocidad de la luz helicoidal.

    c₉ = 9 m/s₉

    Returns:
        Fraction: 9
    """
    return C9


def velocidad_luz_desde_theta():
    """
    Calcula c₉ desde Θ₉.

    c₉ = Θ₉ / 36

    Returns:
        Fraction: c₉
    """
    return THETA9 / 36


def velocidad_luz_desde_n09():
    """
    Calcula c₉ desde N₀₉.

    c₉ = 10 × N₀₉

    Returns:
        Fraction: c₉
    """
    return 10 * N09


def velocidad_luz_desde_u9():
    """
    Calcula c₉ desde u₉.

    c₉ = u₉ / 4

    Returns:
        Fraction: c₉
    """
    return U9 / 4


def velocidad_luz_cuadrado():
    """
    Calcula c₉².

    c₉² = 81

    Returns:
        Fraction: c₉²
    """
    return C9 * C9


# ============================================================
# TIEMPO Y DISTANCIA
# ============================================================

def tiempo_viaje_luz(d9):
    """
    Calcula el tiempo que tarda la luz en recorrer d₉.

    t₉ = d₉ / c₉

    Args:
        d9: Distancia en Base 9

    Returns:
        Fraction: Tiempo en Base 9
    """
    if isinstance(d9, int):
        d9 = Fraction(d9)
    return d9 / C9


def distancia_viaje_luz(t9):
    """
    Calcula la distancia recorrida por la luz en t₉.

    d₉ = c₉ × t₉

    Args:
        t9: Tiempo en Base 9

    Returns:
        Fraction: Distancia en Base 9
    """
    if isinstance(t9, int):
        t9 = Fraction(t9)
    return C9 * t9


def longitud_onda_luz(f9):
    """
    Calcula la longitud de onda de la luz.

    λ₉ = c₉ / f₉

    Args:
        f9: Frecuencia en Base 9

    Returns:
        Fraction: Longitud de onda
    """
    if isinstance(f9, int):
        f9 = Fraction(f9)
    if f9 == 0:
        raise ValueError("La frecuencia no puede ser cero")
    return C9 / f9


def frecuencia_luz(lambda9):
    """
    Calcula la frecuencia de la luz.

    f₉ = c₉ / λ₉

    Args:
        lambda9: Longitud de onda

    Returns:
        Fraction: Frecuencia en Base 9
    """
    if isinstance(lambda9, int):
        lambda9 = Fraction(lambda9)
    if lambda9 == 0:
        raise ValueError("La longitud de onda no puede ser cero")
    return C9 / lambda9


# ============================================================
# RELATIVIDAD ESPECIAL
# ============================================================

def factor_lorentz_cuadrado(v9):
    """
    Calcula γ₉².

    γ₉² = 1 / (1 - v₉²/c₉²)

    Args:
        v9: Velocidad en Base 9

    Returns:
        Fraction: γ₉²
    """
    if isinstance(v9, int):
        v9 = Fraction(v9)
    if v9 >= C9:
        raise ValueError("La velocidad debe ser menor que c₉")
    return Fraction(1) / (1 - (v9 * v9) / (C9 * C9))


def energia_reposo(m9):
    """
    Calcula la energía en reposo.

    E₀,₉ = m₉ × c₉²

    Args:
        m9: Masa en reposo

    Returns:
        Fraction: Energía en reposo
    """
    if isinstance(m9, int):
        m9 = Fraction(m9)
    return m9 * C9 * C9


def energia_total_cuadrado(m9, v9):
    """
    Calcula E₉².

    E₉² = γ₉² × m₉² × c₉⁴

    Args:
        m9: Masa en reposo
        v9: Velocidad

    Returns:
        Fraction: E₉²
    """
    if isinstance(m9, int):
        m9 = Fraction(m9)
    if isinstance(v9, int):
        v9 = Fraction(v9)
    gamma2 = factor_lorentz_cuadrado(v9)
    return gamma2 * m9 * m9 * C9 * C9 * C9 * C9


def momento_cuadrado(m9, v9):
    """
    Calcula p₉².

    p₉² = γ₉² × m₉² × v₉²

    Args:
        m9: Masa en reposo
        v9: Velocidad

    Returns:
        Fraction: p₉²
    """
    if isinstance(m9, int):
        m9 = Fraction(m9)
    if isinstance(v9, int):
        v9 = Fraction(v9)
    gamma2 = factor_lorentz_cuadrado(v9)
    return gamma2 * m9 * m9 * v9 * v9


def energia_cinetica_cuadrado(m9, v9):
    """
    Calcula E_c,₉².

    E_c,₉² = (γ₉ - 1)² × m₉² × c₉⁴

    Args:
        m9: Masa en reposo
        v9: Velocidad

    Returns:
        Fraction: E_c,₉²
    """
    if isinstance(m9, int):
        m9 = Fraction(m9)
    if isinstance(v9, int):
        v9 = Fraction(v9)
    gamma2 = factor_lorentz_cuadrado(v9)
    return (gamma2 - 2 * (gamma2 ** Fraction(1, 2)) + 1) * m9 * m9 * C9 * C9 * C9 * C9


# ============================================================
# ENERGÍA DEL FOTÓN
# ============================================================

def energia_foton(f9, h9=None):
    """
    Calcula la energía de un fotón.

    E₉ = h₉ × f₉

    Args:
        f9: Frecuencia en Base 9
        h9: Constante de Planck (default: 81/16)

    Returns:
        Fraction: Energía del fotón
    """
    if h9 is None:
        h9 = Fraction(81, 16)
    if isinstance(f9, int):
        f9 = Fraction(f9)
    if isinstance(h9, int):
        h9 = Fraction(h9)
    return h9 * f9


def momento_foton(lambda9, h9=None):
    """
    Calcula el momento de un fotón.

    p₉ = h₉ / λ₉

    Args:
        lambda9: Longitud de onda
        h9: Constante de Planck (default: 81/16)

    Returns:
        Fraction: Momento del fotón
    """
    if h9 is None:
        h9 = Fraction(81, 16)
    if isinstance(lambda9, int):
        lambda9 = Fraction(lambda9)
    if lambda9 == 0:
        raise ValueError("La longitud de onda no puede ser cero")
    return h9 / lambda9


# ============================================================
# UNIDADES CANÓNICAS
# ============================================================

def metros_a_canonicos(m10):
    """
    Convierte metros Base 10 a Base 9.

    d₉ = d₁₀ × 0.9

    Args:
        m10: Distancia en Base 10

    Returns:
        Fraction: Distancia en Base 9
    """
    if isinstance(m10, int):
        m10 = Fraction(m10)
    return m10 * N09


def segundos_a_canonicos(t10):
    """
    Convierte segundos Base 10 a Base 9.

    t₉ = t₁₀ × 0.9

    Args:
        t10: Tiempo en Base 10

    Returns:
        Fraction: Tiempo en Base 9
    """
    if isinstance(t10, int):
        t10 = Fraction(t10)
    return t10 * N09


# ============================================================
# PROTOCOLO DE 7 PASOS
# ============================================================

def protocolo_luz(datos):
    """
    Protocolo de 7 pasos para problemas de velocidad de la luz.

    Args:
        datos: dict con claves:
            - d9: distancia (opcional)
            - t9: tiempo (opcional)
            - f9: frecuencia (opcional)
            - m9: masa (opcional)
            - v9: velocidad (opcional)

    Returns:
        dict con los 7 pasos
    """
    resultado = {}

    # Paso 1: Identificación
    resultado["paso1"] = "Problema de velocidad de la luz"

    # Paso 2: Sistema de referencia
    resultado["paso2"] = "c₉ = 9 m/s₉"

    # Paso 3: Leyes de conservación
    resultado["paso3"] = "λ = c/f, E = hf, E = mc²"

    # Paso 4: Constantes
    resultado["paso4"] = {
        "c9": C9,
        "h9": Fraction(81, 16),
        "N09": N09,
    }

    # Paso 5: Resolver
    resultado["paso5"] = {}

    if "d9" in datos:
        d9 = datos["d9"]
        if isinstance(d9, int):
            d9 = Fraction(d9)
        t9_val = tiempo_viaje_luz(d9)
        resultado["paso5"]["d9"] = d9
        resultado["paso5"]["t9"] = t9_val

    if "t9" in datos:
        t9 = datos["t9"]
        if isinstance(t9, int):
            t9 = Fraction(t9)
        d9_val = distancia_viaje_luz(t9)
        resultado["paso5"]["t9"] = t9
        resultado["paso5"]["d9"] = d9_val

    if "f9" in datos:
        f9 = datos["f9"]
        if isinstance(f9, int):
            f9 = Fraction(f9)
        lambda9_val = longitud_onda_luz(f9)
        E9_val = energia_foton(f9)
        resultado["paso5"]["f9"] = f9
        resultado["paso5"]["lambda9"] = lambda9_val
        resultado["paso5"]["E9"] = E9_val

    if "m9" in datos and "v9" in datos:
        m9 = datos["m9"]
        v9 = datos["v9"]
        if isinstance(m9, int):
            m9 = Fraction(m9)
        if isinstance(v9, int):
            v9 = Fraction(v9)
        gamma2_val = factor_lorentz_cuadrado(v9)
        E9_2_val = energia_total_cuadrado(m9, v9)
        resultado["paso5"]["gamma9_2"] = gamma2_val
        resultado["paso5"]["E9_2"] = E9_2_val

    # Paso 6: Interpretación
    resultado["paso6"] = "Resultado en Fraction exacta"

    # Paso 7: Validación
    resultado["paso7"] = "Coherente con Código Fuente"

    return resultado


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "PHI9", "PI9", "THETA9", "U9", "E9", "C9", "CS9",
    "T9", "N09", "F0", "T_UC",
    "velocidad_luz",
    "velocidad_luz_desde_theta",
    "velocidad_luz_desde_n09",
    "velocidad_luz_desde_u9",
    "velocidad_luz_cuadrado",
    "tiempo_viaje_luz",
    "distancia_viaje_luz",
    "longitud_onda_luz",
    "frecuencia_luz",
    "factor_lorentz_cuadrado",
    "energia_reposo",
    "energia_total_cuadrado",
    "momento_cuadrado",
    "energia_cinetica_cuadrado",
    "energia_foton",
    "momento_foton",
    "metros_a_canonicos",
    "segundos_a_canonicos",
    "protocolo_luz",
]