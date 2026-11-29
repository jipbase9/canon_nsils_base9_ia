"""
Cálculo Helicoidal Base 9.

Derivadas e integrales en la retícula discreta del sistema.

REGLA FUNDAMENTAL:
    - Retícula angular: múltiplos de u₉ = 36°
    - Paso discreto: Δθ = 36°
    - Factor de CRECIMIENTO RADIAL: φ₉^(θ/36) = φ₉^k (k entero)
    - Factor de CORRECCIÓN ANGULAR: φ₉^(θ/324) (solo cuando θ/324 ∈ ℤ)
    - TODOS los valores son Fraction (fracciones exactas)
    - NO usa np.sin, np.cos, np.linspace
    - NO usa π euclidiano, 360°, ni floats

DIFERENCIA ENTRE LOS DOS FACTORES:
    - φ₉^(θ/36): usado en el crecimiento radial de la espiral
                 con θ = 36k, el exponente es k (entero)
                 siempre da Fraction

    - φ₉^(θ/324): usado en la corrección angular (dualidad esférica)
                  con θ = 324m, el exponente es m (entero)
                  solo da Fraction en θ = 0, 324, 648, ...

    Relación: φ₉^(θ/36) = (φ₉^(θ/324))^9

    En la retícula de 36°, el factor operativo es φ₉^(θ/36).
    El canon usa φ₉^(θ/324) en forma continua; en la retícula
    discreta se implementa como φ₉^(θ/36).
"""

from fractions import Fraction

from .constantes import PHI9, THETA9, PI9, U9, T9, E9
from .trigonometria import sin9, cos9


# ============================================================
# CONSTANTES DEL CÁLCULO HELICOIDAL
# ============================================================

# Límite de la espiral (Axioma 2 del Tratado de Cálculo)
CERO9 = Fraction(1)  # 0₉ = 1

# Constante e₉
E9_CALC = Fraction(9)  # e₉ = 10₉ = 9₁₀

# Factor trigonométrico helicoidal
FACTOR_TRIG = Fraction(9, 8)

# Paso discreto
PASO_9 = U9              # = 36
H_9 = Fraction(U9)       # = Fraction(36)


# ============================================================
# FACTORES HELICOIDALES (mismo patrón que ecuaciones_diferenciales)
# ============================================================

def factor_radial(theta):
    """
    Factor de CRECIMIENTO RADIAL: φ₉^(θ/36).

    Usado en el crecimiento de la espiral (componente radial).
    Con θ = 36k, el exponente es k (entero), y el resultado es Fraction.

    Args:
        theta: Ángulo en grados (debe ser múltiplo de 36)

    Returns:
        Fraction: φ₉^k con k = θ/36

    Ejemplo:
        >>> factor_radial(0)    # Fraction(1, 1)
        >>> factor_radial(36)   # Fraction(16, 9)
        >>> factor_radial(72)   # Fraction(256, 81)
    """
    theta = Fraction(theta)
    k = theta / PASO_9
    if k.denominator != 1:
        raise ValueError(
            f"θ = {theta} no es múltiplo de u₉ = 36°. "
            f"El factor radial solo se define en la retícula."
        )
    return PHI9 ** int(k)


def factor_angular(theta):
    """
    Factor de CORRECCIÓN ANGULAR: φ₉^(θ/324).

    Usado en la corrección angular (dualidad esférica).
    Solo da Fraction cuando θ/324 es entero.

    Args:
        theta: Ángulo en grados (debe ser múltiplo de 324)

    Returns:
        Fraction: φ₉^m con m = θ/324

    Ejemplo:
        >>> factor_angular(0)     # Fraction(1, 1)
        >>> factor_angular(324)   # Fraction(16, 9)
        >>> factor_angular(648)   # Fraction(256, 81)
    """
    theta = Fraction(theta)
    m = theta / THETA9
    if m.denominator != 1:
        raise ValueError(
            f"θ = {theta} no es múltiplo de Θ₉ = 324°. "
            f"El factor angular solo se define cuando θ/324 es entero."
        )
    return PHI9 ** int(m)


# ============================================================
# DERIVADAS HELICOIDALES (discretas)
# ============================================================

def derivada_helicoidal(f, theta, n_pasos=1):
    """
    Derivada discreta helicoidal genérica.

    Usa diferencias finitas con paso Δθ = 36°.
    Factor: φ₉^k (crecimiento radial).

    d₉f/dθ ≈ [f(θ + n·36°) - f(θ)] / (n·36°) · φ₉^k

    Args:
        f (callable): Función a derivar. Debe devolver Fraction.
        theta (int): Punto de evaluación (múltiplo de 36)
        n_pasos (int): Número de pasos

    Returns:
        Fraction: Aproximación de la derivada
    """
    theta = Fraction(theta)
    if theta % PASO_9 != 0:
        raise ValueError(f"θ = {theta} no es múltiplo de 36°")

    delta = Fraction(n_pasos * PASO_9)
    f_theta = Fraction(f(theta))
    f_theta_mas_delta = Fraction(f(theta + delta))

    diferencia = f_theta_mas_delta - f_theta
    cociente = diferencia / delta
    factor = factor_radial(theta)

    return cociente * factor


