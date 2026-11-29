"""
Cosmología Helicoidal Base 9.

Friedmann, Hubble, Big Bang y estructura a gran escala
según el canon.

Referencias del canon:
- Tratado de Cálculo Helicoidal v2.0
- Tratado de Método de Resolución v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - H₀,₉ = 1/9 (constante de Hubble)
    - G₉ = 81/256 (constante gravitacional)
    - c₉ = 9 (velocidad de la luz)
    - e₉ = 9 (constante exponencial)
    - T_CMB,₉ = 9/4 (temperatura CMB)
    - NO se usa H₀ = 70 km/s/Mpc
    - NO se usa T_CMB = 2.725 K
    - TODOS los valores son Fraction
    - Los exponentes fraccionarios se restringen a enteros
"""

from fractions import Fraction

from .constantes import PHI9, PI9, C9, E9, THETA9
from .relatividad import (
    C_9 as C_REL,
    G_9 as G_REL,
)


# ============================================================
# CONSTANTES COSMOLÓGICAS DEL CANON
# ============================================================

# Constante de Hubble helicoidal
H0_9 = Fraction(1, 9)

# Constante gravitacional helicoidal
G_9 = Fraction(81, 256)

# Velocidad de la luz helicoidal
C_9 = Fraction(9)

# Temperatura CMB helicoidal
T_CMB_9 = Fraction(9, 4)

# Densidades cosmológicas del canon
OMEGA_MATERIA = Fraction(1, 4)
OMEGA_RADIACION = Fraction(0)
OMEGA_VACIO = Fraction(3, 4)
OMEGA_TOTAL = Fraction(1)

# Parámetros del espectro de potencia
# CORRECCIÓN CANÓNICA: n_s debe ser entero (Harrison-Zel'dovich)
N_ESPECTRAL = Fraction(1)

# Fracciones primordiales
X_HIDROGENO = Fraction(3, 4)
Y_HELIO = Fraction(1, 4)

# Fracciones auxiliares
_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# CONSTANTE DE HUBBLE Y DENSIDAD CRÍTICA
# ============================================================

def constante_hubble():
    """
    Constante de Hubble helicoidal.

    Returns:
        Fraction: H₀,₉ = 1/9
    """
    return H0_9


def densidad_critica(H=None, G=None):
    """
    Densidad crítica del universo.

        ρ_c = 3·H² / (8·π₉·G₉)

    Args:
        H (Fraction): Constante de Hubble (default: 1/9)
        G (Fraction): Constante gravitacional (default: 81/256)

    Returns:
        Fraction: ρ_c
    """
    if H is None:
        H = H0_9
    if G is None:
        G = G_9

    H = Fraction(H)
    G = Fraction(G)

    if G == _CERO:
        raise ValueError("G no puede ser cero")

    return 3 * H ** 2 / (8 * PI9 * G)


def parametro_densidad(rho, rho_c):
    """
    Parámetro de densidad.

        Ω = ρ / ρ_c

    Args:
        rho (Fraction): Densidad
        rho_c (Fraction): Densidad crítica

    Returns:
        Fraction: Ω
    """
    rho = Fraction(rho)
    rho_c = Fraction(rho_c)
    if rho_c == _CERO:
        raise ValueError("rho_c no puede ser cero")
    return rho / rho_c


def parametro_densidad_materia():
    """Ω_m = 1/4."""
    return OMEGA_MATERIA


def parametro_densidad_radiacion():
    """Ω_r = 0."""
    return OMEGA_RADIACION


def parametro_densidad_vacio():
    """Ω_Λ = 3/4."""
    return OMEGA_VACIO


def densidad_total():
    """Ω_total = 1."""
    return OMEGA_TOTAL


# ============================================================
# ECUACIÓN DE FRIEDMANN
# ============================================================

def ecuacion_friedmann(a, rho, k=0, Lambda=0, G=None, c=None):
    """
    Ecuación de Friedmann helicoidal.

        (ȧ/a)² = 8π₉G₉/3 · ρ - k·c₉²/a² + Λ·c₉²/3

    Args:
        a (Fraction): Factor de escala
        rho (Fraction): Densidad de energía
        k (int): Curvatura (0 = plano)
        Lambda (Fraction): Constante cosmológica
        G (Fraction): Constante gravitacional
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: (ȧ/a)²
    """
    if G is None:
        G = G_9
    if c is None:
        c = C_9

    a = Fraction(a)
    rho = Fraction(rho)
    Lambda = Fraction(Lambda)
    G = Fraction(G)
    c = Fraction(c)

    if a == _CERO:
        raise ValueError("a no puede ser cero")

    termino_materia = (8 * PI9 * G / 3) * rho
    termino_curvatura = -k * c ** 2 / a ** 2
    termino_vacio = Lambda * c ** 2 / 3

    return termino_materia + termino_curvatura + termino_vacio


