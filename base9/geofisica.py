"""
Geofísica Helicoidal Base 9.

Estructura interna de la Tierra, sismología, campo geomagnético,
geotermia, geodesia, mareas y tectónica de placas según el canon.

Referencias:
- Tratado de Geofísica Helicoidal Base 9 v4.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - R_T,9 = 9³ = 729 km₉ (radio terrestre)
    - M_T,9 = 9⁶ (masa terrestre)
    - G_9 = 81/256
    - G_T,9 = 9 m/s₉² (gravedad superficial)
    - ρ_T,9 = 9 g/cm₉³ (densidad media)
    - Ω_T,9 = 1/9 (rotación)
    - c_s,9 = 342 m/s₁₀ = 420₉ m/s₉
    - Las raíces se reformulan como CUADRADOS
    - Los exponentes fraccionarios se restringen a enteros
    - TODOS los valores son Fraction
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, U9, C9, CS9
from .trigonometria import sin9, cos9
from .calculo import factor_radial


# ============================================================
# CONSTANTES GEOFÍSICAS DEL CANON
# ============================================================

R_T_9 = Fraction(9 ** 3)           # 729 km₉
M_T_9 = Fraction(9 ** 6)           # 531441
G_9 = Fraction(81, 256)
G_T_9 = Fraction(9)                # m/s₉²
RHO_T_9 = Fraction(9)              # g/cm₉³
OMEGA_T_9 = Fraction(1, 9)
C_S9_GEO = Fraction(CS9)           # 342 m/s₁₀

_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# ESTRUCTURA INTERNA
# ============================================================

CAPAS_TIERRA = [
    {"nombre": "Corteza", "z_min": 0, "z_max": 9, "densidad": 3, "estado": "Sólido"},
    {"nombre": "Manto superior", "z_min": 9, "z_max": 81, "densidad": 4, "estado": "Sólido"},
    {"nombre": "Manto inferior", "z_min": 81, "z_max": 324, "densidad": 5, "estado": "Sólido"},
    {"nombre": "Núcleo externo", "z_min": 324, "z_max": 648, "densidad": 9, "estado": "Líquido"},
    {"nombre": "Núcleo interno", "z_min": 648, "z_max": 729, "densidad": 9, "estado": "Sólido"},
]


def densidad_media():
    """Densidad media: ρ_T,9 = 9 g/cm₉³."""
    return RHO_T_9


def gravedad_superficial():
    """Gravedad superficial: g_T,9 = 9 m/s₉²."""
    return G_T_9


def radio_terrestre():
    """Radio terrestre: R_T,9 = 9³ km₉."""
    return R_T_9


def masa_terrestre():
    """Masa terrestre: M_T,9 = 9⁶."""
    return M_T_9


def capa_a_profundidad(z):
    """
    Devuelve la capa de la Tierra a una profundidad z.

    Args:
        z (int): Profundidad en km₉

    Returns:
        dict: Información de la capa

    Raises:
        ValueError: Si z está fuera de rango
    """
    z = int(z)
    if z < 0 or z > 729:
        raise ValueError(f"Profundidad {z} fuera de rango [0, 729]")

    for capa in CAPAS_TIERRA:
        if capa["z_min"] <= z < capa["z_max"]:
            return capa
    return CAPAS_TIERRA[-1]


# ============================================================
# SISMOLOGÍA HELICOIDAL (reformulada)
# ============================================================

def velocidad_onda_P():
    """
    Velocidad de ondas P: v_P,9 = 420₉ m/s₉ = 342 m/s₁₀.

    Returns:
        Fraction: v_P = 342
    """
    return C_S9_GEO


def velocidad_onda_S_cuadrado():
    """
    CUADRADO de la velocidad de ondas S.

    Reformulación canónica:
        v_S² = v_P² / 3

    (Se evita √3 usando cuadrados)

    Returns:
        Fraction: v_S²
    """
    return C_S9_GEO ** 2 / 3


def relacion_vP_vS_cuadrado():
    """
    (v_P / v_S)² = 3.

    Returns:
        Fraction: 3
    """
    return Fraction(3)


def magnitud_sismo(amplitud):
    """
    Magnitud de sismo: M_9 = log₉(A_9) + 9.

    Args:
        amplitud (Fraction): Amplitud máxima A_9

    Returns:
        Fraction: Magnitud M_9

    Raises:
        ValueError: Si amplitud <= 0
    """
    from .termodinamica import log9_exacto

    amplitud = Fraction(amplitud)
    if amplitud <= 0:
        raise ValueError("La amplitud debe ser positiva")

    return log9_exacto(amplitud) + 9


def energia_sismo_cuadrado(magnitud):
    """
    CUADRADO de la energía de sismo (reformulación canónica).

    Original: E = 9^(3(M+9)/2)
    Reformulado: E² = 9^(3(M+9))

    Args:
        magnitud (Fraction): M_9

    Returns:
        Fraction: E²

    Raises:
        ValueError: Si el exponente no es entero
    """
    magnitud = Fraction(magnitud)
    exponente = 3 * (magnitud + 9)

    if exponente.denominator != 1:
        raise ValueError(
            f"energia_sismo_cuadrado: 3(M+9) = {exponente} no es entero."
        )

    return Fraction(9) ** int(exponente)


def frecuencia_sismo_k(k):
    """
    Frecuencia de sismos (reformulada con k entero).

    Original: f = 40.5 · n · φ₉^(n/324)
    Reformulado: f_k = (81/2) · 324 · k · φ₉^k   con k ∈ ℤ

    donde k = n/324.

    Args:
        k (int): Número entero

    Returns:
        Fraction: Frecuencia exacta
    """
    k = int(k)
    return Fraction(81, 2) * 324 * k * (PHI9 ** k)


def tiempo_viaje(distancia, velocidad=None):
    """
    Tiempo de viaje: t = d / c_s,9.

    Args:
        distancia (Fraction): Distancia
        velocidad (Fraction): Velocidad (default: c_s,9)

    Returns:
        Fraction: Tiempo
    """
    if velocidad is None:
        velocidad = C_S9_GEO

    distancia = Fraction(distancia)
    velocidad = Fraction(velocidad)

    if velocidad == 0:
        raise ValueError("La velocidad no puede ser cero")

    return distancia / velocidad


def ley_snell_sin_theta2(v1, v2, theta1):
    """
    Ley de Snell: sin(θ1)/v1 = sin(θ2)/v2.

    Devuelve sin(θ2), no θ2 (porque θ2 podría no estar en la retícula).

    Args:
        v1 (Fraction): Velocidad en medio 1
        v2 (Fraction): Velocidad en medio 2
        theta1 (int): Ángulo de incidencia (múltiplo de 36°)

    Returns:
        Fraction: sin(θ2)
    """
    v1 = Fraction(v1)
    v2 = Fraction(v2)

    if v1 == 0:
        raise ValueError("v1 no puede ser cero")

    sin_theta1 = sin9(theta1)
    return (v2 / v1) * sin_theta1


# ============================================================
# CAMPO GEOMAGNÉTICO
# ============================================================

def campo_geomagnetico():
    """Campo geomagnético: B_T,9 = 9 μT₉."""
    return Fraction(9)


def momento_dipolar():
    """Momento dipolar: m_T,9 = 9³ Am₉²."""
    return Fraction(9 ** 3)


def tiempo_inversion_geomagnetica():
    """Tiempo entre inversiones: 9⁵ años."""
    return Fraction(9 ** 5)


def declinacion_magnetica_cuadrado(Bx, By):
    """
    CUADRADO de la tangente de la declinación magnética.

    Reformulación canónica (evita arctan):
        tan²(δ) = (By/Bx)²

    Args:
        Bx (Fraction): Componente X
        By (Fraction): Componente Y

    Returns:
        Fraction: tan²(δ)

    Raises:
        ValueError: Si Bx = 0
    """
    Bx = Fraction(Bx)
    By = Fraction(By)

    if Bx == 0:
        raise ValueError("Bx no puede ser cero")

    return (By / Bx) ** 2


# ============================================================
# GEOTERMIA
# ============================================================

def gradiente_geotermico():
    """Gradiente: dT/dz = 1/9 K/km₉."""
    return Fraction(1, 9)


def flujo_geotermico(K, dT_dz=None):
    """
    Flujo geotérmico: q = -K · dT/dz.

    Args:
        K (Fraction): Conductividad térmica
        dT_dz (Fraction): Gradiente (default: 1/9)

    Returns:
        Fraction: Flujo
    """
    if dT_dz is None:
        dT_dz = gradiente_geotermico()

    K = Fraction(K)
    dT_dz = Fraction(dT_dz)

    return -K * dT_dz


def numero_rayleigh(alpha, rho, g, dT, d, kappa, eta):
    """
    Número de Rayleigh: Ra = α·ρ·g·ΔT·d³ / (κ·η).

    Args:
        alpha, rho, g, dT, d, kappa, eta (Fraction)

    Returns:
        Fraction: Ra

    Raises:
        ValueError: Si kappa o eta son cero
    """
    alpha = Fraction(alpha)
    rho = Fraction(rho)
    g = Fraction(g)
    dT = Fraction(dT)
    d = Fraction(d)
    kappa = Fraction(kappa)
    eta = Fraction(eta)

    if kappa == 0 or eta == 0:
        raise ValueError("kappa y eta no pueden ser cero")

    return alpha * rho * g * dT * (d ** 3) / (kappa * eta)


# ============================================================
# GEODESIA
# ============================================================

def distancia_geodesica_cuadrado(dr, r, dtheta):
    """
    CUADRADO de la distancia geodésica helicoidal.

    Reformulación canónica (evita √):
        ds² = dr² + r² · dθ²

    Args:
        dr (Fraction): Diferencial radial
        r (Fraction): Radio
        dtheta (Fraction): Diferencial angular

    Returns:
        Fraction: ds²
    """
    dr = Fraction(dr)
    r = Fraction(r)
    dtheta = Fraction(dtheta)

    return dr ** 2 + r ** 2 * dtheta ** 2


def geoide_constante():
    """Geoide helicoidal: W_9 = constante."""
    return "constante"


# ============================================================
# MAREAS Y ROTACIÓN
# ============================================================

def marea_helicoidal(M_L, d_TL, theta):
    """
    Altura de marea: h = (3/2)·(M_L/M_T)·(R_T⁴/d³)·(3cos²θ - 1).

    Args:
        M_L (Fraction): Masa de la Luna
        d_TL (Fraction): Distancia Tierra-Luna
        theta (int): Ángulo (múltiplo de 36°)

    Returns:
        Fraction: h_marea,9
    """
    M_L = Fraction(M_L)
    d_TL = Fraction(d_TL)

    if d_TL == 0:
        raise ValueError("La distancia no puede ser cero")

    cos_theta = cos9(theta)
    termino_angular = 3 * cos_theta ** 2 - 1

    return (Fraction(3, 2)
            * (M_L / M_T_9)
            * (R_T_9 ** 4 / d_TL ** 3)
            * termino_angular)


def periodo_marea(omega_L=None):
    """
    Período de marea: T = 2π₉ / (Ω_T,9 - Ω_L,9).

    Args:
        omega_L (Fraction): Rotación de la Luna (default: 1/81)

    Returns:
        Fraction: Período

    Raises:
        ValueError: Si Ω_T = Ω_L
    """
    if omega_L is None:
        omega_L = Fraction(1, 81)

    omega_L = Fraction(omega_L)
    diff = OMEGA_T_9 - omega_L

    if diff == 0:
        raise ValueError("Ω_T y Ω_L no pueden ser iguales")

    return 2 * PI9 / diff


def rotacion_terrestre():
    """Rotación terrestre: Ω_T,9 = 1/9 rad/s₉."""
    return OMEGA_T_9


def periodo_rotacion():
    """Período de rotación: T_día = 2π₉/Ω_T,9."""
    return 2 * PI9 / OMEGA_T_9


def tiempo_precesion():
    """Precesión de equinoccios: T = 9⁵ años."""
    return Fraction(9 ** 5)


# ============================================================
# TECTÓNICA DE PLACAS
# ============================================================

def velocidad_placa():
    """Velocidad de placa: v_placa,9 = 9 cm/año₉."""
    return Fraction(9)


def velocidad_subduccion():
    """Velocidad de subducción: 9 cm/año₉."""
    return Fraction(9)


def velocidad_dorsal():
    """Velocidad de dorsal oceánica: 9 cm/año₉."""
    return Fraction(9)


def deriva_continental(k, v0=None):
    """
    Deriva continental: v_cont = v_placa · φ₉^k   con k ∈ ℤ.

    Reformulación canónica (evita t/324 fraccionario).

    Args:
        k (int): Exponente entero
        v0 (Fraction): Velocidad base (default: 9)

    Returns:
        Fraction: Velocidad de deriva
    """
    if v0 is None:
        v0 = velocidad_placa()

    k = int(k)
    v0 = Fraction(v0)

    return v0 * PHI9 ** k


def ciclo_wilson():
    """Ciclo de Wilson: 9⁵ años."""
    return Fraction(9 ** 5)


# ============================================================
# DUALIDAD GEOMÉTRICA
# ============================================================

def radio_plano_9(theta):
    """
    Radio terrestre en modelo plano.

    r(θ) = 9³ · φ₉^(θ/36)

    θ debe ser múltiplo de 36° para que el exponente sea entero.

    Args:
        theta (int): Ángulo (múltiplo de 36°)

    Returns:
        Fraction: Radio

    Raises:
        ValueError: Si theta no es múltiplo de 36
    """
    theta = int(theta)
    if theta % 36 != 0:
        raise ValueError(
            f"radio_plano_9: theta = {theta} no es múltiplo de 36°"
        )

    k = theta // 36
    return R_T_9 * (PHI9 ** k)


def radio_esferico_9(theta, phi=0):
    """
    Radio terrestre en modelo esférico.

    r(θ, φ) = 9³ · φ₉^(θ/36) · φ₉^(φ/324)

    θ debe ser múltiplo de 36° y φ múltiplo de 324°.

    Args:
        theta (int): Ángulo polar (múltiplo de 36°)
        phi (int): Ángulo azimutal (múltiplo de 324°)

    Returns:
        Fraction: Radio
    """
    theta = int(theta)
    phi = int(phi)

    if theta % 36 != 0:
        raise ValueError(f"theta = {theta} no es múltiplo de 36°")
    if phi % 324 != 0:
        raise ValueError(f"phi = {phi} no es múltiplo de 324°")

    k_theta = theta // 36
    k_phi = phi // 324

    return R_T_9 * (PHI9 ** k_theta) * (PHI9 ** k_phi)


# ============================================================
# CONSTANTES GEOFÍSICAS
# ============================================================

def constantes_geofisicas():
    """Diccionario con constantes geofísicas del canon."""
    return {
        "R_T_9": {"valor": str(R_T_9), "descripcion": "Radio terrestre"},
        "M_T_9": {"valor": str(M_T_9), "descripcion": "Masa terrestre"},
        "G_9": {"valor": str(G_9), "descripcion": "Constante gravitacional"},
        "G_T_9": {"valor": str(G_T_9), "descripcion": "Gravedad superficial"},
        "RHO_T_9": {"valor": str(RHO_T_9), "descripcion": "Densidad media"},
        "OMEGA_T_9": {"valor": str(OMEGA_T_9), "descripcion": "Rotación terrestre"},
        "C_S9_GEO": {"valor": str(C_S9_GEO), "descripcion": "Velocidad del sonido"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "R_T_9", "M_T_9", "G_9", "G_T_9", "RHO_T_9",
    "OMEGA_T_9", "C_S9_GEO", "CAPAS_TIERRA",
    # Estructura
    "densidad_media", "gravedad_superficial",
    "radio_terrestre", "masa_terrestre", "capa_a_profundidad",
    # Sismología
    "velocidad_onda_P", "velocidad_onda_S_cuadrado",
    "relacion_vP_vS_cuadrado",
    "magnitud_sismo", "energia_sismo_cuadrado", "frecuencia_sismo_k",
    "tiempo_viaje", "ley_snell_sin_theta2",
    # Geomagnetismo
    "campo_geomagnetico", "momento_dipolar",
    "tiempo_inversion_geomagnetica", "declinacion_magnetica_cuadrado",
    # Geotermia
    "gradiente_geotermico", "flujo_geotermico", "numero_rayleigh",
    # Geodesia
    "distancia_geodesica_cuadrado", "geoide_constante",
    # Mareas
    "marea_helicoidal", "periodo_marea",
    "rotacion_terrestre", "periodo_rotacion", "tiempo_precesion",
    # Tectónica
    "velocidad_placa", "velocidad_subduccion", "velocidad_dorsal",
    "deriva_continental", "ciclo_wilson",
    # Dualidad
    "radio_plano_9", "radio_esferico_9",
    # Constantes
    "constantes_geofisicas",
]