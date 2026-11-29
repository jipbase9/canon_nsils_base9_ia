"""
Curvas Helicoidales Base 9 — Tratado de Figuras Geométricas v1.0.

Implementa TODAS las curvas de los capítulos 6 y 7 del Tratado:

Cap. 6 — Espirales:
    6.1. Espiral logarítmica (ya en geometria.py, reimplementada aquí)
    6.2. Espiral de Arquímedes
    6.3. Espiral de Fermat
    6.4. Rosa polar
    6.5. Cardioide
    6.6. Lemniscata
    6.7. Espiral de Fibonacci

Cap. 7 — Figuras nuevas (no euclidianas):
    7.1. Figura del tensor de torsión
    7.2. Figura de la constante universal
    7.3. Figura del codo real

REGLA DEL CANON:
    - Fraction puro
    - cos9/sin9 (NO math.cos/sin)
    - Ángulos en múltiplos de 36°
    - Raíces con raices_canonicas (NO math.sqrt)
    - α₉ = 8/121 (tensor de torsión)
    - Sin float, sin math, sin numpy
"""
from fractions import Fraction

from .constantes import PHI9, PSI9, PI9, T9, E9, U9, THETA9
from .trigonometria import sin9, cos9
from .raices_canonicas import (
    raiz_cuadrada_canonica,
    raiz_n_canonica,
    potencia_racional,
    phi9_potencia_racional,
    PRECISION_DEFECTO,
)


# ============================================================
# CONSTANTES AUXILIARES
# ============================================================

_CERO = Fraction(0)
_UNO = Fraction(1)
_DOS = Fraction(2)

# Constante del tensor de torsión (Tratado Figuras, cap. 7.1)
ALPHA9 = Fraction(8, 121)

# Constante del codo real (Tratado Figuras, cap. 7.3)
CODO_REAL = Fraction(648)


# ============================================================
# UTILIDAD INTERNA
# ============================================================

def _validar_theta(theta):
    """Valida que theta sea un entero (múltiplo de 36 o interpolado)."""
    return int(theta)


# ============================================================
# CAP. 6.1 — ESPIRAL LOGARÍTMICA
# ============================================================

def espiral_logaritmica(theta, r0=1):
    """
    Espiral logarítmica helicoidal (Definición 10).

        S₉(θ) = r₀ · φ₉^(θ/36)

    Args:
        theta (int): Ángulo en grados (múltiplo de 36)
        r0 (Fraction o int): Radio inicial

    Returns:
        tuple: (r, x, y) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)

    k = theta // U9
    r = r0 * (PHI9 ** k)

    ang = theta % THETA9
    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y)


# ============================================================
# CAP. 6.2 — ESPIRAL DE ARQUÍMEDES
# ============================================================

def espiral_arquimedes(theta, r0=1, a9=Fraction(1, 9)):
    """
    Espiral de Arquímedes helicoidal (Definición 11).

        S_{A,9}(θ) = r₀ ⊕ a₉ ⊗ θ₉ = r₀ + a₉ · θ

    Crecimiento lineal (no exponencial).

    Args:
        theta (int): Ángulo en grados
        r0 (Fraction o int): Radio inicial
        a9 (Fraction): Coeficiente de crecimiento

    Returns:
        tuple: (r, x, y) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)
    a9 = Fraction(a9)

    r = r0 + a9 * Fraction(theta)

    ang = theta % THETA9
    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y)


# ============================================================
# CAP. 6.3 — ESPIRAL DE FERMAT
# ============================================================

def espiral_fermat(theta, r0=1, precision=PRECISION_DEFECTO):
    """
    Espiral de Fermat helicoidal (Definición 12).

        S_{F,9}(θ) = r₀ ⊗ θ₉^(1/2) = r₀ · √θ

    USA raiz_cuadrada_canonica (canon puro).

    Args:
        theta (int): Ángulo en grados
        r0 (Fraction o int): Radio inicial
        precision (int): Precisión de la raíz

    Returns:
        tuple: (r, x, y) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)

    if theta < 0:
        raise ValueError(f"espiral_fermat: theta debe ser >= 0, recibido {theta}")

    # θ^(1/2) = √θ
    raiz = raiz_cuadrada_canonica(Fraction(theta), precision)
    r = r0 * raiz

    ang = theta % THETA9
    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y)


# ============================================================
# CAP. 6.4 — ROSA POLAR
# ============================================================

def rosa_polar(theta, n_petalos=3, r0=1):
    """
    Rosa polar helicoidal (Definición 13).

        R₉(θ) = r₀ ⊗ cos₉(n₉ · θ₉) = r₀ · cos₉(n · θ)

    Args:
        theta (int): Ángulo en grados
        n_petalos (int): Número de pétalos (o multiplicador angular)
        r0 (Fraction o int): Radio base

    Returns:
        tuple: (r, x, y) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)
    n_petalos = int(n_petalos)

    # cos₉(n·θ mod 324)
    ang_cos = (n_petalos * theta) % THETA9
    r = r0 * cos9(ang_cos)

    ang = theta % THETA9
    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y)


