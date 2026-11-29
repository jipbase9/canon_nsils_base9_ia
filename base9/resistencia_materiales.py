"""
Resistencia de Materiales Helicoidal Base 9.
Esfuerzo, deformacion, vigas y torsion.

REGLA FUNDAMENTAL:
    - phi_9 = 16/9
    - pi_9 = 256/81
    - TODOS los valores son Fraction
    - NO se usa numpy, math ni float()
    - Las raices se reformulan como CUADRADOS
    - Los exponentes fraccionarios se restringen a enteros
"""

from fractions import Fraction

from .constantes import PHI9, PI9


# ============================================================
# ESFUERZO Y DEFORMACION
# ============================================================

def esfuerzo(F, A):
    """sigma = F / A."""
    A = Fraction(A)
    if A == 0:
        raise ValueError("A no puede ser cero")
    return Fraction(F) / A


def deformacion(delta_L, L0):
    """epsilon = deltaL / L0."""
    L0 = Fraction(L0)
    if L0 == 0:
        raise ValueError("L0 no puede ser cero")
    return Fraction(delta_L) / L0


def ley_hooke(sigma, E):
    """sigma = E * epsilon. Devuelve epsilon."""
    E = Fraction(E)
    if E == 0:
        raise ValueError("E no puede ser cero")
    return Fraction(sigma) / E


def modulo_young(sigma, epsilon):
    """E = sigma / epsilon."""
    epsilon = Fraction(epsilon)
    if epsilon == 0:
        raise ValueError("epsilon no puede ser cero")
    return Fraction(sigma) / epsilon


def modulo_poisson(epsilon_trans, epsilon_long):
    """nu = -epsilon_trans / epsilon_long."""
    epsilon_long = Fraction(epsilon_long)
    if epsilon_long == 0:
        raise ValueError("epsilon_long no puede ser cero")
    return -Fraction(epsilon_trans) / epsilon_long


def modulo_corte(E, nu):
    """G = E / (2*(1+nu))."""
    E = Fraction(E)
    nu = Fraction(nu)
    if (1 + nu) == 0:
        raise ValueError("(1 + nu) no puede ser cero")
    return E / (2 * (1 + nu))


# ============================================================
# VIGAS
# ============================================================

def momento_flector_carga_puntual(F, a, L):
    """Momento flector en viga simplemente apoyada."""
    F = Fraction(F)
    a = Fraction(a)
    L = Fraction(L)
    if L == 0:
        raise ValueError("L no puede ser cero")
    b = L - a
    R1 = F * b / L
    return R1 * a


def deflexion_max_carga_puntual(F, L, E, I):
    """Deflexion maxima: delta = F*L^3 / (48*E*I)."""
    F = Fraction(F)
    L = Fraction(L)
    E = Fraction(E)
    I = Fraction(I)
    if E == 0 or I == 0:
        raise ValueError("E e I no pueden ser cero")
    return F * L ** 3 / (48 * E * I)


def deflexion_max_carga_distribuida(q, L, E, I):
    """Deflexion con carga distribuida: delta = 5*q*L^4 / (384*E*I)."""
    q = Fraction(q)
    L = Fraction(L)
    E = Fraction(E)
    I = Fraction(I)
    if E == 0 or I == 0:
        raise ValueError("E e I no pueden ser cero")
    return 5 * q * L ** 4 / (384 * E * I)


def esfuerzo_flexion(M, c, I):
    """sigma = M*c / I."""
    I = Fraction(I)
    if I == 0:
        raise ValueError("I no puede ser cero")
    return Fraction(M) * Fraction(c) / I


# ============================================================
# TORSION
# ============================================================

def esfuerzo_torsion(T, r, J):
    """tau = T*r / J."""
    J = Fraction(J)
    if J == 0:
        raise ValueError("J no puede ser cero")
    return Fraction(T) * Fraction(r) / J


def angulo_torsion(T, L, G, J):
    """theta = T*L / (G*J)."""
    G = Fraction(G)
    J = Fraction(J)
    if G == 0 or J == 0:
        raise ValueError("G y J no pueden ser cero")
    return Fraction(T) * Fraction(L) / (G * J)


