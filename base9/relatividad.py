"""
Relatividad Helicoidal Base 9.

Lorentz, contracción, dilatación, energía y espacio-tiempo curvo
según el canon.

Referencias del canon:
- Tratado de Relatividad Helicoidal Base 9 v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - c₉ = 9 (velocidad de la luz helicoidal)
    - G₉ = 81/256 (constante gravitacional)
    - ℏ₉ = 81/16 (Planck)
    - α₉ = 8/121 (estructura fina)
    - NO se usa c = 299792458 m/s
    - NO se usa G = 6.674e-11
    - El factor helicoidal es φ₉^k (k = Δθ/36)
    - TODOS los valores son Fraction
    - Las raíces se reformulan como cuadrados

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba math.sqrt, float(C_9), float(PHI9), float('inf'), np.trace
    - Ahora: usa Fraction, retícula de 36°, factor_radial
    - gamma_lorentz → gamma_cuadrado
    - doppler_relativista → doppler_cuadrado
    - tiempo_gravitacional → tiempo_gravitacional_cuadrado
    - relacion_energia_momento → energia_momento_cuadrado
"""

from fractions import Fraction

from .constantes import PHI9, PI9, C9, THETA9, U9
from .calculo import factor_radial


# ============================================================
# CONSTANTES RELATIVISTAS DEL CANON
# ============================================================

# Velocidad de la luz helicoidal
C_9 = Fraction(9)

# Constante gravitacional helicoidal
G_9 = Fraction(81, 256)

# Constante de Planck reducida
HBAR_9 = Fraction(81, 16)

# Constante de estructura fina
ALPHA_9 = Fraction(8, 121)

# Cero como Fraction
_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# FACTOR DE LORENTZ (reformulado)
# ============================================================

def gamma_cuadrado(v, c=None):
    """
    Cuadrado del factor de Lorentz helicoidal.

    En lugar de γ = 1/√(1 - v²/c₉²), devuelve
    γ² = 1/(1 - v²/c₉²)  (que es Fraction).

    Args:
        v (Fraction): Velocidad
        c (Fraction): Velocidad de la luz (default: 9)

    Returns:
        Fraction: γ²

    Raises:
        ValueError: Si |v| >= |c|
    """
    if c is None:
        c = C_9
    v = Fraction(v)
    c = Fraction(c)

    if abs(v) >= abs(c):
        raise ValueError(
            f"|v| = {abs(v)} debe ser < |c| = {abs(c)}"
        )

    denominador = _UNO - (v / c) ** 2
    if denominador == _CERO:
        raise ValueError("División por cero en gamma_cuadrado")

    return _UNO / denominador


def gamma_lorentz_helicoidal_cuadrado(v, delta_theta=36, c=None):
    """
    Cuadrado del factor de Lorentz con corrección helicoidal.

    γ₉² = γ² · φ₉^(2k)  donde k = Δθ/36.

    Args:
        v (Fraction): Velocidad
        delta_theta (int): Ángulo helicoidal (múltiplo de 36)
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: γ₉²
    """
    g2 = gamma_cuadrado(v, c)
    factor2 = factor_radial(delta_theta) ** 2
    return g2 * factor2


# ============================================================
# CONTRACCIÓN Y DILATACIÓN (con γ²)
# ============================================================

def contraccion_longitud_cuadrado(L0, v, c=None):
    """
    Cuadrado de la longitud contraída.

    L² = L₀² / γ²

    Args:
        L0 (Fraction): Longitud en reposo
        v (Fraction): Velocidad
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: L²
    """
    g2 = gamma_cuadrado(v, c)
    L0 = Fraction(L0)
    return L0 ** 2 / g2


def contraccion_volumen_cuadrado(V0, v, c=None):
    """
    Cuadrado del volumen contraído.

    V² = V₀² / γ²

    Args:
        V0 (Fraction): Volumen en reposo
        v (Fraction): Velocidad
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: V²
    """
    g2 = gamma_cuadrado(v, c)
    V0 = Fraction(V0)
    return V0 ** 2 / g2


def dilatacion_tiempo_cuadrado(t0, v, c=None):
    """
    Cuadrado del tiempo dilatado.

    t² = γ² · t₀²

    Args:
        t0 (Fraction): Tiempo propio
        v (Fraction): Velocidad
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: t²
    """
    g2 = gamma_cuadrado(v, c)
    t0 = Fraction(t0)
    return g2 * t0 ** 2


# ============================================================
# TRANSFORMACIONES DE LORENTZ
# ============================================================

def transformacion_lorentz(x, t, v, c=None):
    """
    Transformación de Lorentz (1+1D) con γ².

    Devuelve (x'², t'²) en lugar de (x', t').

    x' = γ(x - v·t)
    t' = γ(t - v·x/c₉²)

    Args:
        x (Fraction): Posición
        t (Fraction): Tiempo
        v (Fraction): Velocidad relativa
        c (Fraction): Velocidad de la luz

    Returns:
        tuple[Fraction]: (x'², t'²)
    """
    if c is None:
        c = C_9
    v = Fraction(v)
    c = Fraction(c)
    x = Fraction(x)
    t = Fraction(t)

    g2 = gamma_cuadrado(v, c)

    x_prima = x - v * t
    t_prima = t - v * x / c ** 2

    return (g2 * x_prima ** 2, g2 * t_prima ** 2)


