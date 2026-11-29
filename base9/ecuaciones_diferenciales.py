"""
Ecuaciones Diferenciales Helicoidales Base 9.

Resolución de EDOs en la retícula discreta del sistema.

REGLA FUNDAMENTAL:
    - Retícula angular: múltiplos de u₉ = 36°
    - Paso discreto: Δθ = u₉ = 36°
    - Factor de CRECIMIENTO RADIAL: φ₉^(θ/36) = φ₉^k (k entero)
    - Factor de CORRECCIÓN ANGULAR: φ₉^(θ/324) (solo cuando θ/324 ∈ ℤ)
    - TODOS los valores son Fraction (fracciones exactas)
    - NO usa np.sin, np.cos, np.linspace
    - NO usa π euclidiano, 360°, ni floats

DIFERENCIA ENTRE LOS DOS FACTORES:
    - φ₉^(θ/36): usado en el crecimiento radial de la espiral
                 con θ = 36k, el exponente es k (entero)
                 siempre da Fraction

    - φ₉^(θ/324): usado en la corrección angular (dualidad esférica)
                  con θ = 324m, el exponente es m (entero)
                  solo da Fraction en θ = 0, 324, 648, ...

    En la retícula de 36°, el factor operativo es φ₉^(θ/36).
"""

from fractions import Fraction

from .constantes import PHI9, PSI9, DELTA9, T9, E9, U9, THETA9, PI9
from .trigonometria import sin9, cos9
from .oscilador_helicoidal import (
    oscilador_helicoidal,
    oscilador_radial,
    oscilador_radial_inverso,
    oscilador_angular,
    velocidad_radial,
    aceleracion_radial,
    momento_angular,
    energia_cinetica_helicoidal,
    energia_radial,
    energia_total_helicoidal,
    PASO_ANGULAR_9,
    N_PASOS_POR_CICLO,
)


# ============================================================
# CONSTANTES
# ============================================================

PASO_9 = U9           # Paso angular fundamental = 36°
H_9 = Fraction(U9)    # Paso discreto (en grados) = Fraction(36)


# ============================================================
# FACTORES HELICOIDALES (distinguiendo los dos tipos)
# ============================================================

def factor_radial(theta):
    """
    Factor de CRECIMIENTO RADIAL: φ₉^(θ/36).

    Usado en el crecimiento de la espiral.

    Args:
        theta: Ángulo en grados (debe ser múltiplo de 36)

    Returns:
        Fraction: φ₉^k con k = θ/36 (entero)

    Ejemplo:
        >>> factor_radial(0)    # Fraction(1)
        >>> factor_radial(36)   # Fraction(16, 9)
        >>> factor_radial(72)   # Fraction(256, 81)
    """
    theta = Fraction(theta)
    k = theta / PASO_9  # = θ/36
    if k.denominator != 1:
        raise ValueError(
            f"θ = {theta} no es múltiplo de u₉ = 36°. "
            f"El factor radial solo se define en la retícula."
        )
    return PHI9 ** int(k)


def factor_angular(theta):
    """
    Factor de CORRECCIÓN ANGULAR: φ₉^(θ/324).

    Usado en la corrección angular (dualidad esférica).
    Solo da Fraction cuando θ/324 es entero.

    Args:
        theta: Ángulo en grados (debe ser múltiplo de 324)

    Returns:
        Fraction: φ₉^m con m = θ/324 (entero)

    Ejemplo:
        >>> factor_angular(0)     # Fraction(1)
        >>> factor_angular(324)   # Fraction(16, 9)
        >>> factor_angular(648)   # Fraction(256, 81)
    """
    theta = Fraction(theta)
    m = theta / THETA9  # = θ/324
    if m.denominator != 1:
        raise ValueError(
            f"θ = {theta} no es múltiplo de Θ₉ = 324°. "
            f"El factor angular solo se define cuando θ/324 es entero."
        )
    return PHI9 ** int(m)


# ============================================================
# MÉTODO DE EULER HELICOIDAL (retícula discreta)
# ============================================================

