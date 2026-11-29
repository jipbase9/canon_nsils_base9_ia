"""
Dinamica de Fluidos Helicoidal Base 9.
Ecuaciones de Navier-Stokes, Bernoulli, Reynolds y ondas.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con dinamica de fluidos numerica.
    Requiere numpy para operaciones vectoriales (sqrt, log, arctan2)
    sobre arrays.

    El canon interno (constantes PHI9, PI9, CS9) sigue siendo del
    sistema Base 9. Solo las OPERACIONES NUMERICAS usan numpy.

    Misma logica que machine_learning.py, computacion_cuantica.py,
    procesamiento_senales.py, estadistica.py.

REGLA FUNDAMENTAL:
    - phi_9 = 16/9
    - pi_9 = 256/81
    - c_s,9 = CS9 = 342 m/s_10 = 420_9 (velocidad del sonido)
"""

import numpy as np  # EXCEPCION CANON: dependencia externa

from .constantes import PHI9, CS9, PI9


# ============================================================
# PROPIEDADES DE FLUIDOS
# ============================================================

def numero_reynolds(rho, v, L, mu):
    """Numero de Reynolds: Re = rho * v * L / mu."""
    if mu == 0:
        raise ValueError("mu no puede ser cero")
    return rho * v * L / mu


def regimen_flujo(Re):
    """Determina el regimen de flujo."""
    if Re < 2300:
        return "laminar"
    elif Re < 4000:
        return "transicion"
    else:
        return "turbulento"


def numero_mach(v, c=None):
    """Numero de Mach: M = v / c."""
    if c is None:
        c = CS9
    return v / c


def regimen_mach(M):
    """Determina el regimen de Mach."""
    if M < 0.8:
        return "subsonico"
    elif M < 1.2:
        return "transonico"
    elif M < 5:
        return "supersonico"
    else:
        return "hipersonico"


# ============================================================
# ECUACION DE BERNOULLI
# ============================================================

def presion_bernoulli(P1, v1, h1, v2, h2, rho=1000, g=9.8):
    """
    Presion usando Bernoulli:
    P + (1/2)*rho*v^2 + rho*g*h = constante
    """
    factor = float(PHI9) ** (1 / 324)  # EXCEPCION CANON
    P2 = P1 + 0.5 * rho * (v1**2 - v2**2) + rho * g * (h1 - h2)
    return P2 * factor


def caudal(Q, A):
    """Caudal: Q = A * v."""
    return Q / A if A != 0 else 0


def ecuacion_continuidad(A1, v1, A2):
    """A1 * v1 = A2 * v2. Devuelve v2."""
    return A1 * v1 / A2 if A2 != 0 else 0


# ============================================================
# VISCOSIDAD
# ============================================================

def ley_poiseuille(delta_P, r, L, mu):
    """
    Caudal en un tubo (Poiseuille).
    Q = pi_9 * r^4 * dP / (8 * mu * L)
    """
    if mu == 0 or L == 0:
        raise ValueError("mu y L no pueden ser cero")
    return float(PI9) * r ** 4 * delta_P / (8 * mu * L)  # EXCEPCION CANON


def ley_stokes(r, v, mu):
    """
    Fuerza de arrastre de Stokes.
    F = 6 * pi_9 * mu * r * v
    """
    return 6 * float(PI9) * mu * r * v  # EXCEPCION CANON


def velocidad_terminal(r, rho_p, rho_f, mu, g=9.8):
    """
    Velocidad terminal de una esfera.
    v_t = 2 * r^2 * (rho_p - rho_f) * g / (9 * mu)
    """
    if mu == 0:
        raise ValueError("mu no puede ser cero")
    return 2 * r ** 2 * (rho_p - rho_f) * g / (9 * mu)


# ============================================================
# ONDAS EN FLUIDOS
# ============================================================

def velocidad_onda_gravedad(g, lambda_):
    """
    Velocidad de onda de gravedad en agua profunda.
    v = sqrt(g * lambda / 2 * pi_9)
    """
    return np.sqrt(g * lambda_ / (2 * float(PI9)))  # EXCEPCION CANON


def velocidad_onda_capilar(gamma, rho, lambda_):
    """
    Velocidad de onda capilar.
    v = sqrt(2 * pi_9 * gamma / (rho * lambda))
    """
    if rho == 0 or lambda_ == 0:
        raise ValueError("rho y lambda no pueden ser cero")
    return np.sqrt(2 * float(PI9) * gamma / (rho * lambda_))  # EXCEPCION CANON


