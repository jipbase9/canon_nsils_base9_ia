"""
Raíces canónicas en Base 9 Helicoidal.

Implementa raíces exactas o aproximadas con Fraction puro,
SIN usar math.sqrt, sin float, sin numpy.

REGLA DEL CANON:
    - Fraction puro en la lógica interna
    - Algoritmo de Newton-Babilónico (enteros) para la raíz
    - Precisión controlada por parámetro (potencias de 9)
    - El resultado es Fraction (nunca float)

USO:
    raiz_cuadrada_canonica(Fraction(2))       # √2 como Fraction
    raiz_n_canonica(Fraction(8), 3)           # ∛8 = 2 exacto
    phi9_potencia_racional(1, 2)              # φ₉^(1/2)
    potencia_racional(Fraction(2), 1, 2)      # 2^(1/2) = √2

REFERENCIAS DEL CANON:
    - Tratado de Geometría Helicoidal Base 9 v2.0
    - Tratado de Figuras Geométricas v1.0 (caps. 6, 7)
"""

from fractions import Fraction
from .constantes import PHI9, PSI9, PI9, T9, E9, U9, THETA9


# ============================================================
# CONSTANTES AUXILIARES
# ============================================================

_CERO = Fraction(0)
_UNO = Fraction(1)
_DOS = Fraction(2)

# Precisión por defecto (base 9 → 9^6 = 531441)
PRECISION_DEFECTO = 9 ** 6  # 531441

# Precisión alta (para exponentes racionales complejos)
PRECISION_ALTA = 9 ** 9  # 387420489


# ============================================================
# UTILIDADES INTERNAS (enteros, sin float)
# ============================================================

