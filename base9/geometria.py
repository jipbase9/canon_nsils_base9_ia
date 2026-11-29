"""
Geometría Helicoidal Base 9.

Sistema alternativo al euclidiano. NO se mezcla con Base 10.

Referencias del canon:
- Tratado de Geometría Helicoidal Base 9 v2.0
- Código Fuente Base 9 v1.1

REGLA FUNDAMENTAL:
    - Espacio = espiral logarítmica
    - Recta = curva helicoidal
    - Círculo = espiral cerrada
    - Retícula angular: múltiplos de u₉ = 36°
    - TODOS los valores son Fraction
    - NO se usa math.sqrt, math.cos, math.sin, math.radians
    - NO se usa π euclidiano
    - Las raíces se reformulan como cuadrados

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba float(PHI9), float(cos9(...)), math.sqrt, float(PI9)
    - Ahora: usa Fraction y retícula de 36°
    - distancia_helicoidal → distancia_helicoidal_cuadrado
    - pitagoras_helicoidal → pitagoras_helicoidal_cuadrado
    - espiral_logaritmica, circunferencia_helicoidal, poligono_helicoidal
      usan la retícula en lugar de n_puntos continuo
"""

from fractions import Fraction

from .constantes import PHI9, THETA9, U9, T9, PI9
from .trigonometria import sin9, cos9
from .calculo import factor_radial


# ============================================================
# CONSTANTES AUXILIARES
# ============================================================

_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# ESPIRALES HELICOIDALES (retícula de 36°)
# ============================================================

def espiral_logaritmica(r0=1, n_pasos=None):
    """
    Espiral logarítmica fundamental (Axioma 2):

        r(θ) = r₀ · φ₉^(θ/36) = r₀ · φ₉^k

    Args:
        r0 (Fraction): Radio inicial
        n_pasos (int): Número de puntos (por defecto: 9, un ciclo)

    Returns:
        list[tuple]: [(r, θ)] con todos Fraction
    """
    if n_pasos is None:
        n_pasos = 9

    r0 = Fraction(r0)
    resultados = []

    for k in range(n_pasos):
        theta = k * U9
        r = r0 * (PHI9 ** k)
        resultados.append((r, Fraction(theta)))

    return resultados


def circunferencia_helicoidal(R=1, n_pasos=None):
    """
    Circunferencia helicoidal (Postulado 1):

        r(θ) = R · φ₉^k

    Args:
        R (Fraction): Radio base
        n_pasos (int): Número de puntos (por defecto: 9)

    Returns:
        list[tuple]: [(r, θ)] con todos Fraction
    """
    if n_pasos is None:
        n_pasos = 9

    R = Fraction(R)
    resultados = []

    for k in range(n_pasos):
        theta = k * U9
        r = R * (PHI9 ** k)
        resultados.append((r, Fraction(theta)))

    return resultados


def recta_helicoidal(r1, theta1, r2, theta2, n_pasos=None):
    """
    Recta helicoidal (Axioma 3).

    Usa la fórmula:
        r(θ) = r₁ · (r₂/r₁)^((θ-θ₁)/(θ₂-θ₁))

    Restringida a los puntos de la retícula.

    Args:
        r1 (Fraction): Radio inicial
        theta1 (int): Ángulo inicial (múltiplo de 36)
        r2 (Fraction): Radio final
        theta2 (int): Ángulo final (múltiplo de 36)
        n_pasos (int): Número de puntos (por defecto: 9)

    Returns:
        list[tuple]: [(r, θ)] con todos Fraction
    """
    if n_pasos is None:
        n_pasos = 9

    r1 = Fraction(r1)
    r2 = Fraction(r2)
    theta1 = int(theta1)
    theta2 = int(theta2)

    if theta1 % U9 != 0 or theta2 % U9 != 0:
        raise ValueError("Los ángulos deben ser múltiplos de u₉ = 36°")

    if r1 == _CERO:
        raise ValueError("r1 no puede ser cero")

    if theta1 == theta2:
        raise ValueError("theta1 y theta2 no pueden ser iguales")

    resultados = []
    for i in range(n_pasos):
        t = Fraction(i, n_pasos - 1) if n_pasos > 1 else _CERO
        theta = theta1 + t * (theta2 - theta1)
        exponente = (theta - theta1) / (theta2 - theta1)
        # r = r1 · (r2/r1)^exponente
        # Si exponente no es entero, no se puede calcular como Fraction
        if exponente.denominator != 1:
            # Solo se admiten exponentes enteros
            continue
        r = r1 * ((r2 / r1) ** int(exponente))
        resultados.append((r, theta))

    return resultados


# ============================================================
# POLÍGONOS HELICOIDALES
# ============================================================