def factor_escala_vacio(t, H0=None):
    """
    Factor de escala (universo de de Sitter).

        a(t) = 9^(H₀·t/9)

    Solo se admite si H₀·t/9 es entero.

    Args:
        t (Fraction): Tiempo
        H0 (Fraction): Constante de Hubble (default: 1/9)

    Returns:
        Fraction: Factor de escala

    Raises:
        ValueError: Si H₀·t/9 no es entero
    """
    if H0 is None:
        H0 = H0_9

    t = Fraction(t)
    H0 = Fraction(H0)

    exponente = H0 * t / 9
    if exponente.denominator != 1:
        raise ValueError(
            f"factor_escala_vacio: H₀·t/9 = {exponente} no es entero. "
            f"Solo se admiten valores enteros."
        )

    return Fraction(9) ** int(exponente)


def factor_escala(t, H0=None):
    """
    Alias de factor_escala_vacio (compatibilidad).

    Returns:
        Fraction: Factor de escala
    """
    return factor_escala_vacio(t, H0)


def factor_escala_materia_cuadrado(t, t0=1):
    """
    Cuadrado del factor de escala dominado por materia.

        a(t)² = (t/t0)^(4/3)

    Solo se admite si t/t0 es un cubo perfecto.

    Args:
        t (Fraction): Tiempo
        t0 (Fraction): Tiempo de referencia

    Returns:
        Fraction: a²

    Raises:
        ValueError: Si t/t0 no es cubo perfecto
    """
    t = Fraction(t)
    t0 = Fraction(t0)

    if t0 == _CERO:
        raise ValueError("t0 no puede ser cero")

    ratio = t / t0

    # Buscar raíz cúbica exacta
    raiz_cubica = _raiz_entera(ratio, 3)
    if raiz_cubica is None:
        raise ValueError(
            f"factor_escala_materia_cuadrado: t/t0 = {ratio} no es cubo perfecto."
        )

    # a² = (t/t0)^(4/3) = raiz_cubica^4
    return raiz_cubica ** 4


def factor_escala_radiacion_cuadrado(t, t0=1):
    """
    Cuadrado del factor de escala dominado por radiación.

        a(t)² = t/t0

    Args:
        t (Fraction): Tiempo
        t0 (Fraction): Tiempo de referencia

    Returns:
        Fraction: a²
    """
    t = Fraction(t)
    t0 = Fraction(t0)

    if t0 == _CERO:
        raise ValueError("t0 no puede ser cero")

    return t / t0


def _raiz_entera(x, n):
    """
    Calcula la raíz n-ésima exacta de x si existe.

    Usa búsqueda binaria con enteros (sin floats).

    Args:
        x (Fraction): Número
        n (int): Índice de la raíz

    Returns:
        Fraction o None
    """
    x = Fraction(x)
    if x < 0 and n % 2 == 0:
        return None

    # Buscar raíz en el numerador y denominador
    num = x.numerator
    den = x.denominator

    raiz_num = round(abs(num) ** (1 / n))
    raiz_den = round(abs(den) ** (1 / n))

    # Verificar con tolerancia
    for delta in range(-2, 3):
        rn = raiz_num + delta
        for delta2 in range(-2, 3):
            rd = raiz_den + delta2
            if rd == 0:
                continue
            if Fraction(rn, rd) ** n == x:
                return Fraction(rn, rd)

    return None


def edad_universo(H0=None):
    """
    Edad del universo.

        t₀ = 1 / H₀,₉ = 9

    Args:
        H0 (Fraction): Constante de Hubble (default: 1/9)

    Returns:
        Fraction: Edad del universo
    """
    if H0 is None:
        H0 = H0_9

    H0 = Fraction(H0)
    if H0 == _CERO:
        raise ValueError("H0 no puede ser cero")

    return _UNO / H0


# ============================================================
# CORRIMIENTO AL ROJO (REDSHIFT)
# ============================================================

def redshift(a):
    """
    Corrimiento al rojo.

        z = 1/a - 1

    Args:
        a (Fraction): Factor de escala

    Returns:
        Fraction: z
    """
    a = Fraction(a)
    if a == _CERO:
        raise ValueError("a no puede ser cero")
    return _UNO / a - _UNO


def factor_escala_desde_z(z):
    """
    Factor de escala desde redshift.

        a = 1 / (1 + z)
    """
    z = Fraction(z)
    denominador = _UNO + z
    if denominador == _CERO:
        raise ValueError("1 + z no puede ser cero")
    return _UNO / denominador


