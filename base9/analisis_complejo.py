"""
Análisis Complejo Helicoidal Base 9.

Números complejos, funciones holomorfas, integrales de contorno
según el canon.

Referencias del canon:
- Tratado de Análisis Complejo Helicoidal (derivado del Código Fuente)
- Tratado de Trigonometría Helicoidal v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - π₉ = 256/81
    - φ₉ = 16/9
    - e₉ = 9
    - Θ₉ = 324° (ángulo pleno)
    - log₉ en lugar de ln
    - TODOS los valores son Fraction
    - NO se usa π euclidiano, e euclidiano, math.atan2, math.cosh

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba math.atan2, math.cosh, math.sinh, math.log, floats
    - Ahora: usa Fraction, retícula de 36°, pares (x, y) con Fraction
    - modulo_complejo → modulo_complejo_cuadrado
    - sin_complejo y cos_complejo eliminadas (usan cosh/sinh)
    - serie_laurent eliminada (numérica)
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, E9, U9
from .trigonometria import sin9, cos9
from .calculo import factor_radial
from .termodinamica import log9_exacto


# ============================================================
# CONSTANTES DEL CANON
# ============================================================

# Constante exponencial
E9_AC = Fraction(9)

# Fracciones auxiliares
_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# NÚMEROS COMPLEJOS (como pares de Fraction)
# ============================================================

def suma_compleja(z1, z2):
    """Suma de dos números complejos."""
    return (Fraction(z1[0]) + Fraction(z2[0]),
            Fraction(z1[1]) + Fraction(z2[1]))


def resta_compleja(z1, z2):
    """Resta de dos números complejos."""
    return (Fraction(z1[0]) - Fraction(z2[0]),
            Fraction(z1[1]) - Fraction(z2[1]))


def producto_complejo(z1, z2):
    """Producto de dos números complejos."""
    a, b = Fraction(z1[0]), Fraction(z1[1])
    c, d = Fraction(z2[0]), Fraction(z2[1])
    return (a * c - b * d, a * d + b * c)


def division_compleja(z1, z2):
    """División de dos números complejos."""
    a, b = Fraction(z1[0]), Fraction(z1[1])
    c, d = Fraction(z2[0]), Fraction(z2[1])
    den = c ** 2 + d ** 2
    if den == _CERO:
        raise ValueError("División por cero")
    return ((a * c + b * d) / den, (b * c - a * d) / den)


def modulo_complejo_cuadrado(z):
    """
    Cuadrado del módulo de un número complejo.

    |z|² = x² + y²
    """
    x, y = Fraction(z[0]), Fraction(z[1])
    return x ** 2 + y ** 2


def conjugado_complejo(z):
    """Conjugado de un número complejo."""
    return (Fraction(z[0]), -Fraction(z[1]))


def argumento_reticula(z):
    """
    Argumento de un número complejo en la retícula.

    Solo se admiten z con argumento múltiplo de 36°.

    Args:
        z (tuple): (x, y) con Fraction

    Returns:
        Fraction: Argumento en grados

    Raises:
        ValueError: Si el argumento no está en la retícula
    """
    x, y = Fraction(z[0]), Fraction(z[1])

    if x == _CERO and y == _CERO:
        raise ValueError("El argumento de 0 no está definido")

    # Buscar el ángulo en la retícula que corresponde
    for theta in range(0, 324, int(U9)):
        cos_t = cos9(theta)
        sin_t = sin9(theta)
        # Verificar si (x, y) es múltiplo de (cos_t, sin_t)
        if cos_t == _CERO:
            if x == _CERO and (y > _CERO) == (sin_t > _CERO):
                return Fraction(theta)
        elif sin_t == _CERO:
            if y == _CERO and (x > _CERO) == (cos_t > _CERO):
                return Fraction(theta)
        else:
            if cos_t != _CERO and x / cos_t == y / sin_t:
                return Fraction(theta)

    raise ValueError(
        f"El argumento de {z} no está en la retícula de 36°"
    )


def forma_polar_cuadrado(z):
    """
    Forma polar al cuadrado (|z|², θ).

    Args:
        z (tuple): (x, y) con Fraction

    Returns:
        tuple[Fraction]: (|z|², θ)
    """
    return (modulo_complejo_cuadrado(z), argumento_reticula(z))


# ============================================================
# FUNCIONES HOLOMORFAS (discretas)
# ============================================================

def derivada_compleja(f, z, n_pasos=1):
    """
    Derivada compleja discreta.

        f'(z) ≈ [f(z+h) - f(z)] / h

    con h = n_pasos · 36.

    Args:
        f (callable): Función f(z) → tuple[Fraction]
        z (tuple): Punto de evaluación
        n_pasos (int): Número de pasos

    Returns:
        tuple[Fraction]: f'(z)
    """
    h = Fraction(n_pasos * U9)
    z1 = (Fraction(z[0]) + h, Fraction(z[1]))
    f_z1 = f(z1)
    f_z = f(z)

    return ((Fraction(f_z1[0]) - Fraction(f_z[0])) / h,
            (Fraction(f_z1[1]) - Fraction(f_z[1])) / h)


def es_holomorfa(f, z, n_pasos=1):
    """
    Verifica si f es holomorfa en z (Cauchy-Riemann discreto).

    ∂u/∂x = ∂v/∂y,   ∂u/∂y = -∂v/∂x

    Args:
        f (callable): Función
        z (tuple): Punto de evaluación
        n_pasos (int): Número de pasos

    Returns:
        bool: True si f es holomorfa
    """
    h = Fraction(n_pasos * U9)

    z_x = (Fraction(z[0]) + h, Fraction(z[1]))
    z_y = (Fraction(z[0]), Fraction(z[1]) + h)

    f_x = f(z_x)
    f_y = f(z_y)
    f_z = f(z)

    u_x = (Fraction(f_x[0]) - Fraction(f_z[0])) / h
    v_x = (Fraction(f_x[1]) - Fraction(f_z[1])) / h
    u_y = (Fraction(f_y[0]) - Fraction(f_z[0])) / h
    v_y = (Fraction(f_y[1]) - Fraction(f_z[1])) / h

    return u_x == v_y and u_y == -v_x


# ============================================================
# INTEGRALES DE CONTORNO (retícula discreta)
# ============================================================

def integral_contorno_circulo(f, centro=(0, 0), radio=1, n_pasos=None):
    """
    Integral de contorno ∮ f(z) dz a lo largo de un círculo.

    En el canon, el círculo se parametriza con la retícula de 36°.

    Args:
        f (callable): Función a integrar
        centro (tuple): Centro del círculo
        radio (Fraction): Radio
        n_pasos (int): Número de puntos (por defecto: 9)

    Returns:
        tuple[Fraction]: Resultado de la integral (parte real, imaginaria)
    """
    if n_pasos is None:
        n_pasos = 9

    cx, cy = Fraction(centro[0]), Fraction(centro[1])
    radio = Fraction(radio)

    zs = []
    dzs = []

    for i in range(n_pasos):
        theta = i * U9  # Múltiplos de 36°
        cos_t = cos9(theta)
        sin_t = sin9(theta)

        z = (cx + radio * cos_t, cy + radio * sin_t)
        dz = (-radio * sin_t, radio * cos_t)

        zs.append(z)
        dzs.append(dz)

    suma = (_CERO, _CERO)
    for i in range(n_pasos):
        fz = f(zs[i])
        dz = dzs[i]

        suma = (
            suma[0] + Fraction(fz[0]) * dz[0] - Fraction(fz[1]) * dz[1],
            suma[1] + Fraction(fz[0]) * dz[1] + Fraction(fz[1]) * dz[0],
        )

    # El paso ya está incorporado en la retícula
    return suma


# ============================================================
# FUNCIONES ESPECÍFICAS
# ============================================================

def exp_complejo(z, k=1):
    """
    Exponencial compleja helicoidal.

        9^z = 9^x · (cos₉(y) + i·sin₉(y))

    Solo se admite si x y y están en la retícula.

    Args:
        z (tuple): (x, y) con x, y múltiplos de 36
        k (int): Exponente entero adicional

    Returns:
        tuple[Fraction]: 9^z

    Raises:
        ValueError: Si x o y no están en la retícula
    """
    x, y = Fraction(z[0]), Fraction(z[1])

    if x.denominator != 1 or int(x) % U9 != 0:
        raise ValueError(f"x = {x} no es múltiplo de 36°")

    if y.denominator != 1 or int(y) % U9 != 0:
        raise ValueError(f"y = {y} no es múltiplo de 36°")

    x_int = int(x) // U9
    y_mod = int(y) % 324

    e_x = Fraction(9) ** (x_int + int(k))
    cos_y = cos9(y_mod)
    sin_y = sin9(y_mod)

    return (e_x * cos_y, e_x * sin_y)


def log_complejo(z):
    """
    Logaritmo complejo helicoidal.

        log₉(z) = log₉|z| + i·arg₉(z)

    Solo se admite si |z|² es potencia de 9 y el argumento está en la retícula.

    Args:
        z (tuple): (x, y)

    Returns:
        tuple[Fraction]: (log₉|z|, θ)
    """
    r2 = modulo_complejo_cuadrado(z)
    theta = argumento_reticula(z)

    if r2 == _CERO:
        raise ValueError("log₉(0) indefinido")

    log_r = log9_exacto(r2) / 2  # log₉|z| = (1/2)·log₉|z|²

    return (log_r, theta)


def euler_formula(theta):
    """
    Fórmula de Euler helicoidal.

        e₉^(iθ) = cos₉(θ) + i·sin₉(θ)

    Args:
        theta (int): Ángulo en grados (múltiplo de 36)

    Returns:
        tuple[Fraction]: (cos₉(θ), sin₉(θ))

    Raises:
        ValueError: Si theta no es múltiplo de 36
    """
    theta = int(theta)
    if theta % U9 != 0:
        raise ValueError(
            f"theta = {theta} no es múltiplo de u₉ = 36°"
        )

    theta_mod = theta % 324
    return (cos9(theta_mod), sin9(theta_mod))


# ============================================================
# RESIDUOS Y SERIES
# ============================================================

def residuo(f, polo, radio=Fraction(1, 100), n_pasos=None):
    """
    Residuo de f en un polo.

        Res(f, z₀) = (1/2π₉i) ∮ f(z) dz

    Args:
        f (callable): Función con polo
        polo (tuple): Posición del polo
        radio (Fraction): Radio pequeño alrededor del polo
        n_pasos (int): Puntos de integración

    Returns:
        tuple[Fraction]: Residuo (parte real, imaginaria)
    """
    integral = integral_contorno_circulo(f, centro=polo, radio=radio, n_pasos=n_pasos)

    # Dividir por 2π₉ i
    dos_pi_9 = 2 * PI9
    # 1/(2π₉i) = -i/(2π₉)
    return (integral[1] / dos_pi_9, -integral[0] / dos_pi_9)


def teorema_residuos(f, polos, radio=Fraction(1, 100), n_pasos=None):
    """
    Teorema de los residuos.

        ∮ f(z) dz = 2π₉i · Σ Res(f, zₖ)

    Args:
        f (callable): Función
        polos (list): Lista de polos
        radio (Fraction): Radio alrededor de cada polo
        n_pasos (int): Puntos de integración

    Returns:
        tuple[Fraction]: Suma de residuos × 2π₉i
    """
    suma_res = (_CERO, _CERO)
    for polo in polos:
        r = residuo(f, polo, radio, n_pasos)
        suma_res = (suma_res[0] + r[0], suma_res[1] + r[1])

    # Multiplicar por 2π₉i
    dos_pi_9 = 2 * PI9
    return (-dos_pi_9 * suma_res[1], dos_pi_9 * suma_res[0])


# ============================================================
# CONSTANTES DEL ANÁLISIS COMPLEJO
# ============================================================

def constantes_analisis_complejo():
    """
    Diccionario con constantes del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "E9_AC": {"valor": str(E9_AC), "descripcion": "Constante exponencial"},
        "I_9": {"valor": "i", "descripcion": "Unidad imaginaria"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "π helicoidal"},
        "THETA9": {"valor": "324°", "descripcion": "Ángulo pleno"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "E9_AC",
    # Números complejos
    "suma_compleja", "resta_compleja", "producto_complejo",
    "division_compleja", "modulo_complejo_cuadrado", "conjugado_complejo",
    "argumento_reticula", "forma_polar_cuadrado",
    # Holomorfas
    "derivada_compleja", "es_holomorfa",
    # Integrales
    "integral_contorno_circulo",
    # Funciones
    "exp_complejo", "log_complejo",
    # Euler
    "euler_formula",
    # Residuos
    "residuo", "teorema_residuos",
    # Constantes
    "constantes_analisis_complejo",
]