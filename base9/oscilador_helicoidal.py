"""
Oscilador Helicoidal Base 9.

Un oscilador helicoidal NO es un oscilador armónico simple.
Tiene DOS componentes simultáneas:

    1. Componente RADIAL (expansión/contracción):
       r(θ) = r₀ · φ₉^(θ/36)

    2. Componente ANGULAR (giro):
       x(θ) = r(θ) · cos₉(θ)
       y(θ) = r(θ) · sin₉(θ)

El resultado es un movimiento en ESPIRAL, no una oscilación
alrededor de un punto fijo.

REGLA FUNDAMENTAL:
    - Retícula angular: 9 valores (múltiplos de u₉ = 36°)
    - Solución radial: φ₉^θ, ψ₉^θ (Binet helicoidal)
    - Solución angular: sin₉, cos₉ (funciones helicoidales)
    - NO usa np.sin, np.cos, np.linspace, ni floats euclidianos
    - Todos los valores son fracciones exactas (Fraction)
"""

from fractions import Fraction

from .constantes import PHI9, PSI9, DELTA9, T9, U9, THETA9, PI9
from .trigonometria import sin9, cos9


# ============================================================
# CONSTANTES DEL OSCILADOR
# ============================================================

PERIODO_ANGULAR_9 = THETA9        # = 324°
PASO_ANGULAR_9 = U9               # = 36°
N_PASOS_POR_CICLO = THETA9 // U9  # = 9
OMEGA_9 = Fraction(2)


# ============================================================
# OSCILADOR RADIAL (expansión/contracción)
# ============================================================

def oscilador_radial(r0, n_pasos):
    """Oscilador radial helicoidal: r(θ) = r₀ · φ₉^(θ/36)."""
    r0 = Fraction(r0)
    resultados = []
    for k in range(n_pasos):
        theta = (k * PASO_ANGULAR_9) % THETA9
        exponente = Fraction(theta, 36)
        r_k = r0 * (PHI9 ** exponente)
        resultados.append((theta, r_k))
    return resultados


def oscilador_radial_inverso(r0, n_pasos):
    """Oscilador radial inverso (contracción): r(θ) = r₀ · ψ₉^(θ/36)."""
    r0 = Fraction(r0)
    resultados = []
    for k in range(n_pasos):
        theta = (k * PASO_ANGULAR_9) % THETA9
        exponente = Fraction(theta, 36)
        r_k = r0 * (PSI9 ** exponente)
        resultados.append((theta, r_k))
    return resultados


# ============================================================
# OSCILADOR ANGULAR (giro)
# ============================================================

def oscilador_angular(n_pasos):
    """Oscilador angular helicoidal: x(θ)=cos₉(θ), y(θ)=sin₉(θ)."""
    resultados = []
    for k in range(n_pasos):
        theta = (k * PASO_ANGULAR_9) % THETA9
        x_k = cos9(theta)
        y_k = sin9(theta)
        resultados.append((theta, x_k, y_k))
    return resultados


# ============================================================
# OSCILADOR HELICOIDAL COMPLETO
# ============================================================

def oscilador_helicoidal(r0, n_pasos):
    """Oscilador helicoidal completo: radial + angular."""
    r0 = Fraction(r0)
    resultados = []
    for k in range(n_pasos):
        theta = (k * PASO_ANGULAR_9) % THETA9
        exponente = Fraction(theta, 36)
        r_k = r0 * (PHI9 ** exponente)
        x_k = r_k * cos9(theta)
        y_k = r_k * sin9(theta)
        resultados.append((theta, r_k, x_k, y_k))
    return resultados


# ============================================================
# CINEMÁTICA (velocidad y aceleración radial)
# ============================================================

def velocidad_radial(r0, n_pasos):
    """
    Velocidad radial: Δr/Δθ entre pasos consecutivos.

    En la retícula discreta, la derivada se calcula como diferencia finita.

    Args:
        r0 (Fraction): Radio inicial
        n_pasos (int): Número de pasos

    Returns:
        list[tuple]: [(θ_k, dr_k)] con dr_k = r(k+1) - r(k)
                     (el último paso no tiene siguiente, dr=0)
    """
    r0 = Fraction(r0)
    resultados_radial = oscilador_radial(r0, n_pasos)
    resultados = []
    for k in range(n_pasos):
        theta = resultados_radial[k][0]
        if k < n_pasos - 1:
            r_k = resultados_radial[k][1]
            r_k1 = resultados_radial[k + 1][1]
            dr = r_k1 - r_k
        else:
            dr = Fraction(0)
        resultados.append((theta, dr))
    return resultados


