"""
Física Helicoidal Base 9.

Ondas, acústica y mecánica según el canon.

Referencias del canon:
- Tratado de Física de Ondas Base 9 v3.0 (corregido)
- Tratado de Cálculo Helicoidal Base 9 v2.0
- Tratado de Acústica Helicoidal Base 9 v4.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - Círculo pleno: Θ₉ = 324° (NO 360°)
    - Velocidad del sonido: c_s,9 = 342 m/s₁₀ = 420₉ m/s₉
    - Velocidad de la luz: c₉ = 9
    - Frecuencia fundamental: f₀ = 40.5 Hz
    - Factor de crecimiento radial: φ₉^(θ/36) = φ₉^k (k entero)
    - TODOS los valores son Fraction (fracciones exactas)
    - NO se usa π euclidiano, ni 2π, ni floats

CORRECCIONES v3.0 (sin contaminación euclidiana):
    - frecuencia_angular usa THETA9 (324°) en lugar de 2*PI9
    - numero_onda usa THETA9 (324°) en lugar de 2*PI9
    - onda_helicoidal usa redondeo a la retícula de U9=36°
    - nivel_intensidad y nivel_presion usan f₀ · (I/I₀) en Hz (no logaritmo)
    - factor_radial solo acepta θ múltiplo de 36
    - potencia con multiplicación explícita (sin ** de floats)
"""

from fractions import Fraction

from .constantes import PHI9, PI9, F0, CS9, C9, THETA9, U9
from .trigonometria import sin9, cos9


# ============================================================
# CONSTANTES FÍSICAS DEL CANON
# ============================================================

# Constante de Planck helicoidal
H9 = Fraction(81, 16)

# Constante gravitacional helicoidal
G9 = Fraction(81, 256)

# Constante de estructura fina helicoidal
ALPHA9 = Fraction(8, 121)

# Constante de Boltzmann helicoidal (coincide con H9 en el canon)
K_B9 = Fraction(81, 16)

# Impedancia del aire en el canon: Z_aire,9 = ρ·c_s,9 con ρ=1 → 342
Z_AIRE_9 = Fraction(CS9)


# ============================================================
# UTILIDADES INTERNAS
# ============================================================

def _redondear_reticula(fase):
    """
    Redondea una fase al múltiplo de U9 (36°) más cercano.
    Uso interno en onda_helicoidal para respetar la retícula de 36°.
    """
    fase = Fraction(fase) % THETA9
    n = int(fase / U9)
    return Fraction(n * U9)


def _factor_radial_entero(theta):
    """
    Factor de crecimiento radial φ₉^k con k entero.
    Solo acepta θ múltiplo de 36°.
    """
    theta = int(theta)
    if theta % U9 != 0:
        raise ValueError(
            f"factor_radial: θ={theta}° no es múltiplo de U9={U9}°. "
            f"El exponente debe ser entero (k ∈ ℤ)."
        )
    k = theta // U9
    return PHI9 ** k


# ============================================================
# ONDAS HELICOIDALES
# ============================================================

def onda_helicoidal(A, k, omega, x, t):
    """
    Onda armónica helicoidal.

    Según el Tratado de Cálculo v2.0:
        ψ(x, t) = A ⊗ sin₉(k₉x ⊖ ω₉t)

    La fase se calcula con aritmética de Fraction y se redondea
    a la retícula de U9 = 36° antes de aplicar sin9.

    Args:
        A (Fraction o int): Amplitud
        k (Fraction o int): Número de onda
        omega (Fraction o int): Frecuencia angular
        x (Fraction o int): Posición (grados)
        t (Fraction o int): Tiempo

    Returns:
        Fraction: Valor de la onda
    """
    A = Fraction(A)
    k = Fraction(k)
    omega = Fraction(omega)
    x = Fraction(x)
    t = Fraction(t)

    fase = (k * x - omega * t)
    fase_redondeada = _redondear_reticula(fase)
    fase_entera = int(fase_redondeada)

    return A * sin9(fase_entera)


def onda_2d(A, k, omega, x_inicio, x_fin, t):
    """
    Genera los valores de una onda helicoidal 2D en la retícula.

    Args:
        A: Amplitud
        k: Número de onda
        omega: Frecuencia angular
        x_inicio (int): Posición inicial (múltiplo de 36)
        x_fin (int): Posición final (múltiplo de 36)
        t: Tiempo

    Returns:
        list[tuple]: [(x, psi), ...]
    """
    A = Fraction(A)
    x_inicio = int(x_inicio)
    x_fin = int(x_fin)
    t = Fraction(t)

    if x_inicio % U9 != 0 or x_fin % U9 != 0:
        raise ValueError(
            "onda_2d: x_inicio y x_fin deben ser múltiplos de U9=36°."
        )

    resultados = []
    for x in range(x_inicio, x_fin + U9, U9):
        psi = onda_helicoidal(A, k, omega, x, t)
        resultados.append((Fraction(x), psi))
    return resultados