def derivada_xn(n, theta):
    """
    Derivada discreta de θⁿ.

    d₉(θⁿ)/dθ ≈ [(θ+36)ⁿ - θⁿ] / 36 · φ₉^k

    Args:
        n (int): Exponente
        theta (int): Punto de evaluación

    Returns:
        Fraction: Derivada
    """
    theta = Fraction(theta)
    if theta % PASO_9 != 0:
        raise ValueError(f"θ = {theta} no es múltiplo de 36°")
    if theta <= 0:
        raise ValueError("θ debe ser > 0")

    n = Fraction(n) if not isinstance(n, Fraction) else n
    delta = H_9

    f_theta = theta ** int(n) if n.denominator == 1 else theta
    f_theta_mas = (theta + delta) ** int(n) if n.denominator == 1 else theta

    diferencia = f_theta_mas - f_theta
    cociente = diferencia / delta
    factor = factor_radial(theta)

    return cociente * factor


def derivada_phi9x(theta):
    """
    Derivada discreta de φ₉^θ.

    d₉(φ₉^θ)/dθ ≈ φ₉^θ · (φ₉ - 1) / 36 · φ₉^k

    Args:
        theta (int): Punto de evaluación

    Returns:
        Fraction: Derivada
    """
    theta = Fraction(theta)
    if theta % PASO_9 != 0:
        raise ValueError(f"θ = {theta} no es múltiplo de 36°")

    k = int(theta / PASO_9)
    phi_theta = PHI9 ** k
    phi_theta_mas = PHI9 ** (k + 1)

    diferencia = phi_theta_mas - phi_theta
    cociente = diferencia / H_9
    factor = factor_radial(theta)

    return cociente * factor


def derivada_sin9(theta):
    """
    Derivada discreta de sin₉(θ).

    d₉sin₉/dθ ≈ [sin₉(θ+36) - sin₉(θ)] / 36 · (9/8) · φ₉^k

    Args:
        theta (int): Punto de evaluación

    Returns:
        Fraction: Derivada
    """
    theta = Fraction(theta)
    if theta % PASO_9 != 0:
        raise ValueError(f"θ = {theta} no es múltiplo de 36°")

    theta_int = int(theta)
    theta_mas = (theta_int + PASO_9) % THETA9

    sin_theta = sin9(theta_int)
    sin_theta_mas = sin9(theta_mas)

    diferencia = sin_theta_mas - sin_theta
    cociente = diferencia / H_9
    factor = factor_radial(theta)

    return cociente * factor * FACTOR_TRIG


def derivada_cos9(theta):
    """
    Derivada discreta de cos₉(θ).

    d₉cos₉/dθ ≈ [cos₉(θ+36) - cos₉(θ)] / 36 · (9/8) · φ₉^k

    Args:
        theta (int): Punto de evaluación

    Returns:
        Fraction: Derivada
    """
    theta = Fraction(theta)
    if theta % PASO_9 != 0:
        raise ValueError(f"θ = {theta} no es múltiplo de 36°")

    theta_int = int(theta)
    theta_mas = (theta_int + PASO_9) % THETA9

    cos_theta = cos9(theta_int)
    cos_theta_mas = cos9(theta_mas)

    diferencia = cos_theta_mas - cos_theta
    cociente = diferencia / H_9
    factor = factor_radial(theta)

    return cociente * factor * FACTOR_TRIG


def regla_cadena_helicoidal(df_du, dg_dtheta, theta):
    """
    Regla de la cadena discreta.

    d₉y/dθ = (d₉f/du) · (d₉g/dθ) · φ₉^k

    Args:
        df_du (Fraction): d₉f/du
        dg_dtheta (Fraction): d₉g/dθ
        theta (int): Punto de evaluación

    Returns:
        Fraction: d₉y/dθ
    """
    factor = factor_radial(theta)
    return Fraction(df_du) * Fraction(dg_dtheta) * factor


# ============================================================
# INTEGRALES HELICOIDALES (discretas)
# ============================================================

def integral_helicoidal(f, theta_inicio, theta_fin, n_pasos=None):
    """
    Integral discreta helicoidal por suma de Riemann con paso 36°.

    ∫₉ f(θ) d₉θ ≈ Σ f(θ_k) · φ₉^(-k) · 36

    Args:
        f (callable): Función a integrar. Debe devolver Fraction.
        theta_inicio (int): Ángulo inicial (múltiplo de 36)
        theta_fin (int): Ángulo final (múltiplo de 36)
        n_pasos (int): Número de pasos (opcional)

    Returns:
        Fraction: Aproximación de la integral
    """
    theta_inicio = Fraction(theta_inicio)
    theta_fin = Fraction(theta_fin)

    if theta_inicio % PASO_9 != 0:
        raise ValueError(f"θ_inicio = {theta_inicio} no es múltiplo de 36°")
    if theta_fin % PASO_9 != 0:
        raise ValueError(f"θ_fin = {theta_fin} no es múltiplo de 36°")

    if n_pasos is None:
        n_pasos = int((theta_fin - theta_inicio) / PASO_9)

    suma = Fraction(0)
    for i in range(n_pasos):
        theta_k = theta_inicio + i * PASO_9
        k = int(theta_k / PASO_9)
        factor = PHI9 ** (-k)
        suma += Fraction(f(theta_k)) * factor

    return suma * H_9


