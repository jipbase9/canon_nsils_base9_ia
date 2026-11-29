"""
Robótica Helicoidal Base 9 — Módulo de Utilidades (Uso Variable).

Este módulo contiene las funciones de robótica que, por su
naturaleza numérica, NO pueden expresarse en Fraction puro:
requieren math, numpy o scipy.

Casos de uso:
- Interfaces gráficas (Streamlit) que necesitan floats.
- Cálculo de ángulos con funciones trigonométricas euclidianas.
- Álgebra lineal con numpy (solve, inv, etc.).
- Control óptimo con scipy (Riccati, LQR).
- Trayectorias continuas para visualización.

IMPORTANTE:
    Este módulo NO es canónico. Es una capa de compatibilidad
    para la UI. Si necesitas resultados canónicos exactos,
    usa `base9.robotica`.
"""

import math

from .constantes import PHI9, U9
from .robotica import (
    matriz_dh_helicoidal,
    matriz_inercia_2d,
    terminos_coriolis_2d,
    terminos_gravitacionales_2d,
)


# ============================================================
# CINEMÁTICA INVERSA (EUCLIDIANA)
# ============================================================

def cinematica_inversa_2d(x, y, L1, L2):
    """
    Cinemática inversa 2D de un robot planar de 2 eslabones.

    Devuelve los ángulos (θ₁, θ₂) en grados, o None si el punto
    está fuera del alcance.

    Usa trigonometría euclidiana (math.acos, math.atan2) porque
    el resultado se devuelve en grados continuos, no en la
    retícula discreta del canon.

    Args:
        x (float): Posición objetivo en x
        y (float): Posición objetivo en y
        L1 (float): Longitud del eslabón 1
        L2 (float): Longitud del eslabón 2

    Returns:
        tuple[float, float] | None: (θ₁, θ₂) en grados, o None
            si el punto está fuera del alcance.
    """
    x = float(x)
    y = float(y)
    L1 = float(L1)
    L2 = float(L2)

    if L1 <= 0 or L2 <= 0:
        raise ValueError("L1 y L2 deben ser positivos")

    r2 = x ** 2 + y ** 2
    r = math.sqrt(r2)

    # Verificar alcance
    if r > L1 + L2 or r < abs(L1 - L2):
        return None

    # Ley de cosenos para θ₂
    cos_t2 = (r2 - L1 ** 2 - L2 ** 2) / (2 * L1 * L2)
    # Clamp numérico para evitar errores por redondeo
    cos_t2 = max(-1.0, min(1.0, cos_t2))
    t2 = math.acos(cos_t2)

    # θ₁
    t1 = math.atan2(y, x) - math.atan2(
        L2 * math.sin(t2),
        L1 + L2 * cos_t2
    )

    return math.degrees(t1), math.degrees(t2)


# ============================================================
# DINÁMICA (ÁLGEBRA LINEAL CON NUMPY)
# ============================================================

def ecuacion_dinamica(M, C, G, tau):
    """
    Resuelve M·q̈ + C + G = τ para q̈ (aceleración articular).

    Args:
        M (list[list] | np.ndarray): Matriz de inercia 2×2
        C (list | np.ndarray): Términos de Coriolis
        G (list | np.ndarray): Términos gravitacionales
        tau (list | np.ndarray): Torques aplicados

    Returns:
        np.ndarray: Aceleraciones q̈
    """
    import numpy as np
    M = np.array(M, dtype=float)
    C = np.array(C, dtype=float)
    G = np.array(G, dtype=float)
    tau = np.array(tau, dtype=float)
    return np.linalg.solve(M, tau - C - G)


# ============================================================
# CONTROL LQR (SCIPY)
# ============================================================

def control_lqr(A, B, Q, R):
    """
    Control LQR: calcula la ganancia K resolviendo la
    ecuación algebraica de Riccati.

    Requiere scipy instalado.

    Args:
        A (np.ndarray): Matriz de estado
        B (np.ndarray): Matriz de entrada
        Q (np.ndarray): Matriz de costo de estado
        R (np.ndarray): Matriz de costo de control

    Returns:
        np.ndarray: Ganancia K del control óptimo

    Raises:
        ImportError: Si scipy no está instalado
    """
    try:
        from scipy.linalg import solve_continuous_are
    except ImportError as e:
        raise ImportError(
            "control_lqr requiere scipy. Instala con: pip install scipy"
        ) from e

    import numpy as np
    A = np.array(A, dtype=float)
    B = np.array(B, dtype=float)
    Q = np.array(Q, dtype=float)
    R = np.array(R, dtype=float)

    P = solve_continuous_are(A, B, Q, R)
    K = np.linalg.inv(R) @ B.T @ P
    return K


# ============================================================
# PLANIFICACIÓN (CONTINUA, PARA VISUALIZACIÓN)
# ============================================================

def trayectoria_espiral(r0=1.0, theta_max=324, n_pasos=None):
    """
    Trayectoria en espiral logarítmica helicoidal (continua).

    Devuelve dos arrays numpy: radios y ángulos (en grados).
    Es la versión "de visualización" de la trayectoria; usa
    floats para poder graficar con plotly/matplotlib.

        r(θ) = r0 · φ₉^(θ/36)

    Args:
        r0 (float): Radio base
        theta_max (float): Ángulo máximo en grados
        n_pasos (int): Número de puntos (default: 324)

    Returns:
        tuple[np.ndarray, np.ndarray]: (radios, ángulos en grados)
    """
    import numpy as np

    if n_pasos is None:
        n_pasos = 324

    r0 = float(r0)
    theta_max = float(theta_max)
    phi9_float = float(PHI9)

    thetas = np.linspace(0, theta_max, n_pasos)
    rs = r0 * (phi9_float ** (thetas / 36.0))

    return rs, thetas


def planificacion_trapezoidal(q0, qf, v_max, a_max, T=None):
    """
    Planificación trapezoidal de trayectoria.

    Calcula el tiempo total mínimo para ir de q0 a qf con
    velocidad y aceleración máximas. Si se especifica T, se
    devuelve T directamente.

    Args:
        q0 (float): Posición inicial
        qf (float): Posición final
        v_max (float): Velocidad máxima
        a_max (float): Aceleración máxima
        T (float, opcional): Tiempo total forzado

    Returns:
        float: Tiempo total de la trayectoria
    """
    q0 = float(q0)
    qf = float(qf)
    v_max = float(v_max)
    a_max = float(a_max)

    d = abs(qf - q0)
    if d == 0 or v_max <= 0 or a_max <= 0:
        return 0.0

    # Tiempo mínimo si alcanza v_max (perfil trapezoidal)
    t_acel = v_max / a_max
    d_acel = 0.5 * a_max * t_acel ** 2

    if 2 * d_acel >= d:
        # Perfil triangular (no alcanza v_max)
        t_acel = (d / a_max) ** 0.5
        T_min = 2 * t_acel
    else:
        # Perfil trapezoidal
        d_const = d - 2 * d_acel
        t_const = d_const / v_max
        T_min = 2 * t_acel + t_const

    return T if T is not None else T_min


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Cinemática inversa (euclidiana)
    "cinematica_inversa_2d",
    # Dinámica (numpy)
    "ecuacion_dinamica",
    # Control (scipy)
    "control_lqr",
    # Planificación (continua)
    "trayectoria_espiral",
    "planificacion_trapezoidal",
]