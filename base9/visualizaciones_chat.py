"""
Visualizaciones canónicas para el Chat IA Base 9.

REGLA GLOBAL:
    TODAS las visualizaciones usan geometria_canonica para convertir
    ángulos canónicos (324° = círculo) a euclidianos (360° = círculo).

    No hay conversión local. Todo pasa por el módulo central.
"""
from fractions import Fraction
import numpy as np

from base9.constantes import PHI9, PI9, THETA9, U9, F0
from base9.geometria_canonica import (
    canonico_a_euclidiano,
    euclidiano_a_canonico,
    punto_canonico,
    puntos_circulo_canonico,
    puntos_reticula_canonica,
    puntos_espiral_canonica,
    CIRCULO_CANONICO,
    CIRCULO_EUCLIDIANO,
)


# ============================================================
# 1. ESPIRAL Φ₉
# ============================================================

def puntos_espiral_phi9(n_puntos=72, r0=None):
    """
    Genera puntos de la espiral Φ₉.
    
    Usa geometria_canonica para la conversión.
    """
    if r0 is None:
        r0_float = 1.0
    else:
        r0_float = float(r0)
    
    return puntos_espiral_canonica(
        n_puntos=n_puntos,
        r0=r0_float,
        phi=float(PHI9),
    )


# ============================================================
# 2. RETÍCULA CROMÁTICA
# ============================================================

def puntos_reticula_cromatica(n_angulos=12):
    """
    Genera los 12 ángulos cromáticos (27° canónicos cada uno).
    
    Usa geometria_canonica para la conversión.
    """
    return puntos_reticula_canonica(
        n_angulos=n_angulos,
        radio=1.0,
    )


# ============================================================
# 3. MATRIZ FRECUENCIAL
# ============================================================

def matriz_frecuencial_canonica():
    """Genera la matriz de 72 frecuencias."""
    A_n = [0, 4, 9, 14, 19, 24, 30, 36, 42, 49, 56, 64]
    
    matriz = []
    for m in range(6):
        for n in range(12):
            f = Fraction(9) * Fraction(72 + A_n[n], 16) * (Fraction(2) ** m)
            matriz.append((m, n, f, A_n[n]))
    
    return matriz


# ============================================================
# 4. CUADRATURA 9 ↔ 8
# ============================================================

def puntos_circulo_cuadratura(n_puntos=72):
    """Genera puntos del círculo de diámetro 9."""
    xs, ys = puntos_circulo_canonico(n_puntos=n_puntos, radio=9.0/2)
    return list(zip(xs, ys))


def puntos_cuadrado_cuadratura():
    """Genera los 4 vértices del cuadrado de lado 8."""
    lado = 8.0
    mitad = lado / 2
    return [
        (-mitad, -mitad),
        (mitad, -mitad),
        (mitad, mitad),
        (-mitad, mitad),
        (-mitad, -mitad),
    ]


# ============================================================
# 5. SISTEMA SOLAR CANÓNICO
# ============================================================

def puntos_sistema_solar(n_planetas=12):
    """
    Genera los puntos del sistema solar canónico.
    
    12 planetas a 36° canónicos cada uno (12 × 36° = 432° = 1.33 vueltas).
    """
    puntos = []
    paso_canonico = 36.0  # 36° canónicos por planeta
    
    for i in range(n_planetas):
        angulo_canonico = paso_canonico * i
        # Radio canónico
        r_frac = PHI9 ** i
        # Coordenadas euclidianas
        x, y = punto_canonico(r_frac, angulo_canonico)
        puntos.append((x, y, r_frac, angulo_canonico, i))
    
    return puntos


# ============================================================
# 6. TRISECCIÓN
# ============================================================

def puntos_triseccion(n_puntos=12):
    """
    Genera puntos para la trisección angular.
    
    Usa la retícula canónica (12 × 27° = 324°).
    """
    return puntos_reticula_canonica(n_angulos=n_puntos, radio=1.0)


# ============================================================
# HELPERS
# ============================================================

def _cos9(theta9):
    """cos₉ canónico (solo para cálculo interno)."""
    tabla = {
        Fraction(0): Fraction(1),
        Fraction(36): Fraction(8, 9),
        Fraction(72): Fraction(4, 9),
        Fraction(108): Fraction(-4, 9),
        Fraction(144): Fraction(-8, 9),
        Fraction(180): Fraction(-1),
        Fraction(216): Fraction(-8, 9),
        Fraction(252): Fraction(-4, 9),
        Fraction(288): Fraction(4, 9),
        Fraction(324): Fraction(1),
    }
    return tabla.get(Fraction(theta9) % THETA9, Fraction(0))


def _sin9(theta9):
    """sin₉ canónico (solo para cálculo interno)."""
    tabla = {
        Fraction(0): Fraction(0),
        Fraction(36): Fraction(4, 9),
        Fraction(72): Fraction(8, 9),
        Fraction(108): Fraction(8, 9),
        Fraction(144): Fraction(4, 9),
        Fraction(180): Fraction(0),
        Fraction(216): Fraction(-4, 9),
        Fraction(252): Fraction(-8, 9),
        Fraction(288): Fraction(-8, 9),
        Fraction(324): Fraction(0),
    }
    return tabla.get(Fraction(theta9) % THETA9, Fraction(0))


__all__ = [
    "puntos_espiral_phi9",
    "puntos_reticula_cromatica",
    "matriz_frecuencial_canonica",
    "puntos_circulo_cuadratura",
    "puntos_cuadrado_cuadratura",
    "puntos_sistema_solar",
    "puntos_triseccion",
]