def composicion_velocidades(u, v, c=None):
    """
    Composición de velocidades relativistas.

    u' = (u - v) / (1 - u·v/c₉²)

    Args:
        u (Fraction): Velocidad 1
        v (Fraction): Velocidad 2
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: Velocidad compuesta
    """
    if c is None:
        c = C_9
    u = Fraction(u)
    v = Fraction(v)
    c = Fraction(c)

    denominador = _UNO - u * v / c ** 2
    if denominador == _CERO:
        raise ValueError("División por cero en composición de velocidades")

    return (u - v) / denominador


def intervalo_espaciotiempo_cuadrado(dx, dt, c=None):
    """
    Cuadrado del intervalo invariante de espacio-tiempo.

    ds² = c₉²·dt² - dx²

    Args:
        dx (Fraction): Diferencial espacial
        dt (Fraction): Diferencial temporal
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: ds²
    """
    if c is None:
        c = C_9
    dx = Fraction(dx)
    dt = Fraction(dt)
    c = Fraction(c)

    return c ** 2 * dt ** 2 - dx ** 2


# ============================================================
# MASA, ENERGÍA Y MOMENTO
# ============================================================

def masa_relativista_cuadrado(m0, v, c=None):
    """
    Cuadrado de la masa relativista.

    m² = γ² · m₀²

    Args:
        m0 (Fraction): Masa en reposo
        v (Fraction): Velocidad
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: m²
    """
    g2 = gamma_cuadrado(v, c)
    m0 = Fraction(m0)
    return g2 * m0 ** 2


def momento_relativista_cuadrado(m0, v, c=None):
    """
    Cuadrado del momento relativista.

    p² = γ² · m₀² · v²

    Args:
        m0 (Fraction): Masa en reposo
        v (Fraction): Velocidad
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: p²
    """
    g2 = gamma_cuadrado(v, c)
    m0 = Fraction(m0)
    v = Fraction(v)
    return g2 * m0 ** 2 * v ** 2


def energia_total_cuadrado(m0, v, c=None):
    """
    Cuadrado de la energía total.

    E² = γ² · m₀² · c₉⁴

    Args:
        m0 (Fraction): Masa en reposo
        v (Fraction): Velocidad
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: E²
    """
    if c is None:
        c = C_9
    g2 = gamma_cuadrado(v, c)
    m0 = Fraction(m0)
    c = Fraction(c)
    return g2 * m0 ** 2 * c ** 4


def energia_reposo(m0, c=None):
    """
    Energía en reposo: E₀ = m₀·c₉².

    Args:
        m0 (Fraction): Masa en reposo
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: E₀
    """
    if c is None:
        c = C_9
    m0 = Fraction(m0)
    c = Fraction(c)
    return m0 * c ** 2


def energia_reposo_cuadrado(m0, c=None):
    """
    Cuadrado de la energía en reposo: E₀² = m₀²·c₉⁴.
    """
    if c is None:
        c = C_9
    m0 = Fraction(m0)
    c = Fraction(c)
    return m0 ** 2 * c ** 4


def energia_momento_cuadrado(p, m0, c=None):
    """
    Relación energía-momento reformulada.

    E² = p²·c₉² + m₀²·c₉⁴

    Args:
        p (Fraction): Momento
        m0 (Fraction): Masa en reposo
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: E²
    """
    if c is None:
        c = C_9
    p = Fraction(p)
    m0 = Fraction(m0)
    c = Fraction(c)
    return p ** 2 * c ** 2 + m0 ** 2 * c ** 4


def energia_umbral(m0, m1, m2, c=None):
    """
    Energía umbral para producción de partículas.

    E_umbral = ((m1 + m2)² - m0²) · c₉² / (2·m0)

    Args:
        m0 (Fraction): Masa del proyectil
        m1 (Fraction): Masa del blanco
        m2 (Fraction): Masa del producto
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: Energía umbral
    """
    if c is None:
        c = C_9
    m0 = Fraction(m0)
    m1 = Fraction(m1)
    m2 = Fraction(m2)
    c = Fraction(c)

    if m0 == _CERO:
        raise ValueError("m0 no puede ser cero")

    return ((m1 + m2) ** 2 - m0 ** 2) * c ** 2 / (2 * m0)


# ============================================================
# TIEMPO PROPIO
# ============================================================

def tiempo_propio_cuadrado(dt, v, c=None):
    """
    Cuadrado del tiempo propio.

    dτ² = dt² / γ²

    Args:
        dt (Fraction): Diferencial temporal
        v (Fraction): Velocidad
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: dτ²
    """
    g2 = gamma_cuadrado(v, c)
    dt = Fraction(dt)
    return dt ** 2 / g2


def paradoja_gemelos_cuadrado(t_viaje, v, c=None):
    """
    Cuadrado del tiempo propio en la paradoja de los gemelos.

    Δτ² = Δt² / γ²
    """
    return tiempo_propio_cuadrado(t_viaje, v, c)


