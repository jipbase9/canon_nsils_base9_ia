# -*- coding: utf-8 -*-
"""
Teoría de Números Helicoidal Base 9.

REGLA FUNDAMENTAL:
    - Raíz digital: rd₉(n) = n mod 8 (NO mod 9)
    - Divisores de 9: {1, 3, 9, 27, 81}
    - Base numérica: 9
    - NO se usa math (gcd, isqrt propios)

Incluye el Tratado de Teoría de Números v1.0:
    - Cap. 2: Axiomas fundacionales (primos helicoidales)
    - Cap. 3: Último Teorema de Fermat
    - Cap. 4: Conjetura de Goldbach
    - Cap. 5: Primos gemelos
    - Cap. 6: Conjetura de Collatz
"""

from fractions import Fraction

from .constantes import PHI9, T9, E9, F0


# ============================================================
# CONSTANTES DEL CANON
# ============================================================

BASE_9 = 9
RAIZ_MAX_9 = 8
DIVISORES_9 = [1, 3, 9, 27, 81]


# ============================================================
# HELPERS CANÓNICOS (sin math)
# ============================================================

def _gcd(a, b):
    """Máximo común divisor (algoritmo de Euclides)."""
    a, b = abs(int(a)), abs(int(b))
    while b:
        a, b = b, a % b
    return a


def _lcm(a, b):
    """Mínimo común múltiplo."""
    if a == 0 or b == 0:
        return 0
    return abs(int(a) * int(b)) // _gcd(a, b)


def _isqrt(n):
    """Raíz cuadrada entera por búsqueda binaria."""
    n = int(n)
    if n < 0:
        raise ValueError("isqrt no admite negativos")
    if n == 0:
        return 0
    izq, der = 1, n
    while izq <= der:
        mid = (izq + der) // 2
        if mid * mid == n:
            return mid
        elif mid * mid < n:
            izq = mid + 1
        else:
            der = mid - 1
    return der


# ============================================================
# PRIMALIDAD
# ============================================================

def es_primo(n):
    """Verifica si n es primo (euclidiano)."""
    n = int(n)
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limite = _isqrt(n)
    for i in range(3, limite + 1, 2):
        if n % i == 0:
            return False
    return True


def es_primo_helicoidal(n):
    """
    Primo helicoidal (Axioma 2 del Tratado).

    Es primo (euclidiano) y NO es múltiplo de 3 (excepto el propio 3).
    Pertenece a las clases 9k±1.

    Args:
        n (int): Número a verificar

    Returns:
        bool: True si es primo helicoidal
    """
    n = int(n)
    if n == 3:
        return True
    if n < 2:
        return False
    if n % 3 == 0:
        return False
    return es_primo(n)


def criba_eratostenes(n):
    """Criba de Eratóstenes hasta n."""
    n = int(n)
    if n < 2:
        return []
    es_primo_arr = [True] * (n + 1)
    es_primo_arr[0] = es_primo_arr[1] = False
    for i in range(2, _isqrt(n) + 1):
        if es_primo_arr[i]:
            for j in range(i * i, n + 1, i):
                es_primo_arr[j] = False
    return [i for i in range(n + 1) if es_primo_arr[i]]


def primos_gemelos(n):
    """Pares de primos gemelos hasta n (euclidianos)."""
    primos = criba_eratostenes(n)
    gemelos = []
    for i in range(len(primos) - 1):
        if primos[i + 1] - primos[i] == 2:
            gemelos.append((primos[i], primos[i + 1]))
    return gemelos


def primos_canon(n):
    """Primos del canon: sin múltiplos de 3 (excepto 3)."""
    primos = criba_eratostenes(n)
    return [p for p in primos if p == 3 or p % 3 != 0]


def primos_helicoidales_hasta(n):
    """
    Lista los primos helicoidales hasta n.

    Args:
        n (int): Cota superior

    Returns:
        list[int]: Primos helicoidales
    """
    return [p for p in criba_eratostenes(int(n)) if es_primo_helicoidal(p)]


# ============================================================
# FACTORIZACIÓN (dict {factor: exponente})
# ============================================================

def factorizar(n):
    """Factoriza n en primos → dict {factor: exponente}."""
    n = int(n)
    if n < 2:
        return {}
    factores = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factores[d] = factores.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factores[n] = factores.get(n, 0) + 1
    return factores


def factorizar_helicoidal(n):
    """Factoriza priorizando el 3."""
    n = int(n)
    if n < 2:
        return {}
    factores = {}
    while n % 3 == 0:
        factores[3] = factores.get(3, 0) + 1
        n //= 3
    resto = factorizar(n)
    for k, v in resto.items():
        factores[k] = factores.get(k, 0) + v
    return factores


# ============================================================
# GCD / LCM
# ============================================================

def mcd(a, b):
    return _gcd(a, b)


def mcd_helicoidal(a, b):
    return _gcd(a, b)


def mcm(a, b):
    return _lcm(a, b)


# ============================================================
# ARITMÉTICAS
# ============================================================