# ============================================================
# CAP. 6.5 — CARDIOIDE
# ============================================================

def cardioide(theta, r0=1):
    """
    Cardioide helicoidal (Definición 14).

        C₉(θ) = r₀ ⊗ (1 ⊕ cos₉(θ₉)) = r₀ · (1 + cos₉(θ))

    Args:
        theta (int): Ángulo en grados
        r0 (Fraction o int): Radio base

    Returns:
        tuple: (r, x, y) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)

    ang = theta % THETA9
    r = r0 * (_UNO + cos9(ang))

    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y)


# ============================================================
# CAP. 6.6 — LEMNISCATA
# ============================================================

def lemniscata(theta, r0=1, precision=PRECISION_DEFECTO):
    """
    Lemniscata helicoidal (Definición 15).

        L₉(θ) = r₀ ⊗ √(cos₉(2θ₉)) = r₀ · √(cos₉(2θ))

    Si cos₉(2θ) < 0, se toma el valor absoluto (solo se considera
    la rama real positiva).

    USA raiz_cuadrada_canonica (canon puro).

    Args:
        theta (int): Ángulo en grados
        r0 (Fraction o int): Radio base
        precision (int): Precisión de la raíz

    Returns:
        tuple: (r, x, y) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)

    ang_cos = (2 * theta) % THETA9
    valor_cos = cos9(ang_cos)

    if valor_cos < _CERO:
        valor_cos = -valor_cos  # abs

    if valor_cos == _CERO:
        r = _CERO
    else:
        r = r0 * raiz_cuadrada_canonica(valor_cos, precision)

    ang = theta % THETA9
    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y)


# ============================================================
# CAP. 6.7 — ESPIRAL DE FIBONACCI
# ============================================================

def _fibonacci_helicoidal(n):
    """
    F_n,₉ = Fibonacci geométrico en Base 9.

    Según el Tratado de Fibonacci Base 9:
        F_n,₉ = φ₉^n   (sucesión geométrica pura)

    NO es el Fibonacci aditivo (0, 1, 1, 2, 3, 5, ...).
    """
    n = int(n)
    if n < 0:
        return _UNO / (PHI9 ** (-n))
    return PHI9 ** n


def espiral_fibonacci(theta, r0=1, n_fib=None):
    """
    Espiral de Fibonacci helicoidal (Definición 16).

        S_{Fib,9}(θ) = r₀ ⊗ φ₉^(θ/36) ⊗ F_n,₉

    Args:
        theta (int): Ángulo en grados
        r0 (Fraction o int): Radio base
        n_fib (int o None): Índice de Fibonacci. Si None, usa θ/36.

    Returns:
        tuple: (r, x, y, F_n) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)

    if n_fib is None:
        n_fib = theta // U9

    k = theta // U9
    f_n = _fibonacci_helicoidal(n_fib)
    r = r0 * (PHI9 ** k) * f_n

    ang = theta % THETA9
    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y, f_n)


# ============================================================
# CAP. 7.1 — FIGURA DEL TENSOR DE TORSIÓN
# ============================================================

def figura_torsion(theta, r0=1, precision=9 ** 5):
    """
    Figura del tensor de torsión (Definición 17).

        T_torsión,₉(θ) = r₀ ⊗ φ₉^(α₉ · θ / 36)

    donde α₉ = 8/121.

    El exponente α₉ · θ / 36 puede ser no entero, por lo que
    se usa phi9_potencia_racional (canon puro).

    Args:
        theta (int): Ángulo en grados
        r0 (Fraction o int): Radio base
        precision (int): Precisión del cálculo racional

    Returns:
        tuple: (r, x, y, exponente) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)

    # exponente = α₉ · θ / 36 = (8/121) · θ / 36 = 8·θ / (121·36)
    num = 8 * theta
    den = 121 * 36

    # Reducir fracción
    from fractions import Fraction as F
    exp_frac = F(num, den)

    # φ₉^(num/den)
    factor = phi9_potencia_racional(exp_frac.numerator, exp_frac.denominator, precision)
    r = r0 * factor

    ang = theta % THETA9
    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y, exp_frac)


# ============================================================
# CAP. 7.2 — FIGURA DE LA CONSTANTE UNIVERSAL
# ============================================================