# ============================================================
# EFECTO DOPPLER RELATIVISTA
# ============================================================

def doppler_relativista_cuadrado(f0, v, c=None, delta_theta=0):
    """
    Cuadrado del efecto Doppler relativista helicoidal.

    f² = f₀² · (1+β)/(1-β) · φ₉^(2k)

    Args:
        f0 (Fraction): Frecuencia en reposo
        v (Fraction): Velocidad
        c (Fraction): Velocidad de la luz
        delta_theta (int): Ángulo helicoidal (múltiplo de 36)

    Returns:
        Fraction: f²
    """
    if c is None:
        c = C_9
    f0 = Fraction(f0)
    v = Fraction(v)
    c = Fraction(c)

    if abs(v) >= abs(c):
        raise ValueError("|v| debe ser < |c|")

    beta = v / c

    # f² = f0² · (1+β)/(1-β) · φ₉^(2k)
    numerador = _UNO + beta
    denominador = _UNO - beta

    if delta_theta == 0:
        factor2 = _UNO
    else:
        factor2 = factor_radial(delta_theta) ** 2

    return f0 ** 2 * (numerador / denominador) * factor2


# ============================================================
# GRAVEDAD Y ESPACIO-TIEMPO CURVO
# ============================================================

def radio_schwarzschild(M, G=None, c=None):
    """
    Radio de Schwarzschild helicoidal.

    r_s = 2·G₉·M / c₉²

    Args:
        M (Fraction): Masa
        G (Fraction): Constante gravitacional (default: 81/256)
        c (Fraction): Velocidad de la luz (default: 9)

    Returns:
        Fraction: r_s
    """
    if G is None:
        G = G_9
    if c is None:
        c = C_9
    M = Fraction(M)
    G = Fraction(G)
    c = Fraction(c)
    return 2 * G * M / c ** 2


def tiempo_gravitacional_cuadrado(dt, M, r, G=None, c=None):
    """
    Cuadrado de la dilatación gravitacional del tiempo.

    (dt')² = dt² · (1 - r_s/r)

    Args:
        dt (Fraction): Diferencial temporal
        M (Fraction): Masa
        r (Fraction): Distancia radial
        G (Fraction): Constante gravitacional
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: (dt')²
    """
    dt = Fraction(dt)
    r = Fraction(r)

    if r == _CERO:
        raise ValueError("r no puede ser cero")

    rs = radio_schwarzschild(M, G, c)
    factor = _UNO - rs / r

    return dt ** 2 * factor


def curvatura_escalar_traza(R_mu_nu, g_inv):
    """
    Curvatura escalar reformulada.

    R = g^μν · R_μν (traza del producto de matrices)

    Args:
        R_mu_nu (list[list[Fraction]]): Tensor de Ricci
        g_inv (list[list[Fraction]]): Métrica inversa

    Returns:
        Fraction: R
    """
    n = len(R_mu_nu)
    if n != len(g_inv):
        raise ValueError("Las matrices deben ser del mismo tamaño")

    # Producto de matrices g_inv @ R_mu_nu
    producto = [[_CERO for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                producto[i][j] += Fraction(g_inv[i][k]) * Fraction(R_mu_nu[k][j])

    # Traza
    traza = _CERO
    for i in range(n):
        traza += producto[i][i]

    return traza


def velocidad_limite():
    """
    Velocidad límite del canon.

    Returns:
        Fraction: c₉ = 9
    """
    return C_9


# ============================================================
# CONSTANTES RELATIVISTAS
# ============================================================

def constantes_relatividad():
    """
    Diccionario con las constantes relativistas del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "c_9": {"valor": str(C_9), "descripcion": "Velocidad de la luz helicoidal"},
        "G_9": {"valor": str(G_9), "descripcion": "Constante gravitacional helicoidal"},
        "HBAR_9": {"valor": str(HBAR_9), "descripcion": "Constante de Planck reducida"},
        "ALPHA_9": {"valor": str(ALPHA_9), "descripcion": "Estructura fina"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "π helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "C_9", "G_9", "HBAR_9", "ALPHA_9",
    # Lorentz
    "gamma_cuadrado", "gamma_lorentz_helicoidal_cuadrado",
    "contraccion_longitud_cuadrado", "contraccion_volumen_cuadrado",
    "dilatacion_tiempo_cuadrado",
    # Transformaciones
    "transformacion_lorentz",
    "composicion_velocidades", "intervalo_espaciotiempo_cuadrado",
    # Masa/Energía
    "masa_relativista_cuadrado", "momento_relativista_cuadrado",
    "energia_total_cuadrado", "energia_reposo",
    "energia_reposo_cuadrado", "energia_momento_cuadrado",
    "energia_umbral",
    # Tiempo propio
    "tiempo_propio_cuadrado", "paradoja_gemelos_cuadrado",
    # Doppler
    "doppler_relativista_cuadrado",
    # Gravedad
    "radio_schwarzschild", "tiempo_gravitacional_cuadrado",
    "curvatura_escalar_traza", "velocidad_limite",
    # Constantes
    "constantes_relatividad",
]