def euler_helicoidal(f, y0, n_pasos):
    """
    Método de Euler para dy/dθ = f(θ, y) en la retícula discreta.

    El paso es Δθ = u₉ = 36° (no arbitrario).
    El factor de CRECIMIENTO RADIAL φ₉^(θ/36) modula el incremento.

    Args:
        f (callable): Función f(θ, y) → dy/dθ. Debe devolver Fraction.
        y0 (Fraction): Valor inicial.
        n_pasos (int): Número de pasos en la retícula.

    Returns:
        list[tuple]: [(θ_k, y_k)] con θ_k, y_k ∈ Fraction.
    """
    y0 = Fraction(y0)
    resultados = []
    y = y0
    h = H_9

    for k in range(n_pasos):
        theta = Fraction((k * PASO_9) % THETA9)
        resultados.append((theta, y))

        if k < n_pasos - 1:
            # Factor de crecimiento radial: φ₉^k
            factor = factor_radial(theta)
            # Derivada evaluada en (θ, y)
            dy_dθ = Fraction(f(theta, y))
            # Actualizar y
            y = y + h * dy_dθ * factor

    return resultados


# ============================================================
# MÉTODO DE RUNGE-KUTTA 4 HELICOIDAL (retícula discreta)
# ============================================================

def runge_kutta_4_helicoidal(f, y0, n_pasos):
    """
    Método de Runge-Kutta 4 para dy/dθ = f(θ, y) en la retícula discreta.

    El paso es Δθ = u₉ = 36°.
    El factor de CRECIMIENTO RADIAL φ₉^(θ/36) modula el resultado final.

    Args:
        f (callable): Función f(θ, y) → dy/dθ. Debe devolver Fraction.
        y0 (Fraction): Valor inicial.
        n_pasos (int): Número de pasos.

    Returns:
        list[tuple]: [(θ_k, y_k)] con θ_k, y_k ∈ Fraction.
    """
    y0 = Fraction(y0)
    resultados = []
    y = y0
    h = H_9

    for k in range(n_pasos):
        theta = Fraction((k * PASO_9) % THETA9)
        resultados.append((theta, y))

        if k < n_pasos - 1:
            # Factor de crecimiento radial
            factor = factor_radial(theta)

            # Evaluaciones de RK4 (todas en Fraction)
            k1 = Fraction(f(theta, y))
            k2 = Fraction(f(theta + h / 2, y + h * k1 / 2))
            k3 = Fraction(f(theta + h / 2, y + h * k2 / 2))
            k4 = Fraction(f(theta + h, y + h * k3))

            dy = (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4) * factor
            y = y + dy

    return resultados


# ============================================================
# OSCILADOR HELICOIDAL (solución exacta)
# ============================================================

def oscilador_helicoidal_edo(r0, n_pasos):
    """
    Solución exacta del oscilador helicoidal.

    Combina componente radial (expansión φ₉^θ) y angular (sin₉, cos₉).

    Args:
        r0 (Fraction): Radio inicial.
        n_pasos (int): Número de pasos.

    Returns:
        list[tuple]: [(θ_k, r_k, x_k, y_k)] con todos Fraction.
    """
    return oscilador_helicoidal(r0, n_pasos)


def oscilador_radial_edo(r0, n_pasos):
    """Componente radial (expansión): r(θ) = r₀ · φ₉^(θ/36)."""
    return oscilador_radial(r0, n_pasos)


def oscilador_radial_inverso_edo(r0, n_pasos):
    """Componente radial inversa (contracción): r(θ) = r₀ · ψ₉^(θ/36)."""
    return oscilador_radial_inverso(r0, n_pasos)


def oscilador_angular_edo(n_pasos):
    """Componente angular (giro): x(θ)=cos₉(θ), y(θ)=sin₉(θ)."""
    return oscilador_angular(n_pasos)


# ============================================================
# ECUACIÓN DE ONDA HELICOIDAL (retícula discreta)
# ============================================================

