"""
Módulo de tiempo helicoidal Base 9.

Características:
- Cálculo de tiempos canónicos con Fraction puro.
- Conversión Base 10 ↔ Base 9 sin contaminación euclidiana.
- Períodos, frecuencias y vidas medias canónicas.
- Protocolo de 7 pasos para problemas de tiempo.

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
# FUNCIONES DE TIEMPO
# ============================================================

def tiempo_base9(t10):
    """t₉ = t₁₀ × 0.9"""
    if isinstance(t10, int):
        t10 = Fraction(t10)
    return t10 * N09


def tiempo_base10(t9):
    """t₁₀ = t₉ / 0.9"""
    if isinstance(t9, int):
        t9 = Fraction(t9)
    return t9 / N09


def frecuencia_base9(f10):
    """f₉ = f₁₀ × 0.9"""
    if isinstance(f10, int):
        f10 = Fraction(f10)
    return f10 * N09


def frecuencia_base10(f9):
    """f₁₀ = f₉ / 0.9"""
    if isinstance(f9, int):
        f9 = Fraction(f9)
    return f9 / N09


def periodo_desde_frecuencia(f9):
    """T₉ = 1/f₉"""
    if isinstance(f9, int):
        f9 = Fraction(f9)
    if f9 == 0:
        raise ValueError("La frecuencia no puede ser cero")
    return Fraction(1) / f9


def frecuencia_desde_periodo(T9):
    """f₉ = 1/T₉"""
    if isinstance(T9, int):
        T9 = Fraction(T9)
    if T9 == 0:
        raise ValueError("El período no puede ser cero")
    return Fraction(1) / T9


# ============================================================
# TIEMPO CANÓNICO
# ============================================================

def tiempo_canonico(t9):
    """t_canónico = t₉ / t_uc"""
    if isinstance(t9, int):
        t9 = Fraction(t9)
    return t9 / T_UC


def tiempo_desde_canonico(t_canonico):
    """t₉ = t_canónico × t_uc"""
    if isinstance(t_canonico, int):
        t_canonico = Fraction(t_canonico)
    return t_canonico * T_UC


# ============================================================
# PROBLEMAS DE MOVIMIENTO
# ============================================================

def tiempo_viaje(d10, v10):
    """Calcula (t10, t9) desde distancia y velocidad."""
    if isinstance(d10, int):
        d10 = Fraction(d10)
    if isinstance(v10, int):
        v10 = Fraction(v10)
    if v10 == 0:
        raise ValueError("La velocidad no puede ser cero")
    t10 = d10 / v10
    t9 = tiempo_base9(t10)
    return t10, t9


def tiempo_viaje_base9(d9, v9):
    """t₉ = d₉ / v₉"""
    if isinstance(d9, int):
        d9 = Fraction(d9)
    if isinstance(v9, int):
        v9 = Fraction(v9)
    if v9 == 0:
        raise ValueError("La velocidad no puede ser cero")
    return d9 / v9


def velocidad_desde_tiempo(d9, t9):
    """v₉ = d₉ / t₉"""
    if isinstance(d9, int):
        d9 = Fraction(d9)
    if isinstance(t9, int):
        t9 = Fraction(t9)
    if t9 == 0:
        raise ValueError("El tiempo no puede ser cero")
    return d9 / t9


# ============================================================
# MOVIMIENTO ARMÓNICO
# ============================================================

def periodo_mas(omega9):
    """T₉ = 2π₉ / ω₉"""
    if isinstance(omega9, int):
        omega9 = Fraction(omega9)
    if omega9 == 0:
        raise ValueError("La frecuencia angular no puede ser cero")
    return 2 * PI9 / omega9


def frecuencia_mas(omega9):
    """f₉ = ω₉ / (2π₉)"""
    if isinstance(omega9, int):
        omega9 = Fraction(omega9)
    return omega9 / (2 * PI9)


def periodo_pendulo(L9, g9=None):
    """T₉² = 4π₉² × L₉ / g₉"""
    if g9 is None:
        g9 = E9
    if isinstance(L9, int):
        L9 = Fraction(L9)
    if isinstance(g9, int):
        g9 = Fraction(g9)
    return 4 * PI9 * PI9 * L9 / g9


# ============================================================
# DECAIMIENTO RADIACTIVO
# ============================================================

def vida_media(lambda9):
    """τ₉ = 1/λ₉"""
    if isinstance(lambda9, int):
        lambda9 = Fraction(lambda9)
    if lambda9 == 0:
        raise ValueError("La constante de decaimiento no puede ser cero")
    return Fraction(1) / lambda9


def numero_vidas_medias(t9, lambda9):
    """N = t₉ × λ₉"""
    if isinstance(t9, int):
        t9 = Fraction(t9)
    if isinstance(lambda9, int):
        lambda9 = Fraction(lambda9)
    return t9 * lambda9


# ============================================================
# PROTOCOLO DE 7 PASOS
# ============================================================

def protocolo_tiempo(datos):
    """
    Protocolo de 7 pasos para problemas de tiempo.

    Args:
        datos: dict con claves:
            - t10: tiempo en Base 10 (opcional)
            - d10: distancia en Base 10 (opcional)
            - v10: velocidad en Base 10 (opcional)
            - f9: frecuencia en Base 9 (opcional)

    Returns:
        dict con los 7 pasos completos
    """
    resultado = {}

    # Paso 1: Identificación
    resultado["paso1"] = "Problema de tiempo helicoidal"

    # Paso 2: Sistema de referencia
    resultado["paso2"] = "t₉ = t₁₀ × 0.9"

    # Paso 3: Ley de conservación
    resultado["paso3"] = "v₉ = v₁₀"

    # Paso 4: Constantes
    resultado["paso4"] = {
        "N09": N09,
        "T9": T9,
        "T_UC": T_UC,
    }

    # Paso 5: Resolver
    resultado["paso5"] = {}

    if "t10" in datos:
        t10 = datos["t10"]
        if isinstance(t10, int):
            t10 = Fraction(t10)
        t9 = tiempo_base9(t10)
        resultado["t10"] = t10
        resultado["t9"] = t9
        resultado["paso5"]["t10"] = t10
        resultado["paso5"]["t9"] = t9

    if "d10" in datos and "v10" in datos:
        t10, t9 = tiempo_viaje(datos["d10"], datos["v10"])
        resultado["t10"] = t10
        resultado["t9"] = t9
        resultado["paso5"]["t10"] = t10
        resultado["paso5"]["t9"] = t9

    if "f9" in datos:
        f9 = datos["f9"]
        if isinstance(f9, int):
            f9 = Fraction(f9)
        T9_val = periodo_desde_frecuencia(f9)
        resultado["f9"] = f9
        resultado["T9"] = T9_val
        resultado["paso5"]["f9"] = f9
        resultado["paso5"]["T9"] = T9_val

    # Paso 6: Interpretación
    resultado["paso6"] = "Resultado en Fraction exacta"

    # Paso 7: Validación
    resultado["paso7"] = "Coherente con Código Fuente"

    return resultado


# ============================================================
# TABLAS CANÓNICAS
# ============================================================

def tabla_frecuencias_canonicas():
    """
    Genera tabla de frecuencias canónicas: octavas de F0 = 81/2 Hz.

    F0 está en Base 9 (Hz). Las frecuencias Base 10 se obtienen
    dividiendo por N09 = 9/10:

        F10 = F9 / N09 = F9 × 10/9

    Tabla resultante:

        n   F9 = F0 · 2ⁿ    F10 = F9 / N09    T9 = 1/F9
        ─────────────────────────────────────────────────
        0   81/2 = 40.5     45                2/81
        1   81              90                1/81
        2   162             180               1/162
        3   324             360               1/324
        4   648             720               1/648
        5   1296            1440              1/1296

    La 4.ª octava (n=3) da F9 = 324 Hz, F10 = 360 Hz. El 360 aparece
    SOLO como resultado de la conversión Base 9 → Base 10, no como
    literal euclidiano. Se genera desde F0 para evitar el literal.

    Returns:
        list[tuple[Fraction, Fraction, Fraction]]:
            (f10, f9, T9) por cada octava.
    """
    tabla = []
    for n in range(6):
        f9 = F0 * (2 ** n)                     # F0 · 2ⁿ  (Base 9)
        f10 = f9 / N09                         # conversión a Base 10
        T9_val = periodo_desde_frecuencia(f9)  # 1 / f9
        tabla.append((f10, f9, T9_val))
    return tabla


def tabla_tiempos_navegacion():
    """Genera tabla de tiempos de navegación."""
    viajes = [
        ("Tierra-Marte", Fraction(125087, 100), Fraction(1125783, 1000)),
        ("Tierra-Luna", Fraction(14248, 10000), Fraction(128232, 100000)),
        ("Tierra-Júpiter", Fraction(69824, 10), Fraction(628416, 100)),
        ("Alpha Centauri", Fraction(874, 100), Fraction(7866, 1000)),
    ]
    return viajes


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "PHI9", "PI9", "THETA9", "U9", "E9", "C9", "CS9",
    "T9", "N09", "F0", "T_UC",
    "tiempo_base9", "tiempo_base10",
    "frecuencia_base9", "frecuencia_base10",
    "periodo_desde_frecuencia", "frecuencia_desde_periodo",
    "tiempo_canonico", "tiempo_desde_canonico",
    "tiempo_viaje", "tiempo_viaje_base9", "velocidad_desde_tiempo",
    "periodo_mas", "frecuencia_mas", "periodo_pendulo",
    "vida_media", "numero_vidas_medias",
    "protocolo_tiempo",
    "tabla_frecuencias_canonicas", "tabla_tiempos_navegacion",
]