def onda_3d(A, k, omega, x_inicio, x_fin, y_inicio, y_fin, t):
    """
    Genera los valores de una onda helicoidal 3D en la retícula.

    Args:
        A: Amplitud
        k: Número de onda
        omega: Frecuencia angular
        x_inicio, x_fin: Rango en x (múltiplos de 36)
        y_inicio, y_fin: Rango en y (múltiplos de 36)
        t: Tiempo

    Returns:
        list[tuple]: [(x, y, psi), ...]
    """
    A = Fraction(A)
    x_inicio = int(x_inicio)
    x_fin = int(x_fin)
    y_inicio = int(y_inicio)
    y_fin = int(y_fin)
    t = Fraction(t)

    if any(v % U9 != 0 for v in (x_inicio, x_fin, y_inicio, y_fin)):
        raise ValueError(
            "onda_3d: x_inicio, x_fin, y_inicio, y_fin deben ser "
            "múltiplos de U9=36°."
        )

    resultados = []
    for x in range(x_inicio, x_fin + U9, U9):
        for y in range(y_inicio, y_fin + U9, U9):
            psi = onda_helicoidal(A, k, omega, x + y, t)
            resultados.append((Fraction(x), Fraction(y), psi))
    return resultados


def longitud_onda_helicoidal(f):
    """
    Longitud de onda helicoidal: λ₉ = c_s,9 / f₉.

    Con c_s,9 = 342 m/s₁₀ (420₉):
        λ₉(1) = 342
        λ₉(2) = 171

    Args:
        f (Fraction o int): Frecuencia en Hz

    Returns:
        Fraction: Longitud de onda
    """
    return Fraction(CS9) / Fraction(f)


def periodo_helicoidal(f):
    """
    Período helicoidal: T₉ = 1 / f.
    """
    return Fraction(1) / Fraction(f)


def frecuencia_angular(f):
    """
    Frecuencia angular helicoidal: ω₉ = Θ₉ · f₉ = 324 · f₉.

    CORRECCIÓN v3.0: usa THETA9 (324°), no 2π euclidiano.
    """
    return THETA9 * Fraction(f)


def numero_onda(f):
    """
    Número de onda helicoidal: k₉ = Θ₉ / λ₉ = 324 / λ₉.

    CORRECCIÓN v3.0: usa THETA9 (324°), no 2π euclidiano.
    """
    return THETA9 / longitud_onda_helicoidal(f)


# ============================================================
# ACÚSTICA HELICOIDAL
# ============================================================

def frecuencia_fundamental():
    """Frecuencia fundamental: f₀ = 40.5 Hz."""
    return F0


def velocidad_sonido():
    """Velocidad del sonido en el canon: c_s,9 = 342 m/s₁₀ = 420₉."""
    return CS9


def impedancia_acustica(densidad):
    """
    Impedancia acústica: Z_ac,9 = ρ₉ ⊗ c_s,9.
    """
    return Fraction(densidad) * CS9


def impedancia_aire():
    """Impedancia del aire: Z_aire,9 = CS9 = 342."""
    return Z_AIRE_9


def intensidad_acustica(presion, densidad):
    """
    Intensidad acústica: I₉ = p₉² / (2 · ρ₉ · c_s,9).

    CORRECCIÓN v3.0: p₉² = p₉ * p₉ (sin operador ** de floats).
    """
    presion = Fraction(presion)
    densidad = Fraction(densidad)
    return (presion * presion) / (2 * densidad * CS9)


def potencia_acustica(intensidad, area):
    """Potencia acústica: P₉ = I₉ ⊗ A₉."""
    return Fraction(intensidad) * Fraction(area)


def nivel_intensidad(I, I0=1):
    """
    Nivel de intensidad helicoidal.

    CORRECCIÓN v3.0: en Base 9 el nivel de intensidad es una
    FRECUENCIA, no un logaritmo. Se usa:

        L_I,9 = f₀ · (I₉ / I₀,₉)   [Hz]

    donde f₀ = 40.5 Hz es la frecuencia fundamental.
    """
    return F0 * (Fraction(I) / Fraction(I0))


def nivel_presion(p, p0=1):
    """
    Nivel de presión helicoidal.

    CORRECCIÓN v3.0: en Base 9 el nivel de presión es una
    FRECUENCIA, no un logaritmo. Se usa:

        L_p,9 = f₀ · (p₉ / p₀,₉)   [Hz]
    """
    return F0 * (Fraction(p) / Fraction(p0))


def frecuencias_octava(octava):
    """
    Frecuencias de una octava (12 notas cromáticas).

    Args:
        octava (int): Índice de octava (0-5)

    Returns:
        list[Fraction]: 12 frecuencias
    """
    from .frecuencia import frecuencia_canonica
    return [frecuencia_canonica(n, octava) for n in range(12)]