def aceleracion_radial(r0, n_pasos):
    """
    Aceleración radial: Δ²r/Δθ².

    Segunda diferencia finita en la retícula discreta.

    Args:
        r0 (Fraction): Radio inicial
        n_pasos (int): Número de pasos

    Returns:
        list[tuple]: [(θ_k, d²r_k)]
    """
    r0 = Fraction(r0)
    resultados_radial = oscilador_radial(r0, n_pasos)
    resultados = []
    for k in range(n_pasos):
        theta = resultados_radial[k][0]
        if 0 < k < n_pasos - 1:
            r_prev = resultados_radial[k - 1][1]
            r_curr = resultados_radial[k][1]
            r_next = resultados_radial[k + 1][1]
            d2r = r_next - 2 * r_curr + r_prev
        else:
            d2r = Fraction(0)
        resultados.append((theta, d2r))
    return resultados


# ============================================================
# DINÁMICA (momento angular y energías)
# ============================================================

def momento_angular(r0, n_pasos):
    """
    Momento angular en la retícula discreta.

    L(θ) = r(θ)² · (Δθ / Δt)

    En la retícula discreta, Δθ = u₉ = 36° y Δt = 1 (un paso).
    Entonces L(θ) = r(θ)² · 36.

    Args:
        r0 (Fraction): Radio inicial
        n_pasos (int): Número de pasos

    Returns:
        list[tuple]: [(θ_k, L_k)]
    """
    r0 = Fraction(r0)
    resultados_radial = oscilador_radial(r0, n_pasos)
    resultados = []
    for theta, r in resultados_radial:
        L_k = (r ** 2) * U9  # L = r² · u₉
        resultados.append((theta, L_k))
    return resultados


def energia_cinetica_helicoidal(r0, n_pasos):
    """
    Energía cinética helicoidal: E_c = (1/2) · m · v².

    Con m = 1 (masa unidad) y v = Δr (velocidad radial).

    Args:
        r0 (Fraction): Radio inicial
        n_pasos (int): Número de pasos

    Returns:
        list[tuple]: [(θ_k, E_c_k)]
    """
    r0 = Fraction(r0)
    velocidades = velocidad_radial(r0, n_pasos)
    resultados = []
    for theta, v in velocidades:
        Ec = Fraction(1, 2) * (v ** 2)
        resultados.append((theta, Ec))
    return resultados


def energia_radial(r0, n_pasos):
    """
    Energía radial (potencial): E_r(θ) = r(θ)².

    Args:
        r0 (Fraction): Radio inicial
        n_pasos (int): Número de pasos

    Returns:
        list[tuple]: [(θ_k, E_k)]
    """
    r0 = Fraction(r0)
    resultados = []
    for k in range(n_pasos):
        theta = (k * PASO_ANGULAR_9) % THETA9
        exponente = Fraction(theta, 36)
        r_k = r0 * (PHI9 ** exponente)
        E_k = r_k ** 2
        resultados.append((theta, E_k))
    return resultados


def energia_total_helicoidal(r0, n_pasos):
    """
    Energía total: E_total = E_c + E_p.

    Con E_p = E_r (energía radial = r²).

    Args:
        r0 (Fraction): Radio inicial
        n_pasos (int): Número de pasos

    Returns:
        list[tuple]: [(θ_k, E_total_k)]
    """
    r0 = Fraction(r0)
    E_c = energia_cinetica_helicoidal(r0, n_pasos)
    E_p = energia_radial(r0, n_pasos)
    resultados = []
    for k in range(n_pasos):
        theta = E_c[k][0]
        E_total = E_c[k][1] + E_p[k][1]
        resultados.append((theta, E_total))
    return resultados


# ============================================================
# AUXILIARES
# ============================================================

def periodo_helicoidal():
    """Período angular del oscilador (un ciclo completo)."""
    return PERIODO_ANGULAR_9


def frecuencia_helicoidal():
    """Frecuencia del oscilador (ciclos por unidad angular)."""
    return Fraction(1, PERIODO_ANGULAR_9)


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "PERIODO_ANGULAR_9",
    "PASO_ANGULAR_9",
    "N_PASOS_POR_CICLO",
    "OMEGA_9",
    # Osciladores
    "oscilador_radial",
    "oscilador_radial_inverso",
    "oscilador_angular",
    "oscilador_helicoidal",
    # Cinemática
    "velocidad_radial",
    "aceleracion_radial",
    # Dinámica
    "momento_angular",
    "energia_cinetica_helicoidal",
    "energia_radial",
    "energia_total_helicoidal",
    # Auxiliares
    "periodo_helicoidal",
    "frecuencia_helicoidal",
]