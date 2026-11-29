"""
Electromagnetismo Helicoidal Base 9.

Campos, ondas EM, circuitos y ecuaciones de Maxwell según el canon.

REGLA FUNDAMENTAL:
    - c_9 = 9 (velocidad de la luz helicoidal)
    - epsilon_0_9 = 1 (permitividad del vacío helicoidal)
    - mu_0_9 = 1 (permeabilidad del vacío helicoidal)
    - Z_0_9 = 1 (impedancia del vacío)
    - NO se usa pi euclidiano
    - NO se usa sin/cos euclidianos
    - NO se usa numpy, math ni float()
    - Todos los valores son Fraction

REFORMULACIÓN CANON:
    - resonancia_lc → resonancia_lc_cuadrado (raíz como cuadrado)
    - vector_poynting → vector_poynting_canonico (producto puro)
"""

from fractions import Fraction

from .constantes import PHI9, PI9, C9, THETA9, U9
from .trigonometria import sin9, cos9
from .calculo import factor_radial


# ============================================================
# CONSTANTES ELECTROMAGNÉTICAS DEL CANON
# ============================================================

EPSILON_0_9 = Fraction(1)
MU_0_9 = Fraction(1)
C_9 = Fraction(9)
E_9 = Fraction(9)
Z_0_9 = Fraction(1)
K_E_9 = Fraction(1, 4)

_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# LEY DE COULOMB
# ============================================================

def fuerza_coulomb(q1, q2, r):
    """Fuerza de Coulomb helicoidal."""
    q1 = Fraction(q1)
    q2 = Fraction(q2)
    r = Fraction(r)
    if r == _CERO:
        raise ValueError("r no puede ser cero")
    factor = factor_radial(int(r)) if int(r) % U9 == 0 else _UNO
    return K_E_9 * q1 * q2 / (r ** 2) * factor


def campo_electrico(q, r):
    """Campo eléctrico de una carga puntual."""
    q = Fraction(q)
    r = Fraction(r)
    if r == _CERO:
        raise ValueError("r no puede ser cero")
    factor = factor_radial(int(r)) if int(r) % U9 == 0 else _UNO
    return K_E_9 * q / (r ** 2) * factor


def potencial_electrico(q, r):
    """Potencial eléctrico de una carga puntual."""
    q = Fraction(q)
    r = Fraction(r)
    if r == _CERO:
        raise ValueError("r no puede ser cero")
    factor = factor_radial(int(r)) if int(r) % U9 == 0 else _UNO
    return K_E_9 * q / r * factor


def energia_potencial_electrica(q1, q2, r):
    """Energía potencial eléctrica entre dos cargas."""
    q1 = Fraction(q1)
    q2 = Fraction(q2)
    r = Fraction(r)
    if r == _CERO:
        raise ValueError("r no puede ser cero")
    factor = factor_radial(int(r)) if int(r) % U9 == 0 else _UNO
    return K_E_9 * q1 * q2 / r * factor


# ============================================================
# LEY DE GAUSS
# ============================================================

def ley_gauss_flujo(carga_total):
    """Flujo eléctrico a través de superficie cerrada."""
    return Fraction(carga_total) / EPSILON_0_9


def ley_gauss_campo(carga_total, r):
    """Campo eléctrico por Ley de Gauss (esfera)."""
    carga_total = Fraction(carga_total)
    r = Fraction(r)
    if r == _CERO:
        raise ValueError("r no puede ser cero")
    return carga_total / (EPSILON_0_9 * 4 * PI9 * r ** 2)


# ============================================================
# LEY DE AMPÈRE
# ============================================================

def campo_magnetico_hilo(corriente, r):
    """Campo magnético de un hilo infinito."""
    corriente = Fraction(corriente)
    r = Fraction(r)
    if r == _CERO:
        raise ValueError("r no puede ser cero")
    return MU_0_9 * corriente / (2 * PI9 * r)


def campo_magnetico_solenoide(n_espiras, corriente, L):
    """Campo magnético en un solenoide."""
    n_espiras = Fraction(n_espiras)
    corriente = Fraction(corriente)
    L = Fraction(L)
    if L == _CERO:
        raise ValueError("L no puede ser cero")
    return MU_0_9 * n_espiras * corriente / L


def campo_magnetico_espira(corriente, R):
    """Campo magnético en el centro de una espira."""
    corriente = Fraction(corriente)
    R = Fraction(R)
    if R == _CERO:
        raise ValueError("R no puede ser cero")
    return MU_0_9 * corriente / (2 * R)


# ============================================================
# LEY DE FARADAY
# ============================================================

def fem_inducida(delta_flujo, delta_t):
    """FEM inducida (Ley de Faraday)."""
    delta_flujo = Fraction(delta_flujo)
    delta_t = Fraction(delta_t)
    if delta_t == _CERO:
        raise ValueError("delta_t no puede ser cero")
    return -delta_flujo / delta_t


def flujo_magnetico(B, A, theta=0):
    """Flujo magnético: Phi = B * A * cos9(theta)."""
    B = Fraction(B)
    A = Fraction(A)
    theta = int(theta)
    return B * A * cos9(theta)