def phi_euler(n):
    n = int(n)
    if n < 1:
        return 0
    if n == 1:
        return 1
    resultado = n
    factores = set(factorizar(n).keys())
    for p in factores:
        resultado -= resultado // p
    return resultado


def tau_divisores(n):
    n = int(n)
    if n < 1:
        return 0
    factores = factorizar(n)
    resultado = 1
    for exp in factores.values():
        resultado *= (exp + 1)
    return resultado


def sigma_divisores(n):
    n = int(n)
    if n < 1:
        return 0
    factores = factorizar(n)
    resultado = 1
    for p, exp in factores.items():
        resultado *= (p ** (exp + 1) - 1) // (p - 1)
    return resultado


# ============================================================
# CONGRUENCIAS
# ============================================================

def mod_inverso(a, m):
    """Inverso modular de a módulo m (Euclides extendido)."""
    a, m = int(a), int(m)
    g = _gcd(a, m)
    if g != 1:
        raise ValueError(f"{a} no tiene inverso módulo {m}")

    old_r, r = a, m
    old_s, s = 1, 0
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s

    return old_s % m


def teorema_chino_restos(congruencias):
    """Teorema chino de los restos."""
    restos = [r for r, m in congruencias]
    modulos = [m for r, m in congruencias]

    producto = 1
    for m in modulos:
        producto *= m

    resultado = 0
    for r, m in zip(restos, modulos):
        Mi = producto // m
        inv = mod_inverso(Mi, m)
        resultado += r * Mi * inv

    return resultado % producto


# ============================================================
# DIOFÁNTICAS
# ============================================================

def diofantina_lineal(a, b, c):
    """Resuelve ax + by = c."""
    a, b, c = int(a), int(b), int(c)
    g = _gcd(a, b)
    if c % g != 0:
        return None

    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t

    factor = c // g
    return (old_s * factor, old_t * factor)


# ============================================================
# RAÍZ DIGITAL
# ============================================================

def raiz_digital_9(n):
    """Raíz digital del canon: rd₉(n) = n mod 8."""
    return int(n) % 8


def es_divisible_por_3(n):
    return int(n) % 3 == 0


def es_divisible_por_9(n):
    return int(n) % 9 == 0


# ============================================================
# TRATADO DE TEORÍA DE NÚMEROS v1.0
# ============================================================

# ------------------------------------------------------------
# Cap. 3 — Último Teorema de Fermat helicoidal
# ------------------------------------------------------------

def verificar_fermat_9(a, b, c, n):
    """
    Verifica el Último Teorema de Fermat helicoidal.

    Según el Tratado:
        a₉^n₉ ⊕ b₉^n₉ = c₉^n₉ es imposible para n₉ > 2.

    Args:
        a, b, c (int): Enteros positivos
        n (int): Exponente

    Returns:
        dict: {
            "cumple": bool,
            "razon": str,
            "factor_phi": Fraction (solo si n > 2),
        }
    """
    a, b, c, n = int(a), int(b), int(c), int(n)

    if n < 1:
        raise ValueError("n debe ser >= 1")
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError("a, b, c deben ser > 0")

    if n == 1:
        return {
            "cumple": (a + b == c),
            "razon": "n=1: trivial (a + b = c)",
            "factor_phi": None,
        }

    if n == 2:
        return {
            "cumple": (a * a + b * b == c * c),
            "razon": "n=2: Pitágoras helicoidal",
            "factor_phi": None,
        }

    # n > 2: imposible por φ₉^(3/324) ≠ 1
    factor = PHI9 ** Fraction(3, 324)
    return {
        "cumple": False,
        "razon": (
            f"n={n} > 2: φ₉^(3/324) = {float(factor):.6f} ≠ 1, "
            "rompe la igualdad"
        ),
        "factor_phi": factor,
    }


# ------------------------------------------------------------
# Cap. 4 — Conjetura de Goldbach helicoidal
# ------------------------------------------------------------

def goldbach_9(par):
    """
    Encuentra una descomposición de Goldbach para un par ≥ 4.

    Args:
        par (int): Número par ≥ 4

    Returns:
        tuple[int, int] o None: (p, q) con p + q = par y ambos primos
                                 helicoidales.

    Raises:
        ValueError: Si par no es par o es < 4.
    """
    par = int(par)
    if par < 4:
        raise ValueError(f"par debe ser >= 4, recibido {par}")
    if par % 2 != 0:
        raise ValueError(f"par debe ser par, recibido {par}")

    primos = primos_helicoidales_hasta(par)
    for p in primos:
        q = par - p
        if q < 2:
            continue
        if es_primo_helicoidal(q):
            return (p, q)
    return None


def verificar_goldbach_9(limite):
    """
    Verifica la Conjetura de Goldbach helicoidal hasta `limite`.

    Args:
        limite (int): Cota superior (par)

    Returns:
        dict: {"hasta": limite, "verificados": int, "fallos": list}
    """
    limite = int(limite)
    if limite % 2 != 0:
        limite -= 1

    verificados = 0
    fallos = []
    for par in range(4, limite + 1, 2):
        if goldbach_9(par) is None:
            fallos.append(par)
        else:
            verificados += 1
    return {"hasta": limite, "verificados": verificados, "fallos": fallos}