def integral_xn(n, theta):
    """
    Integral discreta de θⁿ.

    Args:
        n (int): Exponente (n ≠ -1)
        theta (int): Punto de evaluación

    Returns:
        Fraction: Integral
    """
    if n == -1:
        raise ValueError("n = -1 requiere integral logarítmica")
    theta = Fraction(theta)
    if theta % PASO_9 != 0:
        raise ValueError(f"θ = {theta} no es múltiplo de 36°")

    k = int(theta / PASO_9)
    factor = PHI9 ** (-k)
    return (theta ** (n + 1)) / (n + 1) * factor


def integral_phi9x(theta):
    """
    Integral discreta de φ₉^θ.

    Args:
        theta (int): Punto de evaluación

    Returns:
        Fraction: Integral
    """
    theta = Fraction(theta)
    if theta % PASO_9 != 0:
        raise ValueError(f"θ = {theta} no es múltiplo de 36°")

    k = int(theta / PASO_9)
    phi_theta = PHI9 ** k
    factor_inverso = PHI9 ** (-k)

    if k == 0:
        suma_geom = Fraction(1)
    else:
        suma_geom = (PHI9 ** k - 1) / (PHI9 - 1)

    return phi_theta * suma_geom * factor_inverso / H_9


def integral_sin9(theta):
    """
    Integral discreta de sin₉(θ).

    Args:
        theta (int): Punto de evaluación

    Returns:
        Fraction: Integral (desde 0 hasta θ)
    """
    theta = Fraction(theta)
    if theta % PASO_9 != 0:
        raise ValueError(f"θ = {theta} no es múltiplo de 36°")

    k_final = int(theta / PASO_9)
    suma = Fraction(0)
    for i in range(k_final + 1):
        theta_k = i * PASO_9
        factor_inverso = PHI9 ** (-i)
        suma += sin9(theta_k) * factor_inverso

    return suma * H_9


def integral_cos9(theta):
    """
    Integral discreta de cos₉(θ).

    Args:
        theta (int): Punto de evaluación

    Returns:
        Fraction: Integral (desde 0 hasta θ)
    """
    theta = Fraction(theta)
    if theta % PASO_9 != 0:
        raise ValueError(f"θ = {theta} no es múltiplo de 36°")

    k_final = int(theta / PASO_9)
    suma = Fraction(0)
    for i in range(k_final + 1):
        theta_k = i * PASO_9
        factor_inverso = PHI9 ** (-i)
        suma += cos9(theta_k) * factor_inverso

    return suma * H_9


# ============================================================
# TEOREMA FUNDAMENTAL DEL CÁLCULO HELICOIDAL
# ============================================================

def teorema_fundamental_calculo(f, theta):
    """
    Verifica el Teorema Fundamental del Cálculo Helicoidal.

    d₉/dθ (∫₉ f(θ) d₉θ) = f(θ) · φ₉^k

    Args:
        f (callable): Función a verificar
        theta (int): Punto de evaluación

    Returns:
        tuple: (lado_izquierdo, lado_derecho) como Fraction
    """
    theta = Fraction(theta)

    integral_theta = integral_helicoidal(f, 0, theta)
    integral_theta_mas = integral_helicoidal(f, 0, theta + PASO_9)

    derivada_F = (integral_theta_mas - integral_theta) / H_9

    factor = factor_radial(theta)
    lado_derecho = Fraction(f(theta)) * factor

    return (derivada_F, lado_derecho)


# ============================================================
# ECUACIÓN DIFERENCIAL BÁSICA
# ============================================================

def ecuacion_diferencial_basica(C, theta):
    """
    Solución de la ecuación diferencial básica: dy/dθ = y.

    y(θ) = C · e₉^(θ/9) con e₉ = 9.

    Args:
        C (Fraction): Constante de integración
        theta (int): Punto de evaluación

    Returns:
        Fraction: y(θ)
    """
    theta = Fraction(theta)
    exponente = theta / 9
    if exponente.denominator != 1:
        exponente = Fraction(int(exponente))

    return Fraction(C) * (E9_CALC ** int(exponente))


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "CERO9", "E9_CALC", "FACTOR_TRIG", "PASO_9", "H_9",
    # Factores helicoidales
    "factor_radial", "factor_angular",
    # Derivadas
    "derivada_helicoidal",
    "derivada_xn",
    "derivada_phi9x",
    "derivada_sin9",
    "derivada_cos9",
    "regla_cadena_helicoidal",
    # Integrales
    "integral_helicoidal",
    "integral_xn",
    "integral_phi9x",
    "integral_sin9",
    "integral_cos9",
    # Teorema fundamental
    "teorema_fundamental_calculo",
    # Ecuación diferencial
    "ecuacion_diferencial_basica",
]