def ecuacion_onda_helicoidal(A, k, omega, n_pasos):
    """
    Ecuación de onda helicoidal en la retícula discreta.

    ψ(θ, t) = A · sin₉(k·θ - ω·t)

    Args:
        A (Fraction): Amplitud.
        k (Fraction): Número de onda.
        omega (Fraction): Frecuencia angular.
        n_pasos (int): Número de pasos.

    Returns:
        list[tuple]: [(θ_k, t_k, ψ_k)] con todos Fraction.
    """
    A = Fraction(A)
    k = Fraction(k)
    omega = Fraction(omega)

    resultados = []
    for i in range(n_pasos):
        theta = Fraction((i * PASO_9) % THETA9)
        t = Fraction(i)
        # Fase: k·θ - ω·t
        fase_raw = k * theta - omega * t
        fase_mod = fase_raw % THETA9
        fase_int = int(fase_mod)
        # Solo evaluar si cae en la retícula de 36°
        if fase_int % U9 == 0:
            psi = A * sin9(fase_int)
        else:
            psi = Fraction(0)
        resultados.append((theta, t, psi))
    return resultados


# ============================================================
# SISTEMA LINEAL HELICOIDAL (retícula discreta)
# ============================================================

def sistema_lineal_helicoidal(A_mat, y0, n_pasos):
    """
    Resuelve dy/dθ = A · y en la retícula discreta.

    Args:
        A_mat (list[list[Fraction]]): Matriz A (cuadrada).
        y0 (list[Fraction]): Vector inicial.
        n_pasos (int): Número de pasos.

    Returns:
        list[tuple]: [(θ_k, y_k)] donde y_k es lista de Fraction.
    """
    y = [Fraction(v) for v in y0]
    n_dim = len(y)
    resultados = []
    h = H_9

    for k in range(n_pasos):
        theta = Fraction((k * PASO_9) % THETA9)
        resultados.append((theta, list(y)))

        if k < n_pasos - 1:
            factor = factor_radial(theta)
            # dy = h · A · y · factor
            nuevo_y = []
            for i in range(n_dim):
                suma = Fraction(0)
                for j in range(n_dim):
                    suma += Fraction(A_mat[i][j]) * y[j]
                nuevo_y.append(h * suma * factor)
            y = [y[i] + nuevo_y[i] for i in range(n_dim)]

    return resultados


# ============================================================
# ECUACIÓN DIFERENCIAL BÁSICA
# ============================================================

def ecuacion_diferencial_basica(y0, n_pasos):
    """
    Ecuación diferencial básica del canon: dy/dx = y.

    Solución formal: y(θ) = y₀ · e₉^(θ/9) con e₉ = 9.

    NOTA: El tratado v2.0 admite que esta solución NO verifica
    exactamente dy/dx = y (porque ln(9)/9 ≈ 0.244, no 1).
    Es una convención del sistema. Se mantiene por coherencia.

    Args:
        y0 (Fraction): Valor inicial.
        n_pasos (int): Número de pasos.

    Returns:
        list[tuple]: [(θ_k, y_k)] con todos Fraction.
    """
    y0 = Fraction(y0)
    resultados = []

    for k in range(n_pasos):
        theta = Fraction((k * PASO_9) % THETA9)
        # y = y0 · 9^(θ/9)
        # θ/9 con θ múltiplo de 36 → θ/9 múltiplo de 4 → entero
        exponente = theta / 9
        if exponente.denominator != 1:
            # Si no es entero, usar solo la parte entera
            exponente = Fraction(int(exponente))
        y = y0 * (E9 ** int(exponente))
        resultados.append((theta, y))

    return resultados


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "PASO_9",
    "H_9",
    # Factores helicoidales
    "factor_radial",
    "factor_angular",
    # Métodos numéricos
    "euler_helicoidal",
    "runge_kutta_4_helicoidal",
    # Oscilador
    "oscilador_helicoidal_edo",
    "oscilador_radial_edo",
    "oscilador_radial_inverso_edo",
    "oscilador_angular_edo",
    # Ondas
    "ecuacion_onda_helicoidal",
    # Sistemas
    "sistema_lineal_helicoidal",
    # EDO básica
    "ecuacion_diferencial_basica",
]