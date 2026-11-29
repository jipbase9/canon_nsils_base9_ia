"""
Geometría Canónica ↔ Euclidiana — Motor Base 9.

REGLA GLOBAL:
    - El círculo canónico es 324°
    - El círculo euclidiano es 360°
    - Factor: 360/324 = 1.1111... = 10/9
    
    TODO ángulo canónico se convierte a euclidiano para dibujar.
    TODA etiqueta muestra el ángulo canónico.

Esta es la ÚNICA fuente de conversión.
Ninguna visualización debe hacer su propia conversión.
"""
from fractions import Fraction
import numpy as np


# ═══════════════════════════════════════════════════════════════════════
# CONSTANTES DE CONVERSIÓN
# ═══════════════════════════════════════════════════════════════════════

CIRCULO_CANONICO = 324.0
CIRCULO_EUCLIDIANO = 360.0

FACTOR_CANONICO_A_EUCLIDIANO = CIRCULO_EUCLIDIANO / CIRCULO_CANONICO  # = 10/9 ≈ 1.1111
FACTOR_EUCLIDIANO_A_CANONICO = CIRCULO_CANONICO / CIRCULO_EUCLIDIANO  # = 9/10 = 0.9


# ═══════════════════════════════════════════════════════════════════════
# CONVERSIONES BÁSICAS
# ═══════════════════════════════════════════════════════════════════════

def canonico_a_euclidiano(angulo_canonico):
    """
    Convierte un ángulo canónico a euclidiano.
    
    Args:
        angulo_canonico: Ángulo en grados canónicos
    
    Returns:
        Ángulo en grados euclidianos
    """
    return angulo_canonico * FACTOR_CANONICO_A_EUCLIDIANO


def euclidiano_a_canonico(angulo_euclidiano):
    """
    Convierte un ángulo euclidiano a canónico.
    
    Args:
        angulo_euclidiano: Ángulo en grados euclidianos
    
    Returns:
        Ángulo en grados canónicos
    """
    return angulo_euclidiano * FACTOR_EUCLIDIANO_A_CANONICO


# ═══════════════════════════════════════════════════════════════════════
# COORDENADAS POLARES → CARTESIANAS (CANÓNICAS)
# ═══════════════════════════════════════════════════════════════════════

def punto_canonico(radio, angulo_canonico):
    """
    Convierte (r, θ_canónico) a (x, y) euclidianos.
    
    Args:
        radio: Radio (puede ser Fraction)
        angulo_canonico: Ángulo en grados canónicos
    
    Returns:
        tuple: (x, y) en float
    """
    angulo_euclidiano = canonico_a_euclidiano(angulo_canonico)
    rad = np.radians(angulo_euclidiano)
    r = float(radio)
    return (r * np.cos(rad), r * np.sin(rad))


def puntos_circulo_canonico(n_puntos=200, radio=1.0):
    """
    Genera puntos de un círculo canónico completo.
    
    El círculo canónico es 324°, pero se dibuja como 360°.
    
    Args:
        n_puntos: Número de puntos
        radio: Radio del círculo
    
    Returns:
        tuple: (xs, ys) en listas de float
    """
    # Ángulos canónicos de 0° a 324°
    angulos_canonicos = np.linspace(0, CIRCULO_CANONICO, n_puntos)
    # Convertir a euclidianos (0° a 360°)
    angulos_euclidianos = angulos_canonicos * FACTOR_CANONICO_A_EUCLIDIANO
    rads = np.radians(angulos_euclidianos)
    xs = radio * np.cos(rads)
    ys = radio * np.sin(rads)
    return xs.tolist(), ys.tolist()


def puntos_reticula_canonica(n_angulos=12, radio=1.0):
    """
    Genera los n ángulos equiespaciados de una retícula canónica.
    
    Args:
        n_angulos: Número de ángulos
        radio: Radio de la retícula
    
    Returns:
        list: Lista de tuplas (x, y, angulo_canonico)
    """
    paso_canonico = CIRCULO_CANONICO / n_angulos  # 27° para n=12
    puntos = []
    
    for i in range(n_angulos):
        angulo_canonico = i * paso_canonico
        x, y = punto_canonico(radio, angulo_canonico)
        puntos.append((x, y, angulo_canonico))
    
    return puntos


# ═══════════════════════════════════════════════════════════════════════
# ESPIRAL CANÓNICA
# ═══════════════════════════════════════════════════════════════════════

def puntos_espiral_canonica(n_puntos=72, r0=1.0, phi=16/9):
    """
    Genera puntos de la espiral canónica.
    
    r(θ) = r₀ · φ^(θ/36)
    
    Args:
        n_puntos: Número de puntos
        r0: Radio inicial
        phi: Factor de crecimiento (default: 16/9)
    
    Returns:
        list: Lista de tuplas (x, y, r, theta_canonico)
    """
    puntos = []
    
    for i in range(n_puntos + 1):
        # Ángulo canónico de 0° a 324°
        theta_canonico = CIRCULO_CANONICO * i / n_puntos
        # Radio canónico
        r = r0 * (phi ** (theta_canonico / 36))
        # Coordenadas euclidianas
        x, y = punto_canonico(r, theta_canonico)
        puntos.append((x, y, r, theta_canonico))
    
    return puntos


# ═══════════════════════════════════════════════════════════════════════
# HELPERS
# ═══════════════════════════════════════════════════════════════════════

def etiqueta_canonica(angulo_canonico):
    """Formatea un ángulo canónico como etiqueta."""
    return f"{angulo_canonico:.0f}°"


def verificar_conversion():
    """Verifica que la conversión es correcta."""
    assert abs(canonico_a_euclidiano(324) - 360) < 1e-9
    assert abs(canonico_a_euclidiano(27) - 30) < 1e-9
    assert abs(canonico_a_euclidiano(36) - 40) < 1e-9
    assert abs(euclidiano_a_canonico(360) - 324) < 1e-9
    assert abs(euclidiano_a_canonico(30) - 27) < 1e-9
    return True


# ═══════════════════════════════════════════════════════════════════════
# EXPORTS
# ═══════════════════════════════════════════════════════════════════════

__all__ = [
    # Constantes
    "CIRCULO_CANONICO",
    "CIRCULO_EUCLIDIANO",
    "FACTOR_CANONICO_A_EUCLIDIANO",
    "FACTOR_EUCLIDIANO_A_CANONICO",
    # Conversiones
    "canonico_a_euclidiano",
    "euclidiano_a_canonico",
    # Coordenadas
    "punto_canonico",
    "puntos_circulo_canonico",
    "puntos_reticula_canonica",
    "puntos_espiral_canonica",
    # Helpers
    "etiqueta_canonica",
    "verificar_conversion",
]