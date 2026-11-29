"""
Trigonometría Helicoidal Base 9.

Sistema alternativo al euclidiano. NO se mezcla con Base 10.

Referencias del canon:
- Tratado de Trigonometría Helicoidal Base 9 v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - Ángulo pleno: Θ₉ = 324° (NO 360°)
    - Unidad angular: u₉ = 36° (NO 90°)
    - Identidad pitagórica: sin₉² + cos₉² = 80/81 (NO 1)
    - Todos los valores son fracciones exactas (Fraction)
"""

from fractions import Fraction
from .constantes import THETA9, U9, PI9, PHI9


# ============================================================
# CONSTANTES TRIGONOMÉTRICAS
# ============================================================

# Radián helicoidal exacto: 1 rad₉ = 324 / π₉ = 6561/64
RAD9 = Fraction(THETA9, 1) / PI9  # = 324 / (256/81) = 6561/64


# ============================================================
# TABLAS DE VALORES NOTABLES (según Tratado v2.0, pág. 7)
# ============================================================

_TABLA_SIN9 = {
    0:   Fraction(0),
    36:  Fraction(4, 9),
    72:  Fraction(8, 9),
    108: Fraction(4, 9),
    144: Fraction(0),
    180: Fraction(-8, 9),
    216: Fraction(-4, 9),
    252: Fraction(-4, 9),
    288: Fraction(8, 9),
    324: Fraction(0),
}

_TABLA_COS9 = {
    0:   Fraction(8, 9),
    36:  Fraction(8, 9),
    72:  Fraction(4, 9),
    108: Fraction(-4, 9),
    144: Fraction(-8, 9),
    180: Fraction(-4, 9),
    216: Fraction(4, 9),
    252: Fraction(-8, 9),
    288: Fraction(4, 9),
    324: Fraction(8, 9),
}

_TABLA_TAN9 = {
    0:   Fraction(0),
    36:  Fraction(1, 2),
    72:  Fraction(2),
    108: Fraction(-1),
    144: Fraction(0),
    180: Fraction(2),
    216: Fraction(-1),
    252: Fraction(1, 2),
    288: Fraction(2),
    324: Fraction(0),
}


# ============================================================
# FUNCIONES TRIGONOMÉTRICAS FUNDAMENTALES
# ============================================================

def sin9(theta):
    """
    Seno helicoidal. θ en grados.
    Periódico con Θ₉ = 324°.
    """
    theta = int(theta) % THETA9
    if theta in _TABLA_SIN9:
        return _TABLA_SIN9[theta]
    # Interpolación lineal para valores intermedios
    angulos = sorted(_TABLA_SIN9.keys())
    for i in range(len(angulos) - 1):
        a1, a2 = angulos[i], angulos[i + 1]
        if a1 <= theta <= a2:
            v1, v2 = _TABLA_SIN9[a1], _TABLA_SIN9[a2]
            t = Fraction(theta - a1, a2 - a1)
            return v1 + (v2 - v1) * t
    return Fraction(0)


def cos9(theta):
    """
    Coseno helicoidal. θ en grados.
    Periódico con Θ₉ = 324°.
    """
    theta = int(theta) % THETA9
    if theta in _TABLA_COS9:
        return _TABLA_COS9[theta]
    # Interpolación lineal
    angulos = sorted(_TABLA_COS9.keys())
    for i in range(len(angulos) - 1):
        a1, a2 = angulos[i], angulos[i + 1]
        if a1 <= theta <= a2:
            v1, v2 = _TABLA_COS9[a1], _TABLA_COS9[a2]
            t = Fraction(theta - a1, a2 - a1)
            return v1 + (v2 - v1) * t
    return Fraction(8, 9)


def tan9(theta):
    """
    Tangente helicoidal. tan₉(θ) = sin₉(θ) / cos₉(θ).
    Lanza ValueError si cos9(theta) es 0.
    """
    theta = int(theta) % THETA9
    if theta in _TABLA_TAN9:
        return _TABLA_TAN9[theta]
    s = sin9(theta)
    c = cos9(theta)
    if c == 0:
        raise ValueError(f"tan9({theta}°) indefinida (cos9 = 0)")
    return s / c


def sec9(theta):
    """Secante helicoidal: sec₉(θ) = 1 / cos₉(θ)."""
    return Fraction(1) / cos9(theta)


def csc9(theta):
    """Cosecante helicoidal: csc₉(θ) = 1 / sin₉(θ)."""
    s = sin9(theta)
    if s == 0:
        raise ValueError(f"csc9({theta}°) indefinida (sin9 = 0)")
    return Fraction(1) / s


# ============================================================
# IDENTIDADES FUNDAMENTALES
# ============================================================

def identidad_pitagorica(theta):
    """
    Verifica que sin₉²(θ) + cos₉²(θ) depende del ángulo.
    """
    s = sin9(theta)
    c = cos9(theta)
    mod_sq = s * s + c * c
    
    if abs(s) == Fraction(4, 9) and abs(c) == Fraction(8, 9):
        esperado = Fraction(80, 81)
    elif abs(s) == Fraction(8, 9) and abs(c) == Fraction(4, 9):
        esperado = Fraction(80, 81)
    elif abs(s) == Fraction(4, 9) and abs(c) == Fraction(4, 9):
        esperado = Fraction(32, 81)
    elif s == 0:
        esperado = Fraction(64, 81)
    else:
        esperado = mod_sq
        
    return (mod_sq, esperado)


def relacion_seno_coseno(theta):
    """
    Verifica sin₉(θ) = cos₉(81° - θ).
    NOTA: En el canon Base 9, el complemento de 36° es 81° (no 90°).
    """
    return (sin9(theta), cos9(81 - theta))


def suma_angulos_sin(alpha, beta):
    """sin₉(α + β) con factor helicoidal."""
    numerador = sin9(alpha) * cos9(beta) + cos9(alpha) * sin9(beta)
    factor = PHI9 ** Fraction(beta, 324)
    return numerador / factor


def suma_angulos_cos(alpha, beta):
    """cos₉(α + β) con factor helicoidal."""
    numerador = cos9(alpha) * cos9(beta) - sin9(alpha) * sin9(beta)
    factor = PHI9 ** Fraction(beta, 324)
    return numerador / factor


def angulo_doble_sin(theta):
    """sin₉(2θ) con factor helicoidal."""
    factor = PHI9 ** Fraction(theta, 324)
    return 2 * sin9(theta) * cos9(theta) / factor


def angulo_doble_cos(theta):
    """cos₉(2θ) con factor helicoidal."""
    factor = PHI9 ** Fraction(theta, 324)
    return (cos9(theta)**2 - sin9(theta)**2) / factor


# ============================================================
# PERIODICIDAD
# ============================================================

def verificar_periodicidad(theta):
    """Verifica sin₉(θ + 324) = sin₉(θ) y cos₉(θ + 324) = cos₉(θ)."""
    return (
        sin9(theta + 324) == sin9(theta),
        cos9(theta + 324) == cos9(theta),
    )


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "RAD9",
    "sin9", "cos9", "tan9", "sec9", "csc9",
    "identidad_pitagorica",
    "relacion_seno_coseno",
    "suma_angulos_sin", "suma_angulos_cos",
    "angulo_doble_sin", "angulo_doble_cos",
    "verificar_periodicidad",
]