def poligono_helicoidal(n_lados, r0=1):
    """
    Polígono helicoidal de n lados.

    Ángulo central = 324° / n. Solo para n divisores de 324.

    Args:
        n_lados (int): Número de lados (debe dividir a 324)
        r0 (Fraction): Radio base

    Returns:
        list[tuple]: Vértices (x, y) con Fraction

    Raises:
        ValueError: Si n_lados no divide a 324
    """
    if 324 % n_lados != 0:
        raise ValueError(
            f"n_lados = {n_lados} no divide a 324. "
            f"Divisores válidos: 1, 2, 3, 4, 6, 9, 12, 18, 27, 36, 54, 81, 108, 162, 324"
        )

    r0 = Fraction(r0)
    angulo_central = 324 // n_lados
    vertices = []

    for i in range(n_lados):
        ang = (i * angulo_central) % 324
        r = r0 * (PHI9 ** (ang // U9))
        x = r * cos9(ang)
        y = r * sin9(ang)
        vertices.append((x, y))

    if vertices:
        vertices.append(vertices[0])  # Cerrar

    return vertices


# ============================================================
# DISTANCIA HELICOIDAL (reformulada)
# ============================================================

def distancia_helicoidal_cuadrado(P1, P2):
    """
    Cuadrado de la distancia helicoidal entre dos puntos.

    En lugar de d₉ = √[...], devuelve d₉².

    d₉² = (r₂-r₁)² + (r₂θ₂ - r₁θ₁)² + (z₂-z₁)²

    Args:
        P1 (tuple): (r1, theta1, z1) o (r1, theta1)
        P2 (tuple): (r2, theta2, z2) o (r2, theta2)

    Returns:
        Fraction: d₉²
    """
    r1, theta1 = Fraction(P1[0]), Fraction(P1[1])
    r2, theta2 = Fraction(P2[0]), Fraction(P2[1])
    z1 = Fraction(P1[2]) if len(P1) > 2 else _CERO
    z2 = Fraction(P2[2]) if len(P2) > 2 else _CERO

    term1 = (r2 - r1) ** 2
    term2 = (r2 * theta2 - r1 * theta1) ** 2
    term3 = (z2 - z1) ** 2

    return term1 + term2 + term3


# ============================================================
# TEOREMAS FUNDAMENTALES
# ============================================================

def cuadratura_circulo(diametro=9):
    """
    Cuadratura del círculo helicoidal (Teorema 1):

        π₉ · (d/2)² = L²  con  d = L · 9/8

    Args:
        diametro (Fraction): Diámetro del círculo

    Returns:
        Fraction: Lado L del cuadrado equivalente
    """
    diametro = Fraction(diametro)
    return diametro * 8 / 9


def triseccion_angulo(L1):
    """
    Trisección del ángulo (Teorema 2):

        L₂ = L₁ · T₉ = L₁ / 3

    Args:
        L1 (Fraction): Longitud original

    Returns:
        Fraction: Longitud trisecada
    """
    return Fraction(L1) * T9


def duplicacion_cubo(L1):
    """
    Duplicación del cubo (Teorema 3):

        L₂ = L₁ · φ₉ = L₁ · 16/9

    Args:
        L1 (Fraction): Longitud original

    Returns:
        Fraction: Longitud duplicada
    """
    return Fraction(L1) * PHI9


def pitagoras_helicoidal_cuadrado(a9, b9, k=1):
    """
    Cuadrado del Teorema de Pitágoras helicoidal (Teorema 5).

    En lugar de c₉ = √[...], devuelve c₉².

    c₉² = a₉² + b₉² · φ₉^(2k)

    Args:
        a9 (Fraction): Cateto a
        b9 (Fraction): Cateto b
        k (int): Exponente entero

    Returns:
        Fraction: c₉²
    """
    a9 = Fraction(a9)
    b9 = Fraction(b9)
    factor2 = PHI9 ** (2 * int(k))
    return a9 ** 2 + b9 ** 2 * factor2


def suma_angulos_triangulo(A, cerrado=True, k=1):
    """
    Suma de ángulos en triángulo helicoidal (Postulado 4).

        α + β + γ = 324 · φ₉^k   (espiral completa)
        α + β + γ = 162 · φ₉^k   (media espiral)

    Args:
        A (Fraction): Área del triángulo (no usado en la versión restringida)
        cerrado (bool): True si es espiral completa
        k (int): Exponente entero

    Returns:
        Fraction: Suma de ángulos en grados
    """
    factor = PHI9 ** int(k)
    base = Fraction(THETA9) if cerrado else Fraction(THETA9, 2)
    return base * factor


# ============================================================
# ÁREA Y ECUACIÓN MAESTRA
# ============================================================

def area_circulo_helicoidal(diametro=9):
    """
    Área del círculo helicoidal:

        A₉ = π₉ · (d/2)²

    Args:
        diametro (Fraction): Diámetro

    Returns:
        Fraction: Área
    """
    diametro = Fraction(diametro)
    return PI9 * (diametro / 2) ** 2


def ecuacion_maestra(r0=1, n_max=3, k_max=1, m_max=1, a_max=1):
    """
    Ecuación maestra de la geometría helicoidal (Teorema 6):

        GH9 = ⋃ {r₀ · φ₉ⁿ · T₉ᵏ · 0.9ᵐ · 9ᵃ}

    Args:
        r0 (Fraction): Radio base
        n_max, k_max, m_max, a_max (int): Rangos

    Returns:
        list[Fraction]: Valores generados
    """
    r0 = Fraction(r0)
    resultados = []
    n09 = Fraction(9, 10)  # 0.9

    for n in range(-n_max, n_max + 1):
        for k in range(-k_max, k_max + 1):
            for m in range(-m_max, m_max + 1):
                for a in range(-a_max, a_max + 1):
                    valor = (
                        r0
                        * (PHI9 ** n)
                        * (T9 ** k)
                        * (n09 ** m)
                        * (Fraction(9) ** a)
                    )
                    resultados.append(valor)

    return resultados


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Espirales
    "espiral_logaritmica",
    "circunferencia_helicoidal",
    "recta_helicoidal",
    # Polígonos
    "poligono_helicoidal",
    # Distancia (reformulada)
    "distancia_helicoidal_cuadrado",
    # Teoremas
    "cuadratura_circulo",
    "triseccion_angulo",
    "duplicacion_cubo",
    "pitagoras_helicoidal_cuadrado",
    "suma_angulos_triangulo",
    # Área y ecuación maestra
    "area_circulo_helicoidal",
    "ecuacion_maestra",
]