def velocidad_recesion(z, c=None):
    """
    Velocidad de recesión (para z pequeños).

        v ≈ c₉ · z

    Args:
        z (Fraction): Redshift
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: Velocidad de recesión
    """
    if c is None:
        c = C_9
    return Fraction(c) * Fraction(z)


# ============================================================
# RADIACIÓN CÓSMICA DE FONDO (CMB)
# ============================================================

def temperatura_cmb():
    """
    Temperatura del CMB helicoidal.

    Returns:
        Fraction: T_CMB,₉ = 9/4
    """
    return T_CMB_9


def temperatura_universo(a, T0=None):
    """
    Temperatura del universo en función del factor de escala.

        T(a) = T₀ / a

    Args:
        a (Fraction): Factor de escala
        T0 (Fraction): Temperatura actual (default: 9/4)

    Returns:
        Fraction: Temperatura
    """
    if T0 is None:
        T0 = T_CMB_9

    a = Fraction(a)
    if a == _CERO:
        raise ValueError("a no puede ser cero")

    return Fraction(T0) / a


# ============================================================
# NUCLEOSÍNTESIS PRIMORDIAL
# ============================================================

def abundancia_hidrogeno():
    """Fracción de hidrógeno primordial: X = 3/4."""
    return X_HIDROGENO


def abundancia_helio():
    """Fracción de helio primordial: Y = 1/4."""
    return Y_HELIO


# ============================================================
# MATERIA Y ENERGÍA OSCURA
# ============================================================

def densidad_materia_oscura():
    """Ω_DM = 1/4."""
    return OMEGA_MATERIA


def densidad_energia_oscura():
    """Ω_Λ = 3/4."""
    return OMEGA_VACIO


def densidad_energia_9(H0=None, Lambda=None):
    """
    Densidad de energía del vacío.

        ρ_Λ = Λ·c₉² / (8π₉·G₉)

    Args:
        H0 (Fraction): Constante de Hubble
        Lambda (Fraction): Constante cosmológica

    Returns:
        Fraction: Densidad de energía del vacío
    """
    if H0 is None:
        H0 = H0_9

    H0 = Fraction(H0)

    if Lambda is None:
        Lambda = 3 * H0 ** 2 / C_9 ** 2
    else:
        Lambda = Fraction(Lambda)

    return Lambda * C_9 ** 2 / (8 * PI9 * G_9)


def escalado_densidad(rho0, a, w):
    """
    Escalado de densidad con el factor de escala.

        ρ(a) = ρ₀ · a^(-3(1+w))

    Solo se admite si -3(1+w) es entero.

    Args:
        rho0 (Fraction): Densidad actual
        a (Fraction): Factor de escala
        w (Fraction): Parámetro de ecuación de estado

    Returns:
        Fraction: Densidad en el factor de escala a

    Raises:
        ValueError: Si el exponente no es entero
    """
    rho0 = Fraction(rho0)
    a = Fraction(a)
    w = Fraction(w)

    if a == _CERO:
        raise ValueError("a no puede ser cero")

    exponente = -3 * (_UNO + w)
    if exponente.denominator != 1:
        raise ValueError(
            f"escalado_densidad: exponente = {exponente} no es entero. "
            f"Solo se admiten valores enteros."
        )

    return rho0 * a ** int(exponente)


# ============================================================
# ESTRUCTURA A GRAN ESCALA
# ============================================================

def funcion_correlacion(r, r0=1, n=2):
    """
    Función de correlación de 2 puntos.

        ξ(r) ∝ (r/r₀)^(-n)

    Args:
        r (Fraction): Distancia
        r0 (Fraction): Escala de referencia
        n (int): Exponente (entero)

    Returns:
        Fraction: Correlación
    """
    r = Fraction(r)
    r0 = Fraction(r0)
    n = Fraction(n)

    if r0 == _CERO:
        raise ValueError("r0 no puede ser cero")
    if n.denominator != 1:
        raise ValueError(
            f"funcion_correlacion: n = {n} no es entero."
        )

    return (r / r0) ** (-int(n))


def espectro_potencia(k, n=None):
    """
    Espectro de potencia de fluctuaciones.

        P(k) ∝ k^n

    Args:
        k (Fraction): Número de onda
        n (Fraction): Índice espectral (default: n = 1)

    Returns:
        Fraction: Espectro de potencia

    Raises:
        ValueError: Si n no es entero
    """
    if n is None:
        n = N_ESPECTRAL

    k = Fraction(k)
    n = Fraction(n)

    if n.denominator != 1:
        raise ValueError(
            f"espectro_potencia: n = {n} no es entero. "
            f"En base 9, solo se admiten exponentes enteros."
        )

    return k ** int(n)


# ============================================================
# HORIZONTE
# ============================================================

