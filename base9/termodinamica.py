"""
Termodinámica Helicoidal Base 9.

Leyes, entropía, ciclos y máquinas térmicas según el canon.

Referencias del canon:
- Tratado de Termodinámica Helicoidal (derivado del Código Fuente)
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - R₉ = 81/16 (constante de gases)
    - k_B,9 = 81/16 (constante de Boltzmann)
    - σ₉ = 9/8 (Stefan-Boltzmann)
    - e₉ = 9 (constante exponencial)
    - S → 0₉ = 1 cuando T → 0 (ausencia de cero absoluto)
    - NO se usa ln euclidiano → se usa log₉
    - NO se usa e euclidiano → se usa e₉ = 9
    - TODOS los valores son Fraction
    - Los logs se reformulan: solo aceptan ratios que sean potencias de 9

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba math.log, float(R_9), float(PHI9), float(E9), 1e-9
    - Ahora: usa Fraction y log₉ reformulado (solo potencias de 9)
    - Las funciones de entropía solo aceptan ratios que sean potencias de 9
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, E9, F0
from .calculo import factor_radial


# ============================================================
# CONSTANTES TERMODINÁMICAS DEL CANON
# ============================================================

# Constante de gases helicoidal
R_9 = Fraction(81, 16)

# Constante de Boltzmann helicoidal
K_B_9 = Fraction(81, 16)

# Constante de Stefan-Boltzmann helicoidal
SIGMA_9 = Fraction(9, 8)

# Cero absoluto helicoidal (límite de la espiral)
CERO_9 = Fraction(1)

# Temperatura de referencia
T_REF_9 = Fraction(18)

# Fracciones auxiliares
_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# UTILIDAD: LOGARITMO BASE 9 REFORMULADO
# ============================================================

def log9_exacto(ratio):
    """
    Logaritmo base 9 exacto (solo potencias de 9).

    En lugar de log₉(x) = ln(x)/ln(9) (irracional),
    devuelve el exponente k tal que 9^k = ratio.

    Args:
        ratio (Fraction): Ratio x/y

    Returns:
        Fraction: Exponente k

    Raises:
        ValueError: Si el ratio no es potencia exacta de 9
    """
    ratio = Fraction(ratio)

    if ratio == _CERO:
        raise ValueError("No existe log₉(0)")

    # Buscar k entero tal que 9^k = ratio
    for k in range(-40, 41):
        if Fraction(9) ** k == ratio:
            return Fraction(k)

    raise ValueError(
        f"log9_exacto: el ratio {ratio} no es potencia exacta de 9. "
        f"Solo se admiten ratios que sean potencias de 9."
    )


# ============================================================
# LEYES DE LA TERMODINÁMICA
# ============================================================

def primera_ley(Q, W):
    """
    Primera ley de la termodinámica.

        ΔU = Q - W

    Args:
        Q (Fraction): Calor absorbido
        W (Fraction): Trabajo realizado

    Returns:
        Fraction: ΔU
    """
    return Fraction(Q) - Fraction(W)


def segunda_ley_entropia(Q, T):
    """
    Segunda ley: cambio de entropía.

        ΔS = Q / T

    Args:
        Q (Fraction): Calor transferido
        T (Fraction): Temperatura

    Returns:
        Fraction: ΔS
    """
    Q = Fraction(Q)
    T = Fraction(T)
    if T == _CERO:
        raise ValueError("T no puede ser cero")
    return Q / T


def tercera_ley():
    """
    Tercera ley de la termodinámica.

    En el canon Base 9:
        S → 0₉ = 1 cuando T → 0

    (A diferencia del canon euclidiano, donde S → 0.)

    Returns:
        Fraction: 0₉ = 1
    """
    return CERO_9


def ley_cero(TA, TB, TC):
    """
    Ley cero de la termodinámica (reformulada).

    Si TA = TB y TB = TC, entonces TA = TC.

    En base 9, la igualdad se hace exacta (sin tolerancia).

    Args:
        TA, TB, TC (Fraction): Temperaturas

    Returns:
        bool: True si están en equilibrio térmico
    """
    TA = Fraction(TA)
    TB = Fraction(TB)
    TC = Fraction(TC)
    return TA == TB and TB == TC


def ley_cero_helicoidal(TA, TB, TC):
    """
    Ley cero con operador helicoidal ⊖.

    Args:
        TA, TB, TC (Fraction): Temperaturas

    Returns:
        bool: True si están en equilibrio térmico
    """
    return ley_cero(TA, TB, TC)


# ============================================================
# GASES IDEALES
# ============================================================

def ecuacion_gases_ideales(P, V, n, R=None, T=None):
    """
    Ecuación de gases ideales helicoidal.

        P · V = n · R₉ · T

    Args:
        P (Fraction): Presión
        V (Fraction): Volumen
        n (Fraction): Moles
        R (Fraction): Constante de gases (default: 81/16)
        T (Fraction): Temperatura (si None, se despeja)

    Returns:
        Fraction: T o residuo de la ecuación
    """
    if R is None:
        R = R_9

    P = Fraction(P)
    V = Fraction(V)
    n = Fraction(n)
    R = Fraction(R)

    if T is None:
        if n * R == _CERO:
            raise ValueError("n·R no puede ser cero")
        return P * V / (n * R)

    T = Fraction(T)
    return P * V - n * R * T


def energia_interna_gas_ideal(n, Cv, T):
    """
    Energía interna de un gas ideal.

        U = n · Cv · T

    Args:
        n (Fraction): Moles
        Cv (Fraction): Calor específico a volumen constante
        T (Fraction): Temperatura

    Returns:
        Fraction: U
    """
    return Fraction(n) * Fraction(Cv) * Fraction(T)


def entalpia(U, P, V):
    """
    Entalpía.

        H = U + P·V

    Args:
        U (Fraction): Energía interna
        P (Fraction): Presión
        V (Fraction): Volumen

    Returns:
        Fraction: H
    """
    return Fraction(U) + Fraction(P) * Fraction(V)


# ============================================================
# PROCESOS TERMODINÁMICOS
# ============================================================

def proceso_isotermo(P1, V1, V2):
    """
    Proceso isotermo: P₁V₁ = P₂V₂.

    Returns:
        Fraction: P₂
    """
    P1 = Fraction(P1)
    V1 = Fraction(V1)
    V2 = Fraction(V2)
    if V2 == _CERO:
        raise ValueError("V2 no puede ser cero")
    return P1 * V1 / V2


def proceso_adiabatico(P1, V1, V2, gamma=None):
    """
    Proceso adiabático.

        P₁V₁^γ = P₂V₂^γ

    En el canon Base 9, γ = φ₉ = 16/9.

    ADVERTENCIA: si γ no es entero, el resultado puede ser irracional.
    Solo se admiten valores de γ que den potencias racionales.

    Args:
        P1 (Fraction): Presión inicial
        V1 (Fraction): Volumen inicial
        V2 (Fraction): Volumen final
        gamma (Fraction): Coeficiente adiabático (default: φ₉ = 16/9)

    Returns:
        Fraction: P₂

    Raises:
        ValueError: Si γ no es entero
    """
    if gamma is None:
        gamma = PHI9

    P1 = Fraction(P1)
    V1 = Fraction(V1)
    V2 = Fraction(V2)
    gamma = Fraction(gamma)

    if gamma.denominator != 1:
        raise ValueError(
            f"proceso_adiabatico: γ = {gamma} no es entero. "
            f"En base 9, solo se admiten exponentes enteros."
        )

    if V2 == _CERO:
        raise ValueError("V2 no puede ser cero")

    return P1 * (V1 / V2) ** int(gamma)


def proceso_isocoro(P1, T1, T2):
    """Proceso isocoro: P₁/T₁ = P₂/T₂."""
    P1 = Fraction(P1)
    T1 = Fraction(T1)
    T2 = Fraction(T2)
    if T1 == _CERO:
        raise ValueError("T1 no puede ser cero")
    return P1 * T2 / T1


def proceso_isobaro(V1, T1, T2):
    """Proceso isobaro: V₁/T₁ = V₂/T₂."""
    V1 = Fraction(V1)
    T1 = Fraction(T1)
    T2 = Fraction(T2)
    if T1 == _CERO:
        raise ValueError("T1 no puede ser cero")
    return V1 * T2 / T1


def proceso_politropico(P1, V1, V2, n):
    """
    Proceso politrópico: P₁V₁ⁿ = P₂V₂ⁿ.

    Solo se admiten valores enteros de n.

    Args:
        P1 (Fraction): Presión inicial
        V1 (Fraction): Volumen inicial
        V2 (Fraction): Volumen final
        n (int): Índice politrópico (entero)

    Returns:
        Fraction: P₂
    """
    P1 = Fraction(P1)
    V1 = Fraction(V1)
    V2 = Fraction(V2)
    n = Fraction(n)

    if n.denominator != 1:
        raise ValueError(
            f"proceso_politropico: n = {n} no es entero. "
            f"En base 9, solo se admiten exponentes enteros."
        )

    if V2 == _CERO:
        raise ValueError("V2 no puede ser cero")

    return P1 * (V1 / V2) ** int(n)


def trabajo_isotermo(n, R, T, V1, V2):
    """
    Trabajo en proceso isotermo.

        W = n · R₉ · T · log₉(V₂/V₁)

    En base 9, log₉ solo se define para potencias de 9.

    Args:
        n (Fraction): Moles
        R (Fraction): Constante de gases
        T (Fraction): Temperatura
        V1 (Fraction): Volumen inicial
        V2 (Fraction): Volumen final

    Returns:
        Fraction: W

    Raises:
        ValueError: Si V2/V1 no es potencia de 9
    """
    n = Fraction(n)
    R = Fraction(R)
    T = Fraction(T)
    V1 = Fraction(V1)
    V2 = Fraction(V2)

    if V1 == _CERO:
        raise ValueError("V1 no puede ser cero")

    ratio = V2 / V1
    log = log9_exacto(ratio)

    return n * R * T * log


# ============================================================
# ENTROPÍA
# ============================================================

def entropia_boltzmann(W, k_B=None):
    """
    Entropía de Boltzmann helicoidal.

        S = k_B,9 · log₉(W)

    En base 9, log₉ solo se define para potencias de 9.

    Args:
        W (Fraction): Número de microestados (potencia de 9)
        k_B (Fraction): Constante de Boltzmann (default: 81/16)

    Returns:
        Fraction: S

    Raises:
        ValueError: Si W no es potencia de 9
    """
    if k_B is None:
        k_B = K_B_9

    W = Fraction(W)
    log = log9_exacto(W)

    return Fraction(k_B) * log


def entropia_cambio_gas(n, Cv, T1, T2):
    """
    Cambio de entropía de un gas ideal.

        ΔS = n · Cv · log₉(T₂/T₁)

    Solo se admite si T2/T1 es potencia de 9.
    """
    n = Fraction(n)
    Cv = Fraction(Cv)
    T1 = Fraction(T1)
    T2 = Fraction(T2)

    if T1 == _CERO:
        raise ValueError("T1 no puede ser cero")

    ratio = T2 / T1
    log = log9_exacto(ratio)

    return n * Cv * log


def entropia_mezcla(n1, n2, V1, V2):
    """
    Entropía de mezcla de gases ideales.

        ΔS = n₁·log₉((V₁+V₂)/V₁) + n₂·log₉((V₁+V₂)/V₂)

    Solo se admite si los ratios son potencias de 9.
    """
    n1 = Fraction(n1)
    n2 = Fraction(n2)
    V1 = Fraction(V1)
    V2 = Fraction(V2)

    if V1 == _CERO or V2 == _CERO:
        raise ValueError("V1 y V2 no pueden ser cero")

    ratio1 = (V1 + V2) / V1
    ratio2 = (V1 + V2) / V2

    log1 = log9_exacto(ratio1)
    log2 = log9_exacto(ratio2)

    return n1 * log1 + n2 * log2


# ============================================================
# CICLOS TERMODINÁMICOS
# ============================================================

def ciclo_carnot(T_caliente, T_frio, delta_theta=36):
    """
    Rendimiento de Carnot helicoidal.

        η = (1 - T_frio/T_caliente) · φ₉^k

    Args:
        T_caliente (Fraction): Temperatura de la fuente caliente
        T_frio (Fraction): Temperatura de la fuente fría
        delta_theta (int): Ángulo helicoidal (múltiplo de 36)

    Returns:
        Fraction: Rendimiento
    """
    T_caliente = Fraction(T_caliente)
    T_frio = Fraction(T_frio)

    if T_caliente == _CERO:
        raise ValueError("T_caliente no puede ser cero")

    factor = factor_radial(delta_theta)
    return (_UNO - T_frio / T_caliente) * factor


def trabajo_carnot(Q_caliente, T_caliente, T_frio, delta_theta=36):
    """Trabajo del ciclo de Carnot."""
    eta = ciclo_carnot(T_caliente, T_frio, delta_theta)
    return eta * Fraction(Q_caliente)


def cop_refrigerador(T_frio, T_caliente):
    """COP de un refrigerador."""
    T_frio = Fraction(T_frio)
    T_caliente = Fraction(T_caliente)
    if T_caliente == T_frio:
        raise ValueError("T_caliente debe ser distinto de T_frio")
    return T_frio / (T_caliente - T_frio)


def cop_bomba_calor(T_frio, T_caliente):
    """COP de una bomba de calor."""
    T_frio = Fraction(T_frio)
    T_caliente = Fraction(T_caliente)
    if T_caliente == T_frio:
        raise ValueError("T_caliente debe ser distinto de T_frio")
    return T_caliente / (T_caliente - T_frio)


# ============================================================
# TRANSFERENCIA DE CALOR
# ============================================================

def conduccion_calor(k, A, dT, dx):
    """
    Conducción de calor (Ley de Fourier).

        Q/t = k · A · dT/dx
    """
    k = Fraction(k)
    A = Fraction(A)
    dT = Fraction(dT)
    dx = Fraction(dx)
    if dx == _CERO:
        raise ValueError("dx no puede ser cero")
    return k * A * dT / dx


def conveccion_calor(h, A, dT):
    """
    Convección de calor (Ley de Newton).

        Q/t = h · A · dT
    """
    return Fraction(h) * Fraction(A) * Fraction(dT)


def radiacion_stefan_boltzmann(epsilon, A, T, sigma=None):
    """
    Radiación de Stefan-Boltzmann helicoidal.

        P = ε · σ₉ · A · T⁴

    Args:
        epsilon (Fraction): Emisividad
        A (Fraction): Área
        T (Fraction): Temperatura
        sigma (Fraction): Constante de Stefan-Boltzmann (default: 9/8)

    Returns:
        Fraction: Potencia radiada
    """
    if sigma is None:
        sigma = SIGMA_9

    epsilon = Fraction(epsilon)
    A = Fraction(A)
    T = Fraction(T)
    sigma = Fraction(sigma)

    return epsilon * sigma * A * T ** 4


def ley_newton_enfriamiento(T, T_amb, k, t):
    """
    Ley de enfriamiento de Newton helicoidal.

        T(t) = T_amb + (T₀ - T_amb) · 9^(-k·t/9)

    donde e₉ = 9. Solo se admite si k·t/9 es entero.

    Args:
        T (Fraction): Temperatura inicial
        T_amb (Fraction): Temperatura ambiente
        k (Fraction): Constante de enfriamiento
        t (Fraction): Tiempo

    Returns:
        Fraction: Temperatura en el tiempo t

    Raises:
        ValueError: Si k·t/9 no es entero
    """
    T = Fraction(T)
    T_amb = Fraction(T_amb)
    k = Fraction(k)
    t = Fraction(t)

    exponente = k * t / 9
    if exponente.denominator != 1:
        raise ValueError(
            f"ley_newton_enfriamiento: k·t/9 = {exponente} no es entero. "
            f"Solo se admiten valores enteros."
        )

    factor = Fraction(9) ** int(exponente)
    if factor == _CERO:
        raise ValueError("9^exponente no puede ser cero")

    return T_amb + (T - T_amb) / factor


# ============================================================
# POTENCIALES TERMODINÁMICOS
# ============================================================

def energia_libre_helmholtz(U, T, S):
    """Energía libre de Helmholtz: F = U - TS."""
    return Fraction(U) - Fraction(T) * Fraction(S)


def energia_libre_gibbs(H, T, S):
    """Energía libre de Gibbs: G = H - TS."""
    return Fraction(H) - Fraction(T) * Fraction(S)


def entalpia_libre(G, T, S):
    """Entalpía libre: H = G + TS."""
    return Fraction(G) + Fraction(T) * Fraction(S)


def potencial_gran_canonico(U, T, S, mu, N):
    """Potencial gran canónico: Ω = U - TS - μN."""
    return (
        Fraction(U)
        - Fraction(T) * Fraction(S)
        - Fraction(mu) * Fraction(N)
    )


# ============================================================
# CONSTANTES TERMODINÁMICAS
# ============================================================

def constantes_termodinamicas():
    """
    Diccionario con las constantes termodinámicas del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "R_9": {"valor": str(R_9), "descripcion": "Constante de gases helicoidal"},
        "K_B_9": {"valor": str(K_B_9), "descripcion": "Constante de Boltzmann helicoidal"},
        "SIGMA_9": {"valor": str(SIGMA_9), "descripcion": "Constante de Stefan-Boltzmann"},
        "CERO_9": {"valor": str(CERO_9), "descripcion": "Cero absoluto helicoidal (0₉ = 1)"},
        "T_REF_9": {"valor": str(T_REF_9), "descripcion": "Temperatura de referencia (18)"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
        "e_9": {"valor": "9", "descripcion": "Constante exponencial"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "R_9", "K_B_9", "SIGMA_9", "CERO_9", "T_REF_9",
    # Utilidad
    "log9_exacto",
    # Leyes
    "primera_ley", "segunda_ley_entropia", "tercera_ley", "ley_cero",
    "ley_cero_helicoidal",
    # Gases ideales
    "ecuacion_gases_ideales", "energia_interna_gas_ideal", "entalpia",
    # Procesos
    "proceso_isotermo", "proceso_adiabatico",
    "proceso_isocoro", "proceso_isobaro", "proceso_politropico",
    "trabajo_isotermo",
    # Entropía
    "entropia_boltzmann", "entropia_cambio_gas", "entropia_mezcla",
    # Ciclos
    "ciclo_carnot", "trabajo_carnot",
    "cop_refrigerador", "cop_bomba_calor",
    # Transferencia
    "conduccion_calor", "conveccion_calor",
    "radiacion_stefan_boltzmann", "ley_newton_enfriamiento",
    # Potenciales
    "energia_libre_helmholtz", "energia_libre_gibbs",
    "entalpia_libre", "potencial_gran_canonico",
    # Constantes
    "constantes_termodinamicas",
]