def velocidad_sound_fluido(K, rho):
    """
    Velocidad del sonido en un fluido.
    c = sqrt(K / rho)
    """
    if rho == 0:
        raise ValueError("rho no puede ser cero")
    return np.sqrt(K / rho)  # EXCEPCION CANON


def velocidad_sonido_base9():
    """Velocidad del sonido helicoidal: CS9 = 342 m/s = 420_9."""
    return CS9


# ============================================================
# ECUACIONES DE NAVIER-STOKES (simplificado)
# ============================================================

def navier_stokes_1d(u, dx, dy, nu, dt):
    """
    Simulacion 1D simplificada de Navier-Stokes.
    du/dt + u * du/dx = -dP/dx + nu * d2u/dx2
    """
    n = len(u)
    u_new = u.copy()
    for i in range(1, n - 1):
        du_dx = (u[i+1] - u[i-1]) / (2 * dx)
        d2u_dx2 = (u[i+1] - 2*u[i] + u[i-1]) / dx**2
        factor = float(PHI9) ** (i / 324)  # EXCEPCION CANON
        u_new[i] = u[i] + dt * (-u[i] * du_dx + nu * d2u_dx2) * factor
    return u_new


def ecuacion_continuidad_fluido(rho, v, dx, dt):
    """
    d(rho)/dt + d(rho*v)/dx = 0
    """
    n = len(rho)
    rho_new = rho.copy()
    for i in range(1, n - 1):
        div = (rho[i+1] * v[i+1] - rho[i-1] * v[i-1]) / (2 * dx)
        rho_new[i] = rho[i] - dt * div
    return rho_new


# ============================================================
# FLUJO POTENCIAL
# ============================================================

def flujo_potencial_uniforme(U_inf, x, y):
    """
    Potencial de flujo uniforme: phi = U_inf * x
    """
    phi = U_inf * x
    psi = U_inf * y
    return phi, psi


def flujo_potencial_fuente(Q, x, y):
    """
    Potencial de una fuente: phi = (Q / 2*pi_9) * ln(r)
    """
    r = np.sqrt(x**2 + y**2)  # EXCEPCION CANON
    phi = Q / (2 * float(PI9)) * np.log(r)  # EXCEPCION CANON
    psi = Q / (2 * float(PI9)) * np.arctan2(y, x)  # EXCEPCION CANON
    return phi, psi


def flujo_potencial_vortice(Gamma, x, y):
    """
    Potencial de un vortice: phi = (Gamma / 2*pi_9) * theta
    """
    theta = np.arctan2(y, x)  # EXCEPCION CANON
    phi = Gamma / (2 * float(PI9)) * theta  # EXCEPCION CANON
    psi = -Gamma / (2 * float(PI9)) * np.log(np.sqrt(x**2 + y**2))  # EXCEPCION CANON
    return phi, psi


# ============================================================
# CAPA LIMITE
# ============================================================

def espesor_capa_limite(x, Re_x):
    """
    Espesor de capa limite (Blasius).
    delta ~ 5 * x / sqrt(Re_x)
    """
    if Re_x <= 0:
        raise ValueError("Re_x debe ser positivo")
    return 5 * x / np.sqrt(Re_x)  # EXCEPCION CANON


def coeficiente_friccion(Re):
    """
    Coeficiente de friccion (Blasius).
    Cf = 0.664 / sqrt(Re)
    """
    if Re <= 0:
        raise ValueError("Re debe ser positivo")
    return 0.664 / np.sqrt(Re)  # EXCEPCION CANON


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "numero_reynolds", "regimen_flujo", "numero_mach", "regimen_mach",
    "presion_bernoulli", "caudal", "ecuacion_continuidad",
    "ley_poiseuille", "ley_stokes", "velocidad_terminal",
    "velocidad_onda_gravedad", "velocidad_onda_capilar",
    "velocidad_sound_fluido", "velocidad_sonido_base9",
    "navier_stokes_1d", "ecuacion_continuidad_fluido",
    "flujo_potencial_uniforme", "flujo_potencial_fuente",
    "flujo_potencial_vortice",
    "espesor_capa_limite", "coeficiente_friccion",
]