def doppler_binaural(f_src, v_obs, v_src, theta=36):
    """
    Efecto Doppler binaural.

    Según el Tratado de Física de Ondas v3.0:
        f_obs,9 = f_src,9 ⊗ (c_s,9 ⊕ v_obs,9)/(c_s,9 ⊕ v_src,9) ⊗ φ₉^k

    CORRECCIÓN v3.0: usa φ₉^k con k entero (θ múltiplo de 36°).
    """
    f_src = Fraction(f_src)
    v_obs = Fraction(v_obs)
    v_src = Fraction(v_src)

    factor = _factor_radial_entero(theta)
    numerador = Fraction(CS9) + v_obs
    denominador = Fraction(CS9) + v_src

    return f_src * (numerador / denominador) * factor


# ============================================================
# MECÁNICA HELICOIDAL
# ============================================================

def energia_cinetica(masa, velocidad, theta=36):
    """
    Energía cinética helicoidal.

    Según el Tratado de Cálculo v2.0:
        E_c,9 = (1/2) ⊗ m ⊗ v₉² ⊗ φ₉^k

    CORRECCIÓN v3.0:
        - v₉² = v * v (sin operador **)
        - φ₉^k con k entero
    """
    masa = Fraction(masa)
    velocidad = Fraction(velocidad)
    factor = _factor_radial_entero(theta)

    return Fraction(1, 2) * masa * (velocidad * velocidad) * factor


def energia_potencial(masa, g, altura):
    """Energía potencial: E_p = m · g · h."""
    return Fraction(masa) * Fraction(g) * Fraction(altura)


def energia_total(masa, velocidad, g, altura, theta=36):
    """Energía total helicoidal."""
    return (
        energia_cinetica(masa, velocidad, theta)
        + energia_potencial(masa, g, altura)
    )


def fuerza_newton_helicoidal(masa, aceleracion):
    """Segunda ley de Newton: F₉ = m ⊗ a₉."""
    return Fraction(masa) * Fraction(aceleracion)


def momentum_lineal(masa, velocidad):
    """Momentum lineal: p₉ = m ⊗ v₉."""
    return Fraction(masa) * Fraction(velocidad)


def energia_reposo(masa):
    """
    Energía en reposo: E₀ = m ⊗ c₉².

    CORRECCIÓN v3.0: c₉² = C9 * C9 (sin operador **).
    """
    c9 = Fraction(C9)
    return Fraction(masa) * (c9 * c9)


# ============================================================
# CONSTANTES FÍSICAS DEL CANON (diccionario)
# ============================================================

def constantes_fisicas():
    """
    Diccionario con las constantes físicas del canon.

    Incluye las constantes que faltaban en v2.4:
        ℏ₉ = 81/16, α₉ = 8/121, G₉ = 81/256, K_B9 = 81/16
    """
    return {
        "f0": {
            "valor": f"{F0} Hz",
            "descripcion": "Frecuencia fundamental (MI)",
        },
        "c_s9": {
            "valor": f"{CS9} m/s₁₀ = 420₉ m/s₉",
            "descripcion": "Velocidad del sonido",
        },
        "c9": {
            "valor": f"{C9}",
            "descripcion": "Velocidad de la luz helicoidal",
        },
        "Theta9": {
            "valor": f"{THETA9}°",
            "descripcion": "Círculo pleno helicoidal",
        },
        "u9": {
            "valor": f"{U9}°",
            "descripcion": "Unidad angular",
        },
        "phi9": {
            "valor": f"{PHI9} = 16/9",
            "descripcion": "Razón áurea helicoidal",
        },
        "pi9": {
            "valor": f"{PI9} = 256/81",
            "descripcion": "π helicoidal",
        },
        "T9": {
            "valor": "1/3",
            "descripcion": "Constante temporal",
        },
        "e9": {
            "valor": "9",
            "descripcion": "Constante exponencial",
        },
        "h9": {
            "valor": f"{H9} = 81/16",
            "descripcion": "Constante de Planck",
        },
        "G9": {
            "valor": f"{G9} = 81/256",
            "descripcion": "Constante gravitacional",
        },
        "alpha9": {
            "valor": f"{ALPHA9} = 8/121",
            "descripcion": "Estructura fina",
        },
        "K_B9": {
            "valor": f"{K_B9} = 81/16",
            "descripcion": "Constante de Boltzmann",
        },
        "Z_aire9": {
            "valor": f"{Z_AIRE_9} m/s₁₀ = 420₉",
            "descripcion": "Impedancia del aire",
        },
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "H9", "G9", "ALPHA9", "K_B9", "Z_AIRE_9",
    # Ondas
    "onda_helicoidal",
    "onda_2d",
    "onda_3d",
    "longitud_onda_helicoidal",
    "periodo_helicoidal",
    "frecuencia_angular",
    "numero_onda",
    # Acústica
    "frecuencia_fundamental",
    "velocidad_sonido",
    "impedancia_acustica",
    "impedancia_aire",
    "intensidad_acustica",
    "potencia_acustica",
    "nivel_intensidad",
    "nivel_presion",
    "frecuencias_octava",
    "doppler_binaural",
    # Mecánica
    "energia_cinetica",
    "energia_potencial",
    "energia_total",
    "fuerza_newton_helicoidal",
    "momentum_lineal",
    "energia_reposo",
    # Constantes
    "constantes_fisicas",
]