def _raiz_entera_newton(n, k, max_iter=100):
    """
    Raíz k-ésima entera de n (Newton sobre enteros).

    Resuelve: y^k ≈ n  →  y ≈ n^(1/k)

    Args:
        n (int): Número entero no negativo
        k (int): Índice de la raíz (k >= 1)
        max_iter (int): Iteraciones máximas

    Returns:
        int: mayor y tal que y^k <= n
    """
    if n < 0:
        raise ValueError("_raiz_entera_newton requiere n >= 0")
    if k < 1:
        raise ValueError("k debe ser >= 1")

    if n == 0:
        return 0
    if n == 1:
        return 1
    if k == 1:
        return n

    # Estimación inicial por longitud en bits (evita float)
    y = 1
    while y ** k <= n:
        y *= 2
    y //= 2  # retroceder uno

    # Newton-Raphson discreto
    for _ in range(max_iter):
        # y' = ((k-1)*y + n // y^(k-1)) // k
        y_pot = y ** (k - 1)
        if y_pot == 0:
            break
        y_nueva = ((k - 1) * y + n // y_pot) // k
        if y_nueva >= y:
            break
        y = y_nueva

    # Ajustar por si nos pasamos
    while y ** k > n:
        y -= 1
    while (y + 1) ** k <= n:
        y += 1

    return y


def _raiz_entera_es_exacta(n, k):
    """Verifica si n tiene raíz k-ésima entera exacta."""
    y = _raiz_entera_newton(n, k)
    return y ** k == n


# ============================================================
# RAÍZ CUADRADA CANÓNICA
# ============================================================

def raiz_cuadrada_canonica(x, precision=PRECISION_DEFECTO):
    """
    Raíz cuadrada canónica: √x como Fraction.

    Si x es cuadrado perfecto (numerador y denominador), devuelve
    el valor exacto. Si no, devuelve una aproximación racional
    con denominador ≤ precision.

    Algoritmo:
        1. Separar num y den de x
        2. Escalar: N = num · precision², D = den
        3. Calcular √(N/D) ≈ entero / precision

    Args:
        x (Fraction o int): Radicando (debe ser >= 0)
        precision (int): Base de precisión (potencia de 9 idealmente)

    Returns:
        Fraction: √x (exacto si es cuadrado perfecto)

    Raises:
        ValueError: Si x < 0
    """
    x = Fraction(x)
    if x < _CERO:
        raise ValueError(f"raiz_cuadrada_canonica: x debe ser >= 0, recibido {x}")
    if x == _CERO:
        return _CERO

    # Caso exacto: numerador y denominador son cuadrados perfectos
    num = x.numerator
    den = x.denominator

    raiz_num = _raiz_entera_newton(num, 2)
    raiz_den = _raiz_entera_newton(den, 2)

    if raiz_num ** 2 == num and raiz_den ** 2 == den:
        return Fraction(raiz_num, raiz_den)

    # Aproximación: √(num/den) = √(num·den) / den
    # Escalar: N = num · den · precision²
    # √(N) / (den · precision) ≈ √x
    N = num * den * precision * precision
    raiz_N = _raiz_entera_newton(N, 2)
    return Fraction(raiz_N, den * precision)


# ============================================================
# RAÍZ N-ÉSIMA CANÓNICA
# ============================================================

def raiz_n_canonica(x, n, precision=PRECISION_DEFECTO):
    """
    Raíz n-ésima canónica: x^(1/n) como Fraction.

    Args:
        x (Fraction o int): Radicando (debe ser >= 0 si n par)
        n (int): Índice de la raíz (n >= 1)
        precision (int): Base de precisión

    Returns:
        Fraction: x^(1/n)

    Raises:
        ValueError: Si x < 0 y n par, o si n < 1
    """
    n = int(n)
    if n < 1:
        raise ValueError(f"raiz_n_canonica: n debe ser >= 1, recibido {n}")

    x = Fraction(x)
    if x < _CERO:
        if n % 2 == 0:
            raise ValueError(f"raiz_n_canonica: x debe ser >= 0 para n par, recibido {x}")
        # n impar → raíz real (negativa)
        raiz_pos = raiz_n_canonica(-x, n, precision)
        return -raiz_pos

    if x == _CERO:
        return _CERO
    if n == 1:
        return x
    if n == 2:
        return raiz_cuadrada_canonica(x, precision)

    # Caso exacto
    num = x.numerator
    den = x.denominator

    raiz_num = _raiz_entera_newton(num, n)
    raiz_den = _raiz_entera_newton(den, n)

    if raiz_num ** n == num and raiz_den ** n == den:
        return Fraction(raiz_num, raiz_den)

    # Aproximación: (num/den)^(1/n) = (num · den^(n-1))^(1/n) / den
    den_pot = den ** (n - 1)
    N = num * den_pot * (precision ** n)
    raiz_N = _raiz_entera_newton(N, n)
    return Fraction(raiz_N, den * precision)


# ============================================================
# POTENCIA RACIONAL
# ============================================================

def potencia_racional(base, p, q, precision=PRECISION_DEFECTO):
    """
    base^(p/q) como Fraction.

    Args:
        base (Fraction o int): Base (debe ser > 0 si q par)
        p (int): Numerador del exponente
        q (int): Denominador del exponente (q > 0)
        precision (int): Base de precisión

    Returns:
        Fraction: base^(p/q)

    Raises:
        ValueError: Si q <= 0, o si base < 0 y q par
    """
    q = int(q)
    p = int(p)
    if q <= 0:
        raise ValueError(f"potencia_racional: q debe ser > 0, recibido {q}")

    base = Fraction(base)
    if base == _CERO:
        if p < 0:
            raise ValueError("potencia_racional: 0^(p/q) con p<0 no definido")
        return _CERO

    if base < _CERO and q % 2 == 0:
        raise ValueError(f"potencia_racional: base negativa con q par no permitido")

    # Caso exacto: exponente entero
    if p % q == 0:
        exponente_entero = p // q
        return base ** exponente_entero

    # Separar: base^(p/q) = (base^(1/q))^p
    # Pero mejor: base^(p/q) = base^(p·algo) — usar raíz primero
    base_abs = abs(base)

    # (base)^(p/q) = (base^p)^(1/q) si p > 0
    #              = (1/base^|p|)^(1/q) si p < 0
    if p >= 0:
        base_pot = base_abs ** p
        resultado = raiz_n_canonica(base_pot, q, precision)
    else:
        base_pot = base_abs ** (-p)
        resultado = _UNO / raiz_n_canonica(base_pot, q, precision)

    # Aplicar signo si base era negativa y q impar
    if base < _CERO and q % 2 == 1:
        resultado = -resultado

    return resultado


# ============================================================
# POTENCIA DE PHI9 CON EXPONENTE RACIONAL
# ============================================================

def phi9_potencia_racional(p, q, precision=PRECISION_ALTA):
    """
    φ₉^(p/q) como Fraction.

    φ₉ = 16/9. Aproxima φ₉^(p/q) usando potencia_racional.

    Args:
        p (int): Numerador del exponente
        q (int): Denominador del exponente (q > 0)
        precision (int): Base de precisión (alta por defecto)

    Returns:
        Fraction: φ₉^(p/q)
    """
    return potencia_racional(PHI9, p, q, precision)


def phi9_potencia_decimal(decimal_str, precision=PRECISION_ALTA):
    """
    φ₉^(d) donde d es un decimal como string ("0.5", "1.25", "-0.3").

    Convierte el decimal a fracción exacta y luego a potencia.

    Args:
        decimal_str (str): Decimal (ej: "0.5", "1.25")
        precision (int): Base de precisión

    Returns:
        Fraction: φ₉^d
    """
    decimal_str = str(decimal_str).strip()
    frac = Fraction(decimal_str)
    return phi9_potencia_racional(frac.numerator, frac.denominator, precision)


# ============================================================
# CONSTANTES DERIVADAS CON RAÍCES
# ============================================================

def raiz_de_2(precision=PRECISION_DEFECTO):
    """√2 como Fraction (aproximación canónica)."""
    return raiz_cuadrada_canonica(_DOS, precision)


def raiz_de_3(precision=PRECISION_DEFECTO):
    """√3 como Fraction."""
    return raiz_cuadrada_canonica(Fraction(3), precision)


def raiz_de_5(precision=PRECISION_DEFECTO):
    """√5 como Fraction (aparece en el Tratado de Fibonacci)."""
    return raiz_cuadrada_canonica(Fraction(5), precision)


def raiz_de_9_exacta():
    """√9 = 3 (exacto, sin aproximación)."""
    return Fraction(3)


def raiz_de_phi9(precision=PRECISION_ALTA):
    """√φ₉ = φ₉^(1/2) como Fraction."""
    return phi9_potencia_racional(1, 2, precision)


# ============================================================
# UTILIDADES DE VERIFICACIÓN
# ============================================================

def es_cuadrado_perfecto(x):
    """Verifica si x es cuadrado perfecto exacto."""
    x = Fraction(x)
    if x < _CERO:
        return False
    if x == _CERO:
        return True
    raiz_num = _raiz_entera_newton(x.numerator, 2)
    raiz_den = _raiz_entera_newton(x.denominator, 2)
    return raiz_num ** 2 == x.numerator and raiz_den ** 2 == x.denominator


def es_potencia_n_perfecta(x, n):
    """Verifica si x = y^n para algún y racional."""
    n = int(n)
    if n < 1:
        raise ValueError("n debe ser >= 1")
    x = Fraction(x)
    if x < _CERO:
        return False
    if x == _CERO:
        return True
    raiz_num = _raiz_entera_newton(x.numerator, n)
    raiz_den = _raiz_entera_newton(x.denominator, n)
    return raiz_num ** n == x.numerator and raiz_den ** n == x.denominator


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Raíces genéricas
    "raiz_cuadrada_canonica",
    "raiz_n_canonica",
    "potencia_racional",
    # Phi9 con exponentes racionales
    "phi9_potencia_racional",
    "phi9_potencia_decimal",
    # Constantes derivadas
    "raiz_de_2",
    "raiz_de_3",
    "raiz_de_5",
    "raiz_de_9_exacta",
    "raiz_de_phi9",
    # Verificaciones
    "es_cuadrado_perfecto",
    "es_potencia_n_perfecta",
    # Precisión
    "PRECISION_DEFECTO",
    "PRECISION_ALTA",
]


