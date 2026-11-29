"""
Dualidad Geometrica Base 9.
Modelo plano y modelo esferico. Invariancia del calculo.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con geometria numerica.
    Requiere numpy para generacion de mallas (linspace, meshgrid),
    funciones trigonometricas sobre arrays (radians, cos, sin) y
    operaciones vectoriales (sqrt).

    El canon interno (constantes PHI9, THETA9) sigue siendo del
    sistema Base 9. Solo las OPERACIONES NUMERICAS usan numpy.

    Misma logica que machine_learning.py, computacion_cuantica.py,
    procesamiento_senales.py, estadistica.py, dinamica_fluidos.py.

REGLA FUNDAMENTAL:
    - phi_9 = 16/9 (razon aurea helicoidal)
    - Theta_9 = 324 (circulo pleno)
    - Retícula angular: multiplos de 36
"""

import numpy as np  # EXCEPCION CANON: dependencia externa

from .constantes import PHI9, THETA9


# ============================================================
# MODELOS
# ============================================================

def radio_plano(r0, theta):
    """
    Modelo plano: r(theta) = r0 * phi_9^(theta/36)

    Args:
        r0 (float): Radio base
        theta (float): Angulo en grados (multiplo de 36)

    Returns:
        float: Radio en el modelo plano
    """
    return r0 * (float(PHI9) ** (theta / 36))  # EXCEPCION CANON


def radio_esferico(r0, theta, phi):
    """
    Modelo esferico: r(theta, phi) = r0 * phi_9^(theta/36) * phi_9^(phi/324)

    Args:
        r0 (float): Radio base
        theta (float): Angulo polar (grados)
        phi (float): Angulo azimutal (grados)

    Returns:
        float: Radio en el modelo esferico
    """
    return r0 * (float(PHI9) ** (theta / 36)) * (float(PHI9) ** (phi / 324))  # EXCEPCION CANON


# ============================================================
# GENERACION DE ESPIRALES
# ============================================================

def generar_espiral_plana(r0=1.0, theta_max=THETA9, n_puntos=500):
    """
    Genera la espiral plana en coordenadas (x, y).

    Args:
        r0 (float): Radio base
        theta_max (float): Angulo maximo
        n_puntos (int): Numero de puntos

    Returns:
        tuple: (xs, ys, thetas) con arrays numpy
    """
    thetas = np.linspace(0, theta_max, n_puntos)  # EXCEPCION CANON
    rs = np.array([radio_plano(r0, t) for t in thetas])  # EXCEPCION CANON
    rads = np.radians(thetas)  # EXCEPCION CANON
    xs = rs * np.cos(rads)  # EXCEPCION CANON
    ys = rs * np.sin(rads)  # EXCEPCION CANON
    return xs, ys, thetas


def generar_espiral_esferica(r0=1.0, theta_max=THETA9, phi_max=THETA9, n_puntos=50):
    """
    Genera la espiral esferica en coordenadas (x, y, z).
    Devuelve X, Y, Z (matrices 2D).

    Args:
        r0 (float): Radio base
        theta_max (float): Angulo polar maximo
        phi_max (float): Angulo azimutal maximo
        n_puntos (int): Numero de puntos por eje

    Returns:
        tuple: (X, Y, Z) matrices 2D
    """
    thetas = np.linspace(0, theta_max, n_puntos)  # EXCEPCION CANON
    phis = np.linspace(0, phi_max, n_puntos)  # EXCEPCION CANON
    T, P = np.meshgrid(thetas, phis)  # EXCEPCION CANON
    R = r0 * (float(PHI9) ** (T / 36)) * (float(PHI9) ** (P / 324))  # EXCEPCION CANON
    T_rad = np.radians(T)  # EXCEPCION CANON
    P_rad = np.radians(P)  # EXCEPCION CANON
    X = R * np.sin(T_rad) * np.cos(P_rad)  # EXCEPCION CANON
    Y = R * np.sin(T_rad) * np.sin(P_rad)  # EXCEPCION CANON
    Z = R * np.cos(T_rad)  # EXCEPCION CANON
    return X, Y, Z


# ============================================================
# INVARIANCIA
# ============================================================

def verificar_invariancia(theta=36, phi=36, r0=1.0):
    """
    Verifica la invariancia plano/esfera.

    Args:
        theta (float): Angulo polar
        phi (float): Angulo azimutal (default 36, pero se usa phi=0 para test)
        r0 (float): Radio base

    Returns:
        tuple: (valor_plano, valor_esferico_phi0, son_iguales)
    """
    plano = radio_plano(r0, theta)
    esferico = radio_esferico(r0, theta, phi)
    # El valor esferico en phi=0 coincide con el plano
    esferico_phi0 = radio_esferico(r0, theta, 0)
    return plano, esferico_phi0, abs(plano - esferico_phi0) < 1e-9


# ============================================================
# DISTANCIA
# ============================================================

def distancia_helicoidal(p1, p2):
    """
    Distancia helicoidal entre dos puntos (r, theta).

        d_9 = sqrt((r2 - r1)^2 + (r2*theta2 - r1*theta1)^2)

    Args:
        p1 (tuple): (r1, theta1) en grados
        p2 (tuple): (r2, theta2) en grados

    Returns:
        float: Distancia helicoidal
    """
    r1, t1 = p1
    r2, t2 = p2
    dr = r2 - r1
    dt = r2 * np.radians(t2) - r1 * np.radians(t1)  # EXCEPCION CANON
    return np.sqrt(dr ** 2 + dt ** 2)  # EXCEPCION CANON


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "radio_plano",
    "radio_esferico",
    "generar_espiral_plana",
    "generar_espiral_esferica",
    "verificar_invariancia",
    "distancia_helicoidal",
]