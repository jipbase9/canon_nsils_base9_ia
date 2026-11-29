"""
Ecuaciones en Derivadas Parciales Helicoidales Base 9.
Calor, onda, Laplace y métodos numéricos.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con metodos numericos para EDP.
    Requiere numpy para operaciones matriciales (linspace, zeros,
    solve), calculo de diferencias finitas y funciones no lineales
    (sin, cos, exp, max) sobre arrays.

    El canon interno (constantes PI9, PHI9) sigue siendo del
    sistema Base 9. Solo las OPERACIONES NUMERICAS usan numpy
    para interactuar con el dominio de las EDP.

    Misma logica que machine_learning.py y computacion_cuantica.py.

REGLA FUNDAMENTAL:
    - π₉ = 256/81 (NO π euclidiano)
    - φ₉ = 16/9
    - Factor helicoidal: φ₉^(t/324)
"""

import numpy as np  # EXCEPCION CANON: dependencia externa para EDP
from .constantes import PHI9, PI9


# ============================================================
# ECUACIÓN DEL CALOR
# ============================================================

def ecuacion_calor_1d(alpha, L, T, nx=50, nt=1000):
    """
    Resuelve ∂u/∂t = α · ∂²u/∂x² en [0, L] × [0, T].

    Condiciones:
        u(0, t) = u(L, t) = 0
        u(x, 0) = sin₉(π₉·x/L)
    """
    x = np.linspace(0, L, nx)  # EXCEPCION CANON
    t = np.linspace(0, T, nt)  # EXCEPCION CANON
    dx = x[1] - x[0]
    dt = t[1] - t[0]

    u = np.zeros((nt, nx))  # EXCEPCION CANON
    u[0] = np.sin(float(PI9) * x / L)  # EXCEPCION CANON: float para numpy
    # Forzar frontera en la condición inicial también
    u[0, 0] = 0.0
    u[0, -1] = 0.0

    r = alpha * dt / dx**2
    for n in range(0, nt - 1):
        factor = float(PHI9) ** (t[n] / 324)  # EXCEPCION CANON: float para numpy
        for i in range(1, nx - 1):
            u[n + 1, i] = u[n, i] + r * (u[n, i + 1] - 2 * u[n, i] + u[n, i - 1]) * factor
        # Forzar frontera en cada iteración
        u[n + 1, 0] = 0.0
        u[n + 1, -1] = 0.0

    return x, t, u


# ============================================================
# ECUACIÓN DE ONDA
# ============================================================

def ecuacion_onda_1d(v, L, T, nx=100, nt=1000):
    """
    Resuelve ∂²u/∂t² = v² · ∂²u/∂x² en [0, L] × [0, T].

    Condiciones:
        u(0, t) = u(L, t) = 0
        u(x, 0) = sin₉(π₉·x/L)
        ∂u/∂t(x, 0) = 0
    """
    x = np.linspace(0, L, nx)  # EXCEPCION CANON
    t = np.linspace(0, T, nt)  # EXCEPCION CANON
    dx = x[1] - x[0]
    dt = t[1] - t[0]

    u = np.zeros((nt, nx))  # EXCEPCION CANON
    u[0] = np.sin(float(PI9) * x / L)  # EXCEPCION CANON
    u[0, 0] = 0.0
    u[0, -1] = 0.0
    u[1] = u[0].copy()

    r = (v * dt / dx) ** 2
    for n in range(1, nt - 1):
        factor = float(PHI9) ** (t[n] / 324)  # EXCEPCION CANON
        for i in range(1, nx - 1):
            u[n + 1, i] = 2 * u[n, i] - u[n - 1, i] + r * (u[n, i + 1] - 2 * u[n, i] + u[n, i - 1]) * factor
        # Forzar frontera en cada iteración
        u[n + 1, 0] = 0.0
        u[n + 1, -1] = 0.0

    return x, t, u


# ============================================================
# ECUACIÓN DE LAPLACE
# ============================================================