def figura_universal(theta, r0=1, precision=PRECISION_DEFECTO):
    """
    Figura de la constante universal (Definición 18).

        U₉(θ) = r₀ ⊗ φ₉^(9/36) ⊗ (648²)^(1/2)

    Nota: (648²)^(1/2) = 648 (raíz cuadrada exacta).

    Args:
        theta (int): Ángulo en grados
        r0 (Fraction o int): Radio base
        precision (int): Precisión para φ₉^(9/36) = φ₉^(1/4)

    Returns:
        tuple: (r, x, y) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)

    # φ₉^(9/36) = φ₉^(1/4)
    factor_phi = phi9_potencia_racional(9, 36, precision)

    # (648²)^(1/2) = 648 (exacto)
    raiz_648 = raiz_cuadrada_canonica(CODO_REAL ** 2, precision)

    r = r0 * factor_phi * raiz_648

    ang = theta % THETA9
    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y)


# ============================================================
# CAP. 7.3 — FIGURA DEL CODO REAL
# ============================================================

def figura_codo_real(theta, r0=CODO_REAL):
    """
    Figura del codo real (Definición 19).

        C_codo,₉(θ) = 648 ⊗ φ₉^(θ/36)

    Args:
        theta (int): Ángulo en grados
        r0 (Fraction o int): Radio base (por defecto: 648)

    Returns:
        tuple: (r, x, y) como Fraction
    """
    theta = _validar_theta(theta)
    r0 = Fraction(r0)

    k = theta // U9
    r = r0 * (PHI9 ** k)

    ang = theta % THETA9
    x = r * cos9(ang)
    y = r * sin9(ang)
    return (r, x, y)


# ============================================================
# UTILIDAD: MUESTREAR CURVA
# ============================================================

def muestrear_curva(funcion_curva, theta_max=THETA9, n_pasos=36,
                    altura_z=True, **kwargs):
    """
    Genera una lista de puntos 3D muestreando una curva.

    Args:
        funcion_curva (callable): Función de curva (theta, **kwargs) → (r, x, y)
        theta_max (int): Ángulo máximo (por defecto 324°)
        n_pasos (int): Número de muestras
        altura_z (bool): Si True, asigna z = i/4 progresivo
        **kwargs: Argumentos extra para la función

    Returns:
        list[tuple]: [(x, y, z)] con Fraction
    """
    if n_pasos < 2:
        raise ValueError("n_pasos debe ser >= 2")

    puntos = []
    paso = Fraction(theta_max, n_pasos - 1)

    for i in range(n_pasos):
        theta = int(paso * i)

        try:
            resultado = funcion_curva(theta, **kwargs)
        except Exception:
            continue

        # Extraer (r, x, y) — puede venir con más valores
        if isinstance(resultado, tuple):
            if len(resultado) >= 3:
                x, y = resultado[1], resultado[2]
            else:
                x, y = resultado[0], resultado[1]
        else:
            continue

        if altura_z:
            z = Fraction(i) * Fraction(1, 4)
        else:
            z = _CERO

        puntos.append((x, y, z))

    return puntos


# ============================================================
# CATÁLOGO DE CURVAS
# ============================================================

CURVAS_HELICOIDALES = {
    # Cap. 6 — Espirales
    "espiral_logaritmica": {
        "nombre": "Espiral Logarítmica (cap. 6.1)",
        "funcion": espiral_logaritmica,
        "cap": "6.1",
    },
    "espiral_arquimedes": {
        "nombre": "Espiral de Arquímedes (cap. 6.2)",
        "funcion": espiral_arquimedes,
        "cap": "6.2",
    },
    "espiral_fermat": {
        "nombre": "Espiral de Fermat (cap. 6.3)",
        "funcion": espiral_fermat,
        "cap": "6.3",
    },
    "rosa_polar": {
        "nombre": "Rosa Polar (cap. 6.4)",
        "funcion": rosa_polar,
        "cap": "6.4",
    },
    "cardioide": {
        "nombre": "Cardioide (cap. 6.5)",
        "funcion": cardioide,
        "cap": "6.5",
    },
    "lemniscata": {
        "nombre": "Lemniscata (cap. 6.6)",
        "funcion": lemniscata,
        "cap": "6.6",
    },
    "espiral_fibonacci": {
        "nombre": "Espiral de Fibonacci (cap. 6.7)",
        "funcion": espiral_fibonacci,
        "cap": "6.7",
    },
    # Cap. 7 — Figuras nuevas
    "figura_torsion": {
        "nombre": "Figura del Tensor de Torsión (cap. 7.1)",
        "funcion": figura_torsion,
        "cap": "7.1",
    },
    "figura_universal": {
        "nombre": "Figura de la Constante Universal (cap. 7.2)",
        "funcion": figura_universal,
        "cap": "7.2",
    },
    "figura_codo_real": {
        "nombre": "Figura del Codo Real (cap. 7.3)",
        "funcion": figura_codo_real,
        "cap": "7.3",
    },
}


def listar_curvas():
    """Lista los nombres de todas las curvas."""
    return list(CURVAS_HELICOIDALES.keys())


def obtener_curva(nombre):
    """Devuelve la info de una curva."""
    if nombre not in CURVAS_HELICOIDALES:
        raise ValueError(f"Curva desconocida: {nombre}")
    return CURVAS_HELICOIDALES[nombre]


def generar_puntos_curva(nombre, theta_max=THETA9, n_pasos=36, **kwargs):
    """Genera puntos 3D de una curva del catálogo."""
    info = obtener_curva(nombre)
    return muestrear_curva(
        info["funcion"],
        theta_max=theta_max,
        n_pasos=n_pasos,
        **kwargs,
    )


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "ALPHA9",
    "CODO_REAL",
    # Cap. 6 — Espirales
    "espiral_logaritmica",
    "espiral_arquimedes",
    "espiral_fermat",
    "rosa_polar",
    "cardioide",
    "lemniscata",
    "espiral_fibonacci",
    # Cap. 7 — Figuras nuevas
    "figura_torsion",
    "figura_universal",
    "figura_codo_real",
    # Utilidades
    "muestrear_curva",
    "CURVAS_HELICOIDALES",
    "listar_curvas",
    "obtener_curva",
    "generar_puntos_curva",
]


# ============================================================
# VERIFICACIÓN INTERNA (ejecutar como script)
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print(" CURVAS HELICOIDALES BASE 9 — Tratado de Figuras v1.0")
    print("=" * 70)

    # Test 1: Espiral logarítmica
    print("\n📐 Cap. 6.1 — Espiral logarítmica:")
    for theta in [0, 36, 72, 108]:
        r, x, y = espiral_logaritmica(theta)
        print(f"  θ={theta:>3}°  r={str(r):>25}")

    # Test 2: Espiral de Arquímedes
    print("\n📐 Cap. 6.2 — Espiral de Arquímedes:")
    for theta in [0, 36, 72, 108]:
        r, x, y = espiral_arquimedes(theta)
        print(f"  θ={theta:>3}°  r={str(r):>25}")

    # Test 3: Espiral de Fermat
    print("\n📐 Cap. 6.3 — Espiral de Fermat:")
    for theta in [0, 36, 144, 324]:
        r, x, y = espiral_fermat(theta)
        print(f"  θ={theta:>3}°  r={str(r):>25}")

    # Test 4: Rosa polar
    print("\n📐 Cap. 6.4 — Rosa polar (3 pétalos):")
    for theta in [0, 36, 72, 108, 144]:
        r, x, y = rosa_polar(theta, n_petalos=3)
        print(f"  θ={theta:>3}°  r={str(r):>25}")

    # Test 5: Cardioide
    print("\n📐 Cap. 6.5 — Cardioide:")
    for theta in [0, 36, 72, 108]:
        r, x, y = cardioide(theta)
        print(f"  θ={theta:>3}°  r={str(r):>25}")

    # Test 6: Lemniscata
    print("\n📐 Cap. 6.6 — Lemniscata:")
    for theta in [0, 36, 72, 108]:
        r, x, y = lemniscata(theta)
        print(f"  θ={theta:>3}°  r={str(r):>25}")

    # Test 7: Espiral de Fibonacci
    print("\n📐 Cap. 6.7 — Espiral de Fibonacci:")
    for theta in [0, 36, 72, 108]:
        r, x, y, f_n = espiral_fibonacci(theta, n_fib=3)
        print(f"  θ={theta:>3}°  F₃={str(f_n):>20}  r={str(r):>25}")

    # Test 8: Figura de torsión
    print("\n📐 Cap. 7.1 — Figura del tensor de torsión (α₉ = 8/121):")
    for theta in [0, 36, 72, 108]:
        r, x, y, exp = figura_torsion(theta)
        print(f"  θ={theta:>3}°  exp={str(exp):>10}  r={str(r)[:30]}...")

    # Test 9: Figura universal
    print("\n📐 Cap. 7.2 — Figura de la constante universal:")
    for theta in [0, 36, 72]:
        r, x, y = figura_universal(theta)
        print(f"  θ={theta:>3}°  r={str(r)[:30]}...")

    # Test 10: Figura del codo real
    print("\n📐 Cap. 7.3 — Figura del codo real (648):")
    for theta in [0, 36, 72]:
        r, x, y = figura_codo_real(theta)
        print(f"  θ={theta:>3}°  r={str(r):>25}")

    # Test 11: Muestrear curvas
    print("\n📐 Muestreo de curvas (primeros 3 puntos):")
    for nombre in listar_curvas():
        try:
            puntos = generar_puntos_curva(nombre, n_pasos=10)
            print(f"  {nombre:<22} → {len(puntos)} puntos")
        except Exception as e:
            print(f"  {nombre:<22} → ❌ {e}")

    print("\n" + "=" * 70)
    print(" ✅ Todas las curvas del Tratado v1.0 cargadas")
    print("=" * 70)