# ============================================================
# VERIFICACIÓN INTERNA (ejecutar como script)
# ============================================================

if __name__ == "__main__":
    print("=" * 64)
    print(" RAÍCES CANÓNICAS BASE 9 HELICOIDAL")
    print("=" * 64)

    # 1. Raíces cuadradas exactas
    print("\n📐 Raíces cuadradas exactas:")
    for n in [4, 9, 16, 25, 36, 81, 100, 144, 324]:
        r = raiz_cuadrada_canonica(n)
        print(f"  √{n:>3} = {r}")

    # 2. Raíces cuadradas aproximadas
    print("\n📐 Raíces cuadradas aproximadas:")
    for n in [2, 3, 5, 7, 11]:
        r = raiz_cuadrada_canonica(n)
        print(f"  √{n:>2} ≈ {r}")

    # 3. Raíces n-ésimas
    print("\n📐 Raíces n-ésimas:")
    print(f"  ∛8   = {raiz_n_canonica(8, 3)}")
    print(f"  ∛27  = {raiz_n_canonica(27, 3)}")
    print(f"  ∛64  = {raiz_n_canonica(64, 3)}")
    print(f"  2^¼  = {raiz_n_canonica(2, 4)}")
    print(f"  10^⅕ ≈ {raiz_n_canonica(10, 5)}")

    # 4. Potencia racional
    print("\n📐 Potencia racional:")
    print(f"  2^(1/2) = {potencia_racional(2, 1, 2)}")
    print(f"  8^(2/3) = {potencia_racional(8, 2, 3)}")
    print(f"  16^(3/4)= {potencia_racional(16, 3, 4)}")

    # 5. φ₉ con exponentes racionales
    print("\n📐 φ₉ = 16/9 con exponentes racionales:")
    print(f"  φ₉^(1/2) = {phi9_potencia_racional(1, 2)}")
    print(f"  φ₉^(3/2) = {phi9_potencia_racional(3, 2)}")
    print(f"  φ₉^0.5   = {phi9_potencia_decimal('0.5')}")
    print(f"  φ₉^1.5   = {phi9_potencia_decimal('1.5')}")

    # 6. Verificaciones
    print("\n✓ Verificaciones:")
    assert es_cuadrado_perfecto(16), "16 debe ser cuadrado perfecto"
    assert es_cuadrado_perfecto(Fraction(9, 16)), "9/16 debe ser cuadrado perfecto"
    assert not es_cuadrado_perfecto(2), "2 NO debe ser cuadrado perfecto"
    assert raiz_cuadrada_canonica(16) == 4, "√16 debe ser 4 exacto"
    assert raiz_cuadrada_canonica(Fraction(9, 16)) == Fraction(3, 4), "√(9/16) = 3/4"
    assert raiz_n_canonica(27, 3) == 3, "∛27 = 3"

    print("  ✅ Todas las verificaciones pasaron")
    print("\n" + "=" * 64)