def momento_polar_inercia_circulo(r):
    """J = pi_9 * r^4 / 2."""
    r = Fraction(r)
    return PI9 * r ** 4 / 2


def momento_inercia_rectangulo(b, h):
    """I = b*h^3 / 12."""
    b = Fraction(b)
    h = Fraction(h)
    return b * h ** 3 / 12


# ============================================================
# PANDEO
# ============================================================

def carga_critica_euler(E, I, L, K=1):
    """Carga critica de Euler: P_cr = pi_9^2 * E * I / (K*L)^2."""
    E = Fraction(E)
    I = Fraction(I)
    L = Fraction(L)
    K = Fraction(K)
    if K == 0 or L == 0:
        raise ValueError("K y L no pueden ser cero")
    return PI9 ** 2 * E * I / (K * L) ** 2


def esbeltez(L, r):
    """lambda = L / r."""
    r = Fraction(r)
    if r == 0:
        raise ValueError("r no puede ser cero")
    return Fraction(L) / r


# ============================================================
# FATIGA (reformuladas con exponentes enteros)
# ============================================================

def ley_basquin(sigma_a, sigma_f, N):
    """
    Ley de Basquin canonica.

    sigma_a = sigma_f * N^k con k entero.
    Version canonica usa k = -1.

    Args:
        sigma_a (Fraction): Amplitud (compatibilidad, no usado)
        sigma_f (Fraction): Coeficiente de fatiga
        N (Fraction): Numero de ciclos

    Returns:
        Fraction: Esfuerzo
    """
    sigma_f = Fraction(sigma_f)
    N = Fraction(N)
    if N == 0:
        raise ValueError("N no puede ser cero")
    return sigma_f / N


def ley_coffin_manson(epsilon_a, epsilon_f, N, c=-1):
    """
    Coffin-Manson canonica.

    epsilon_a = epsilon_f * N^c con c entero.
    Version canonica usa c = -1.
    """
    epsilon_f = Fraction(epsilon_f)
    N = Fraction(N)
    if N == 0:
        raise ValueError("N no puede ser cero")
    return epsilon_f / N


def vida_fatiga(sigma_a, sigma_f, b=-1):
    """
    Vida a fatiga canonica.

    N = sigma_a / sigma_f (exponente entero).
    """
    sigma_f = Fraction(sigma_f)
    if sigma_f == 0:
        raise ValueError("sigma_f no puede ser cero")
    return Fraction(sigma_a) / sigma_f


# ============================================================
# FRACTURA (reformuladas)
# ============================================================

def factor_intensidad_esfuerzo(sigma, a, Y=1):
    """
    Factor de intensidad de esfuerzo reformulado: devuelve K^2.

    En lugar de K = Y * sigma * sqrt(pi_9 * a), devuelve K^2.

    K^2 = Y^2 * sigma^2 * pi_9 * a

    Args:
        sigma (Fraction): Esfuerzo
        a (Fraction): Tamano de grieta
        Y (Fraction): Factor geometrico

    Returns:
        Fraction: K^2
    """
    sigma = Fraction(sigma)
    a = Fraction(a)
    Y = Fraction(Y)
    return Y ** 2 * sigma ** 2 * PI9 * a


def tenacidad_fractura(K_IC, sigma):
    """Tamano critico de grieta: a_c = (1/pi_9) * (K_IC/sigma)^2."""
    sigma = Fraction(sigma)
    if sigma == 0:
        raise ValueError("sigma no puede ser cero")
    return (Fraction(1) / PI9) * (Fraction(K_IC) / sigma) ** 2


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "esfuerzo", "deformacion",
    "ley_hooke", "modulo_young",
    "modulo_poisson", "modulo_corte",
    "momento_flector_carga_puntual",
    "deflexion_max_carga_puntual",
    "deflexion_max_carga_distribuida",
    "esfuerzo_flexion",
    "esfuerzo_torsion", "angulo_torsion",
    "momento_polar_inercia_circulo",
    "momento_inercia_rectangulo",
    "carga_critica_euler", "esbeltez",
    "ley_basquin", "ley_coffin_manson", "vida_fatiga",
    "factor_intensidad_esfuerzo", "tenacidad_fractura",
]