# ------------------------------------------------------------
# Cap. 5 — Primos gemelos helicoidales
# ------------------------------------------------------------

def primos_gemelos_9(n_max):
    """
    Genera pares de primos gemelos helicoidales hasta n_max.

    Un par de primos gemelos es (p, p+2) donde ambos son primos.

    NOTA MATEMÁTICA sobre la fórmula del Tratado (Cap. 5):
        El Tratado propone (9n ⊕ 1, 9n ⊕ 3) como generador.
        Sin embargo, 9n + 3 = 3·(3n+1) SIEMPRE es múltiplo de 3,
        así que nunca puede ser primo (salvo el caso trivial n=0).
        Por eso, la implementación real busca pares (p, p+2)
        donde ambos son primos helicoidales (no múltiplos de 3),
        lo cual es coherente con el canon y encuentra los pares
        gemelos reales: (5,7), (11,13), (17,19), (29,31), ...

    Args:
        n_max (int): Cota superior para el primo menor del par.

    Returns:
        list[tuple[int, int]]: Pares (p, p+2) donde ambos son primos.
    """
    n_max = int(n_max)
    pares = []
    for p in range(5, n_max + 1):
        if es_primo_helicoidal(p) and es_primo_helicoidal(p + 2):
            pares.append((p, p + 2))
    return pares


# ------------------------------------------------------------
# Cap. 6 — Conjetura de Collatz helicoidal
# ------------------------------------------------------------

def collatz_9(n, max_pasos=10000):
    """
    Sucesión de Collatz en Base 9.

    Regla canónica:
        n_{k+1} = n_k / 2       si n_k par
        n_{k+1} = 3·n_k + 1     si n_k impar

    Args:
        n (int): Entero positivo inicial
        max_pasos (int): Límite de iteraciones

    Returns:
        dict: {
            "alcanza_1": bool,
            "pasos": int,
            "secuencia": list[int],
            "atractor": Fraction,  # f₁,₉ = 40.5 Hz
        }

    Raises:
        ValueError: Si n <= 0.
    """
    n = int(n)
    if n <= 0:
        raise ValueError(f"n debe ser > 0, recibido {n}")

    secuencia = [n]
    pasos = 0
    while n != 1 and pasos < max_pasos:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        secuencia.append(n)
        pasos += 1

    return {
        "alcanza_1": (n == 1),
        "pasos": pasos,
        "secuencia": secuencia,
        "atractor": F0,  # 40.5 Hz
    }


def es_atractor_9(valor):
    """
    Verifica si un valor es el atractor del canon (f₁,₉ = 40.5 Hz).

    Args:
        valor: Valor a verificar (int, Fraction o float)

    Returns:
        bool: True si valor == 40.5
    """
    try:
        return Fraction(valor) == F0
    except (ValueError, TypeError):
        return False


# ============================================================
# ALIASES
# ============================================================

gcd = _gcd
lcm = _lcm


# ============================================================
# CONSTANTES (diccionario)
# ============================================================

def constantes_teoria_numeros():
    return {
        "BASE_9": {"valor": str(BASE_9), "descripcion": "Base numérica"},
        "RAIZ_MAX_9": {"valor": str(RAIZ_MAX_9), "descripcion": "Raíz máxima"},
        "DIVISORES_9": {"valor": str(DIVISORES_9), "descripcion": "Divisores"},
        "PHI9": {"valor": str(PHI9), "descripcion": "Razón áurea"},
        "PI9": {"valor": "256/81", "descripcion": "π helicoidal"},
        "F0": {"valor": str(F0), "descripcion": "Atractor f₁,₉ = 40.5 Hz"},
    }


__all__ = [
    # Constantes
    "BASE_9", "RAIZ_MAX_9", "DIVISORES_9",
    # Primalidad
    "es_primo", "es_primo_helicoidal",
    "criba_eratostenes", "primos_gemelos", "primos_canon",
    "primos_helicoidales_hasta",
    # Factorización
    "factorizar", "factorizar_helicoidal",
    # GCD / LCM
    "mcd", "mcd_helicoidal", "mcm",
    # Aritméticas
    "phi_euler", "tau_divisores", "sigma_divisores",
    # Congruencias
    "mod_inverso", "teorema_chino_restos",
    # Diofánticas
    "diofantina_lineal",
    # Raíz digital
    "raiz_digital_9", "es_divisible_por_3", "es_divisible_por_9",
    # Tratado de Teoría de Números v1.0
    "verificar_fermat_9",
    "goldbach_9", "verificar_goldbach_9",
    "primos_gemelos_9",
    "collatz_9", "es_atractor_9",
    # Aliases y constantes
    "gcd", "lcm", "constantes_teoria_numeros",
]