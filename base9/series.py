"""
Series y Sucesiones Helicoidales Base 9.

Sistema alternativo al euclidiano. NO se mezcla con Base 10.

Referencias del canon:
- Tratado de Fibonacci Helicoidal Base 9 v2.0 (Partes III, IV, V)
- Tratado de Análisis Funcional Helicoidal Base 9 v2.0 (Cap. 6: Fourier)
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - La sucesión de Fibonacci es GEOMÉTRICA PURA: F₉(n) = (16/9)ⁿ
    - NO hay suma aditiva (F(n) ≠ F(n-1) + F(n-2))
    - NO se usan raíces irracionales ni constantes euclidianas
    - Todos los valores son FRACCIONES EXACTAS (Fraction)
    - π₉ = 256/81 (NO π euclidiano)
    - NO se usa math, numpy, ni float()
    - Las series se evalúan en la RETÍCULA de 36°
    - Las integrales se reemplazan por SUMAS discretas

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba math, numpy, float, np.cos, np.sin, np.linspace, np.trapz
    - Ahora: usa Fraction, retícula de 36°, sin9, cos9, sumas discretas
    - serie_exponencial → serie_exponencial_helicoidal (exacta en la retícula)
    - coeficientes_fourier → coeficientes_fourier_helicoidales (discretos)
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, U9, T9, F0
from .trigonometria import sin9, cos9


# ============================================================
# CONSTANTES AUXILIARES
# ============================================================

_CERO = Fraction(0)
_UNO = Fraction(1)
_PASO = U9              # 36
_THETA9 = THETA9        # 324
_FACTOR_TRIG = Fraction(9, 8)


# ============================================================
# SUCESIÓN DE FIBONACCI HELICOIDAL (Parte III del Tratado)
# ============================================================

def fibonacci_helicoidal(n):
    """
    Sucesión de Fibonacci Helicoidal en Base 9.

    Según el Tratado de Fibonacci Helicoidal Base 9 v2.0 (Parte III):
        F₉(n) = φ₉ⁿ = (16/9)ⁿ

    Es una sucesión GEOMÉTRICA PURA, no aditiva.

    Args:
        n (int): Número de términos a generar (n >= 0)

    Returns:
        list[Fraction]: Lista de n fracciones exactas

    Ejemplo:
        >>> fibonacci_helicoidal(4)
        [Fraction(1, 1), Fraction(16, 9), Fraction(256, 81), Fraction(4096, 729)]
    """
    if n <= 0:
        return []
    return [PHI9 ** i for i in range(n)]


def fibonacci_helicoidal_binet(n):
    """
    Fórmula de Binet Helicoidal (Parte IV del Tratado).

    En el canon Base 9, la fórmula de Binet es IDÉNTICA a la
    potencia directa, porque la sucesión es geométrica pura:

        F₉(n) = φ₉ⁿ = (16/9)ⁿ

    NO se usan raíces irracionales ni constantes euclidianas.

    Args:
        n (int): Número de términos a generar (n >= 0)

    Returns:
        list[Fraction]: Lista de n fracciones exactas
    """
    return fibonacci_helicoidal(n)


def fibonacci_helicoidal_inversa(n):
    """
    Sucesión de Fibonacci Helicoidal Inversa (Parte V del Tratado).

    Según el Tratado de Fibonacci Helicoidal Base 9 v2.0 (Parte V):
        F₉(-n) = 40.5 · φ₉⁻ⁿ

    Args:
        n (int): Número de términos a generar (n >= 0)

    Returns:
        list[Fraction]: Lista de n fracciones exactas (en Hz)
    """
    if n <= 0:
        return []
    return [F0 * (PHI9 ** (-i)) for i in range(n)]


# ============================================================
# SUCESIONES AUXILIARES (exactas, con Fraction)
# ============================================================

def sucesion_geometrica_helicoidal(a, r, n):
    """
    Sucesión geométrica helicoidal exacta: aₙ = a · rⁿ.

    Args:
        a: Primer término (Fraction o convertible)
        r: Razón (Fraction o convertible)
        n (int): Número de términos

    Returns:
        list[Fraction]: Lista de n fracciones exactas
    """
    if n <= 0:
        return []
    a = Fraction(a)
    r = Fraction(r)
    return [a * (r ** i) for i in range(n)]


def sucesion_aritmetica_helicoidal(a, d, n):
    """
    Sucesión aritmética helicoidal exacta: aₙ = a + n·d.

    Args:
        a: Primer término
        d: Diferencia
        n (int): Número de términos

    Returns:
        list[Fraction]: Lista de n fracciones exactas
    """
    if n <= 0:
        return []
    a = Fraction(a)
    d = Fraction(d)
    return [a + i * d for i in range(n)]


# ============================================================
# SUMAS DE SERIES (exactas)
# ============================================================

def suma_geometrica_helicoidal(a, r, n):
    """
    Suma de los primeros n términos de una serie geométrica.

        Sₙ = a · (1 - rⁿ) / (1 - r)

    Args:
        a: Primer término
        r: Razón
        n (int): Número de términos

    Returns:
        Fraction: Suma exacta
    """
    a = Fraction(a)
    r = Fraction(r)
    if r == 1:
        return a * n
    return a * (1 - r ** n) / (1 - r)


def suma_armonica_helicoidal(n):
    """
    Suma armónica: Hₙ = Σ 1/k para k=1..n.

    Args:
        n (int): Número de términos

    Returns:
        Fraction: Suma exacta
    """
    if n <= 0:
        return _CERO
    return sum(Fraction(1, k) for k in range(1, n + 1))


# ============================================================
# SERIES EN LA RETÍCULA (exactas, sin math/numpy)
# ============================================================

def _validar_reticula(x):
    """Valida que x esté en la retícula de 36°."""
    x = Fraction(x)
    if x % _PASO != 0:
        raise ValueError(
            f"x = {x} no es múltiplo de u₉ = 36°. "
            f"Las series helicoidales solo se evalúan en la retícula."
        )
    return x


def serie_exponencial_helicoidal(x, n_terminos=9):
    """
    Serie exponencial helicoidal EXACTA en la retícula.

    Como e₉ = 9, la serie exponencial del canon es:

        E₉(x) = Σₖ xᵏ / k!   para k = 0..n_terminos

    Pero en el canon, x debe estar en la retícula (múltiplo de 36),
    y el resultado es Fraction exacta.

    Args:
        x (int o Fraction): Exponente (múltiplo de 36)
        n_terminos (int): Número de términos (default 9 = un ciclo)

    Returns:
        Fraction: Aproximación exacta truncada

    Ejemplo:
        >>> serie_exponencial_helicoidal(0)
        Fraction(1, 1)
    """
    x = _validar_reticula(x)
    suma = _CERO
    factorial = 1
    potencia = _UNO
    for k in range(n_terminos):
        if k > 0:
            factorial *= k
            potencia *= x
        suma += potencia / factorial
    return suma


def serie_seno_helicoidal(x, n_terminos=9):
    """
    Serie de seno helicoidal EXACTA en la retícula.

        sin₉(x) = Σₖ (-1)ᵏ · x^(2k+1) / (2k+1)!   para k = 0..n_terminos

    Args:
        x (int o Fraction): Ángulo (múltiplo de 36)
        n_terminos (int): Número de términos

    Returns:
        Fraction: Aproximación exacta truncada
    """
    x = _validar_reticula(x)
    suma = _CERO
    factorial = 1
    potencia = x
    signo = 1
    for k in range(n_terminos):
        suma += signo * potencia / factorial
        # Actualizar para siguiente término
        signo = -signo
        # (2k+2)(2k+3) para el factorial
        factorial *= (2 * k + 2) * (2 * k + 3)
        potencia *= x * x
    return suma


def serie_coseno_helicoidal(x, n_terminos=9):
    """
    Serie de coseno helicoidal EXACTA en la retícula.

        cos₉(x) = Σₖ (-1)ᵏ · x^(2k) / (2k)!   para k = 0..n_terminos

    Args:
        x (int o Fraction): Ángulo (múltiplo de 36)
        n_terminos (int): Número de términos

    Returns:
        Fraction: Aproximación exacta truncada
    """
    x = _validar_reticula(x)
    suma = _CERO
    factorial = 1
    potencia = _UNO
    signo = 1
    for k in range(n_terminos):
        suma += signo * potencia / factorial
        signo = -signo
        factorial *= (2 * k + 1) * (2 * k + 2)
        potencia *= x * x
    return suma


# ============================================================
# SERIES DE FOURIER HELICOIDALES DISCRETAS
# (Tratado de Análisis Funcional Helicoidal v2.0, Cap. 6)
# ============================================================

def coeficientes_fourier_helicoidales(f, n_coef=9):
    """
    Coeficientes de Fourier helicoidales DISCRETOS.

    Usa la retícula completa de 36° (9 puntos por ciclo de 324°):
        x_k = k · 36°  para k = 0..8

    La integral se reemplaza por suma discreta sobre la retícula:
        aₙ = (1/9) · Σₖ f(x_k) · cos₉(n·x_k)
        bₙ = (1/9) · Σₖ f(x_k) · sin₉(n·x_k)

    Args:
        f (callable): Función a analizar (debe devolver Fraction)
        n_coef (int): Número de coeficientes (default 9 = un ciclo)

    Returns:
        tuple[list[Fraction], list[Fraction]]: (a, b) coeficientes
    """
    # Muestrear en la retícula de 36° (9 puntos)
    puntos = [k * _PASO for k in range(9)]
    valores = [Fraction(f(x)) for x in puntos]

    a = []
    b = []

    for n in range(n_coef):
        suma_cos = _CERO
        suma_sin = _CERO
        for x_k, f_k in zip(puntos, valores):
            angulo = (n * x_k) % _THETA9
            suma_cos += f_k * cos9(angulo)
            suma_sin += f_k * sin9(angulo)
        a.append(suma_cos / 9)
        b.append(suma_sin / 9)

    return a, b


def reconstruir_fourier_helicoidal(a, b, x):
    """
    Reconstruye la función a partir de sus coeficientes de Fourier.

    La serie de Fourier helicoidal DISCRETA es:
        f(x) = Σₙ [aₙ·cos₉(n·x) + bₙ·sin₉(n·x)]

    Args:
        a (list[Fraction]): Coeficientes coseno
        b (list[Fraction]): Coeficientes seno
        x (int o Fraction): Punto de evaluación (múltiplo de 36)

    Returns:
        Fraction: Valor reconstruido
    """
    x = Fraction(x)
    resultado = _CERO
    for n in range(len(a)):
        angulo = (n * x) % _THETA9
        resultado += a[n] * cos9(angulo)
        resultado += b[n] * sin9(angulo)
    return resultado


# ============================================================
# CRITERIOS DE CONVERGENCIA (exactos, con Fraction)
# ============================================================

def serie_converge(terminos, tol=Fraction(1, 10**6)):
    """
    Verifica si una serie converge.

    Args:
        terminos (list[Fraction]): Términos de la serie
        tol (Fraction): Tolerancia (default 1/10⁶)

    Returns:
        bool: True si |aₙ - aₙ₋₁| < tol
    """
    if len(terminos) < 2:
        return False
    diferencia = terminos[-1] - terminos[-2]
    return abs(diferencia) < tol


def razon_convergencia(terminos):
    """
    Calcula la razón de convergencia: |aₙ₊₁ / aₙ|.

    Args:
        terminos (list[Fraction]): Términos de la serie

    Returns:
        list[Fraction]: Razones de convergencia
    """
    razones = []
    for i in range(1, len(terminos)):
        if terminos[i - 1] != 0:
            razones.append(abs(terminos[i] / terminos[i - 1]))
    return razones


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Fibonacci
    "fibonacci_helicoidal",
    "fibonacci_helicoidal_binet",
    "fibonacci_helicoidal_inversa",
    # Sucesiones auxiliares
    "sucesion_geometrica_helicoidal",
    "sucesion_aritmetica_helicoidal",
    # Sumas
    "suma_geometrica_helicoidal",
    "suma_armonica_helicoidal",
    # Series numéricas (exactas en retícula)
    "serie_exponencial_helicoidal",
    "serie_seno_helicoidal",
    "serie_coseno_helicoidal",
    # Fourier discreto
    "coeficientes_fourier_helicoidales",
    "reconstruir_fourier_helicoidal",
    # Convergencia
    "serie_converge",
    "razon_convergencia",
]