# ============================================================
# ONDAS ELECTROMAGNÉTICAS
# ============================================================

def onda_em_1d(A, k, omega, x, t):
    """Onda electromagnética plana helicoidal."""
    A = Fraction(A)
    k = Fraction(k)
    omega = Fraction(omega)
    x = Fraction(x)
    t = Fraction(t)

    fase = (k * x - omega * t) % THETA9
    fase_entera = int(fase) % int(THETA9)
    fase_redondeada = (fase_entera // U9) * U9
    factor = factor_radial(int(x)) if int(x) % U9 == 0 else _UNO
    return A * sin9(fase_redondeada) * factor


def campo_magnetico_onda(E, c=None):
    """Campo magnético asociado a una onda EM."""
    if c is None:
        c = C_9
    E = Fraction(E)
    c = Fraction(c)
    if c == _CERO:
        raise ValueError("c no puede ser cero")
    return E / c


def vector_poynting_canonico(E_x, E_y, E_z, B_x, B_y, B_z):
    """
    Vector de Poynting canónico (producto vectorial puro).

    S = (1/μ₀) · E × B

    Args:
        E_x, E_y, E_z (Fraction): Componentes del campo eléctrico
        B_x, B_y, B_z (Fraction): Componentes del campo magnético

    Returns:
        tuple[Fraction]: (S_x, S_y, S_z)
    """
    E_x = Fraction(E_x); E_y = Fraction(E_y); E_z = Fraction(E_z)
    B_x = Fraction(B_x); B_y = Fraction(B_y); B_z = Fraction(B_z)

    S_x = (E_y * B_z - E_z * B_y) / MU_0_9
    S_y = (E_z * B_x - E_x * B_z) / MU_0_9
    S_z = (E_x * B_y - E_y * B_x) / MU_0_9

    return (S_x, S_y, S_z)


def intensidad_onda_em(E0):
    """Intensidad promedio de una onda EM."""
    E0 = Fraction(E0)
    return E0 ** 2 / 2


def longitud_onda_em(f):
    """Longitud de onda EM: lambda = c9 / f."""
    f = Fraction(f)
    if f == _CERO:
        raise ValueError("f no puede ser cero")
    return C_9 / f


def frecuencia_corte(longitud):
    """Frecuencia de corte: f = c9 / lambda."""
    longitud = Fraction(longitud)
    if longitud == _CERO:
        raise ValueError("longitud no puede ser cero")
    return C_9 / longitud


# ============================================================
# ENERGÍA DEL CAMPO ELECTROMAGNÉTICO
# ============================================================

def energia_campo_electrico(E, V):
    """Energía almacenada en un campo eléctrico."""
    E = Fraction(E)
    V = Fraction(V)
    return Fraction(1, 2) * EPSILON_0_9 * E ** 2 * V


def energia_campo_magnetico(B, V):
    """Energía almacenada en un campo magnético."""
    B = Fraction(B)
    V = Fraction(V)
    return Fraction(1, 2) * (1 / MU_0_9) * B ** 2 * V


def densidad_energia_em(E, B):
    """Densidad de energía electromagnética."""
    E = Fraction(E)
    B = Fraction(B)
    return (
        Fraction(1, 2) * EPSILON_0_9 * E ** 2
        + Fraction(1, 2) * (1 / MU_0_9) * B ** 2
    )


def presion_radiacion(I):
    """Presión de radiación: P = I / c9."""
    I = Fraction(I)
    return I / C_9


# ============================================================
# ECUACIONES DE MAXWELL
# ============================================================

def maxwell_gauss(rho):
    """Ley de Gauss (diferencial)."""
    rho = Fraction(rho)
    return rho / EPSILON_0_9


def maxwell_gauss_magnetico():
    """Ley de Gauss magnética: div B = 0."""
    return _CERO


def maxwell_faraday(dB_dt):
    """Ley de Faraday."""
    dB_dt = Fraction(dB_dt)
    return -dB_dt


def maxwell_ampere(J, dE_dt):
    """Ley de Ampère-Maxwell."""
    J = Fraction(J)
    dE_dt = Fraction(dE_dt)
    return MU_0_9 * J + MU_0_9 * EPSILON_0_9 * dE_dt


# ============================================================
# CIRCUITOS
# ============================================================

def ley_ohm(V, R):
    """Ley de Ohm: I = V / R."""
    V = Fraction(V)
    R = Fraction(R)
    if R == _CERO:
        raise ValueError("R no puede ser cero")
    return V / R


def ley_kirchhoff_corriente(corrientes):
    """Ley de Kirchhoff de corriente."""
    return sum(Fraction(c) for c in corrientes)


def ley_kirchhoff_voltaje(voltajes):
    """Ley de Kirchhoff de voltaje."""
    return sum(Fraction(v) for v in voltajes)


def impedancia_rc(R, C, omega):
    """Impedancia RC (tupla real, imaginaria)."""
    R = Fraction(R)
    C = Fraction(C)
    omega = Fraction(omega)
    if omega == _CERO or C == _CERO:
        raise ValueError("omega y C no pueden ser cero")
    return (R, -1 / (omega * C))


def impedancia_rl(R, L, omega):
    """Impedancia RL (tupla real, imaginaria)."""
    R = Fraction(R)
    L = Fraction(L)
    omega = Fraction(omega)
    return (R, omega * L)


def impedancia_rlc(R, L, C, omega):
    """Impedancia RLC (tupla real, imaginaria)."""
    R = Fraction(R)
    L = Fraction(L)
    C = Fraction(C)
    omega = Fraction(omega)
    if omega == _CERO or C == _CERO:
        raise ValueError("omega y C no pueden ser cero")
    parte_imaginaria = omega * L - 1 / (omega * C)
    return (R, parte_imaginaria)


def resonancia_lc_cuadrado(L, C):
    """
    CUADRADO de la frecuencia de resonancia LC.

    Reformulación canónica (evita raíz):
        ω₀² = 1 / (L · C)

    Args:
        L (Fraction): Inductancia
        C (Fraction): Capacitancia

    Returns:
        Fraction: ω₀²
    """
    L = Fraction(L)
    C = Fraction(C)
    if L == _CERO or C == _CERO:
        raise ValueError("L y C no pueden ser cero")
    return _UNO / (L * C)


def potencia_electrica(V, I, phi=0):
    """Potencia eléctrica: P = V * I * cos9(phi)."""
    V = Fraction(V)
    I = Fraction(I)
    phi = int(phi)
    return V * I * cos9(phi)


def factor_potencia(phi):
    """Factor de potencia: cos9(phi)."""
    return cos9(int(phi))


# ============================================================
# LEY DE SNELL Y REFLEXIÓN
# ============================================================

def ley_snell(n1, theta1, n2):
    """Ley de Snell helicoidal."""
    n1 = Fraction(n1)
    n2 = Fraction(n2)
    theta1 = int(theta1)
    if n2 == _CERO:
        raise ValueError("n2 no puede ser cero")

    sin_theta1 = sin9(theta1)
    sin_theta2 = n1 * sin_theta1 / n2

    for theta in range(0, int(THETA9) + 1, int(U9)):
        if sin9(theta) == sin_theta2:
            return theta
    return None


def coeficiente_reflexion(n1, n2):
    """Coeficiente de reflexión (incidencia normal)."""
    n1 = Fraction(n1)
    n2 = Fraction(n2)
    denominador = n1 + n2
    if denominador == _CERO:
        raise ValueError("n1 + n2 no puede ser cero")
    return ((n1 - n2) / denominador) ** 2


def coeficiente_transmision(n1, n2):
    """Coeficiente de transmisión (incidencia normal)."""
    return _UNO - coeficiente_reflexion(n1, n2)


# ============================================================
# CONSTANTES ELECTROMAGNÉTICAS
# ============================================================

def constantes_em():
    """Diccionario con las constantes electromagnéticas del canon."""
    return {
        "epsilon_0_9": {"valor": str(EPSILON_0_9), "descripcion": "Permitividad del vacío helicoidal"},
        "mu_0_9": {"valor": str(MU_0_9), "descripcion": "Permeabilidad del vacío helicoidal"},
        "c_9": {"valor": str(C_9), "descripcion": "Velocidad de la luz helicoidal"},
        "e_9": {"valor": str(E_9), "descripcion": "Carga elemental helicoidal"},
        "Z_0_9": {"valor": str(Z_0_9), "descripcion": "Impedancia del vacío helicoidal"},
        "K_E_9": {"valor": str(K_E_9), "descripcion": "Constante de Coulomb helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "pi helicoidal"},
        "PHI9": {"valor": "16/9", "descripcion": "Razon aurea helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "EPSILON_0_9", "MU_0_9", "C_9", "E_9", "Z_0_9", "K_E_9",
    # Coulomb
    "fuerza_coulomb", "campo_electrico", "potencial_electrico",
    "energia_potencial_electrica",
    # Gauss
    "ley_gauss_flujo", "ley_gauss_campo",
    # Ampere
    "campo_magnetico_hilo", "campo_magnetico_solenoide",
    "campo_magnetico_espira",
    # Faraday
    "fem_inducida", "flujo_magnetico",
    # Ondas EM
    "onda_em_1d", "campo_magnetico_onda",
    "vector_poynting_canonico",
    "intensidad_onda_em", "longitud_onda_em", "frecuencia_corte",
    # Energia EM
    "energia_campo_electrico", "energia_campo_magnetico",
    "densidad_energia_em", "presion_radiacion",
    # Maxwell
    "maxwell_gauss", "maxwell_gauss_magnetico",
    "maxwell_faraday", "maxwell_ampere",
    # Circuitos
    "ley_ohm", "ley_kirchhoff_corriente", "ley_kirchhoff_voltaje",
    "impedancia_rc", "impedancia_rl", "impedancia_rlc",
    "resonancia_lc_cuadrado", "potencia_electrica", "factor_potencia",
    # Snell
    "ley_snell", "coeficiente_reflexion", "coeficiente_transmision",
    # Constantes
    "constantes_em",
]