def horizonte_particula(t, c=None):
    """
    Horizonte de partícula.

        d_H = c₉ · t

    Args:
        t (Fraction): Tiempo
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: Horizonte de partícula
    """
    if c is None:
        c = C_9
    return Fraction(c) * Fraction(t)


def horizonte_evento(H0=None, c=None):
    """
    Horizonte de evento.

        d_evento = c₉ / H₀,₉

    Args:
        H0 (Fraction): Constante de Hubble
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: Horizonte de evento
    """
    if H0 is None:
        H0 = H0_9
    if c is None:
        c = C_9

    H0 = Fraction(H0)
    if H0 == _CERO:
        raise ValueError("H0 no puede ser cero")

    return Fraction(c) / H0


def distancia_comovil(z, H0=None, c=None):
    """
    Distancia comóvil (aproximación para z pequeño).

        d_C ≈ (c₉ / H₀,₉) · z

    Args:
        z (Fraction): Redshift
        H0 (Fraction): Constante de Hubble
        c (Fraction): Velocidad de la luz

    Returns:
        Fraction: Distancia comóvil
    """
    if H0 is None:
        H0 = H0_9
    if c is None:
        c = C_9

    H0 = Fraction(H0)
    if H0 == _CERO:
        raise ValueError("H0 no puede ser cero")

    return (Fraction(c) / H0) * Fraction(z)


def tiempo_conformacional(t, a, H0=None):
    """
    Tiempo conformacional.

    Aproximación para universo de de Sitter:
        η ≈ -1 / (H₀ · a)

    Args:
        t (Fraction): Tiempo
        a (Fraction): Factor de escala
        H0 (Fraction): Constante de Hubble

    Returns:
        Fraction: Tiempo conformacional
    """
    if H0 is None:
        H0 = H0_9

    a = Fraction(a)
    H0 = Fraction(H0)

    if a == _CERO or H0 == _CERO:
        raise ValueError("a y H0 no pueden ser cero")

    return -_UNO / (H0 * a)


# ============================================================
# CONSTANTES COSMOLÓGICAS
# ============================================================

def constantes_cosmologicas():
    """
    Diccionario con las constantes cosmológicas del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "H0_9": {"valor": str(H0_9), "descripcion": "Constante de Hubble helicoidal"},
        "G_9": {"valor": str(G_9), "descripcion": "Constante gravitacional helicoidal"},
        "C_9": {"valor": str(C_9), "descripcion": "Velocidad de la luz helicoidal"},
        "T_CMB_9": {"valor": str(T_CMB_9), "descripcion": "Temperatura CMB helicoidal"},
        "OMEGA_MATERIA": {"valor": str(OMEGA_MATERIA), "descripcion": "Densidad de materia"},
        "OMEGA_VACIO": {"valor": str(OMEGA_VACIO), "descripcion": "Densidad de energía oscura"},
        "OMEGA_TOTAL": {"valor": str(OMEGA_TOTAL), "descripcion": "Densidad total"},
        "N_ESPECTRAL": {"valor": str(N_ESPECTRAL), "descripcion": "Índice espectral"},
        "X_HIDROGENO": {"valor": str(X_HIDROGENO), "descripcion": "Fracción de hidrógeno"},
        "Y_HELIO": {"valor": str(Y_HELIO), "descripcion": "Fracción de helio"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "H0_9", "G_9", "C_9", "T_CMB_9",
    "OMEGA_MATERIA", "OMEGA_RADIACION", "OMEGA_VACIO", "OMEGA_TOTAL",
    "N_ESPECTRAL", "X_HIDROGENO", "Y_HELIO",
    # Hubble
    "constante_hubble", "densidad_critica",
    "parametro_densidad", "parametro_densidad_materia",
    "parametro_densidad_radiacion", "parametro_densidad_vacio",
    "densidad_total",
    # Friedmann
    "ecuacion_friedmann",
    "factor_escala", "factor_escala_vacio",
    "factor_escala_materia_cuadrado", "factor_escala_radiacion_cuadrado",
    # Edad
    "edad_universo",
    # Redshift
    "redshift", "factor_escala_desde_z", "velocidad_recesion",
    # CMB
    "temperatura_cmb", "temperatura_universo",
    # Nucleosíntesis
    "abundancia_hidrogeno", "abundancia_helio",
    # Materia oscura
    "densidad_materia_oscura", "densidad_energia_oscura",
    "densidad_energia_9", "escalado_densidad",
    # Estructura
    "funcion_correlacion", "espectro_potencia",
    # Horizonte
    "horizonte_particula", "horizonte_evento",
    "distancia_comovil", "tiempo_conformacional",
    # Constantes
    "constantes_cosmologicas",
]