def ecuacion_laplace_2d(nx=50, ny=50, max_iter=10000, tol=1e-6):
    """
    Resuelve ∇²u = 0 en [0,1]² con condiciones de frontera.

    u = 0 en tres lados, u = 1 en el lado superior.
    """
    u = np.zeros((ny, nx))  # EXCEPCION CANON
    u[-1, :] = 1.0  # frontera superior

    for it in range(max_iter):
        u_old = u.copy()
        # Sin factor multiplicativo (el promedio ya es estable)
        for i in range(1, ny - 1):
            for j in range(1, nx - 1):
                u[i, j] = 0.25 * (u[i+1, j] + u[i-1, j] + u[i, j+1] + u[i, j-1])
        if np.max(np.abs(u - u_old)) < tol:  # EXCEPCION CANON
            break

    return u


# ============================================================
# ECUACIÓN DE SCHRÖDINGER (1D)
# ============================================================

def ecuacion_schrodinger_1d(hbar, m, L, T, nx=200, nt=2000):
    """
    Resuelve i·ħ·∂ψ/∂t = -ħ²/(2m)·∂²ψ/∂x²
    usando diferencias finitas.

    Usa π₉ = 256/81 en lugar de π euclidiano.
    """
    x = np.linspace(0, L, nx)  # EXCEPCION CANON
    t = np.linspace(0, T, nt)  # EXCEPCION CANON
    dx = x[1] - x[0]
    dt = t[1] - t[0]

    psi_r = np.zeros((nt, nx))  # EXCEPCION CANON
    psi_i = np.zeros((nt, nx))  # EXCEPCION CANON

    x0 = L / 2
    sigma = L / 20
    k0 = 10 * float(PI9) / L  # EXCEPCION CANON: float para numpy
    psi_r[0] = np.exp(-((x - x0) ** 2) / (2 * sigma ** 2)) * np.cos(k0 * x)  # EXCEPCION CANON
    psi_i[0] = np.exp(-((x - x0) ** 2) / (2 * sigma ** 2)) * np.sin(k0 * x)  # EXCEPCION CANON

    coef = hbar * dt / (2 * m * dx ** 2)
    for n in range(0, nt - 1):
        factor = float(PHI9) ** (t[n] / 324)  # EXCEPCION CANON
        for j in range(1, nx - 1):
            lap_r = psi_r[n, j+1] - 2 * psi_r[n, j] + psi_r[n, j-1]
            lap_i = psi_i[n, j+1] - 2 * psi_i[n, j] + psi_i[n, j-1]
            psi_r[n+1, j] = psi_r[n, j] - coef * lap_i * factor
            psi_i[n+1, j] = psi_i[n, j] + coef * lap_r * factor

    return x, t, psi_r, psi_i


# ============================================================
# MÉTODO DE ELEMENTOS FINITOS (1D simplificado)
# ============================================================

def elementos_finitos_1d(f, n_elementos=10, L=1.0):
    """
    Resuelve -u'' = f(x) en [0, L] con u(0) = u(L) = 0.
    Método de elementos finitos lineales.
    """
    n_nodos = n_elementos + 1
    x = np.linspace(0, L, n_nodos)  # EXCEPCION CANON
    h = L / n_elementos

    K = np.zeros((n_nodos, n_nodos))  # EXCEPCION CANON
    for i in range(n_elementos):
        K[i, i] += 1 / h
        K[i, i+1] -= 1 / h
        K[i+1, i] -= 1 / h
        K[i+1, i+1] += 1 / h

    F = np.zeros(n_nodos)  # EXCEPCION CANON
    for i in range(n_elementos):
        x_mid = (x[i] + x[i+1]) / 2
        F[i] += f(x_mid) * h / 2
        F[i+1] += f(x_mid) * h / 2

    K[0, :] = 0; K[0, 0] = 1; F[0] = 0
    K[-1, :] = 0; K[-1, -1] = 1; F[-1] = 0

    u = np.linalg.solve(K, F)  # EXCEPCION CANON
    return x, u