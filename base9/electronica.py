"""
Electrónica Helicoidal Base 9.

Circuitos, semiconductores y amplificadores
según el canon.

Referencias del canon:
- Tratado de Electrónica Helicoidal (derivado del Código Fuente)
- Tratado de Electromagnetismo v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - e₉ = 9 (NO e euclidiano)
    - π₉ = 256/81 (NO π euclidiano)
    - log₉ en lugar de log10
    - φ₉ = 16/9
    - TODOS los valores son Fraction
    - Las raíces se reformulan como cuadrados
    - Los logs se reformulan: solo potencias exactas de 9

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba math.log, math.sqrt, float(PHI9), float(PI9), complejos
    - Ahora: usa Fraction, retícula de 36°, pares (R, X) para impedancias
    - filtro_rlc_resonancia → resonancia_cuadrado
    - impedancias → pares (R, X)
    - rms → rms_cuadrado
"""

from fractions import Fraction

from .constantes import PHI9, PI9, E9, U9
from .calculo import factor_radial
from .termodinamica import log9_exacto


# ============================================================
# CONSTANTES DE ELECTRÓNICA DEL CANON
# ============================================================

# Constante exponencial
E9_ELEC = Fraction(9)

# Voltaje térmico helicoidal
V_T_9 = Fraction(26, 1000)

# Corriente de saturación
I_S_9 = Fraction(1, 10**12)

# Fracciones auxiliares
_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# CIRCUITOS BÁSICOS
# ============================================================

def ley_ohm(V=None, I=None, R=None):
    """
    V = I · R.

    Devuelve el valor faltante.

    Args:
        V (Fraction): Voltaje
        I (Fraction): Corriente
        R (Fraction): Resistencia

    Returns:
        Fraction: Valor calculado
    """
    if V is None:
        return Fraction(I) * Fraction(R)
    if I is None:
        R = Fraction(R)
        if R == _CERO:
            raise ValueError("R no puede ser cero")
        return Fraction(V) / R
    if R is None:
        I = Fraction(I)
        if I == _CERO:
            raise ValueError("I no puede ser cero")
        return Fraction(V) / I


def potencia_electrica(V=None, I=None, R=None):
    """
    P = V·I = I²·R = V²/R.
    """
    if V is not None and I is not None:
        return Fraction(V) * Fraction(I)
    if I is not None and R is not None:
        return Fraction(I) ** 2 * Fraction(R)
    if V is not None and R is not None:
        R = Fraction(R)
        if R == _CERO:
            raise ValueError("R no puede ser cero")
        return Fraction(V) ** 2 / R
    raise ValueError("Se necesitan al menos dos parámetros")


def resistencias_serie(resistencias):
    """R_eq = Σ R_i."""
    return sum(Fraction(r) for r in resistencias)


def resistencias_paralelo(resistencias):
    """1/R_eq = Σ 1/R_i."""
    suma = sum(_UNO / Fraction(r) for r in resistencias)
    if suma == _CERO:
        raise ValueError("La suma de inversos no puede ser cero")
    return _UNO / suma


def capacitores_serie(capacitores):
    """1/C_eq = Σ 1/C_i."""
    suma = sum(_UNO / Fraction(c) for c in capacitores)
    if suma == _CERO:
        raise ValueError("La suma de inversos no puede ser cero")
    return _UNO / suma


def capacitores_paralelo(capacitores):
    """C_eq = Σ C_i."""
    return sum(Fraction(c) for c in capacitores)


def inductores_serie(inductores):
    """L_eq = Σ L_i."""
    return sum(Fraction(l) for l in inductores)


def inductores_paralelo(inductores):
    """1/L_eq = Σ 1/L_i."""
    suma = sum(_UNO / Fraction(l) for l in inductores)
    if suma == _CERO:
        raise ValueError("La suma de inversos no puede ser cero")
    return _UNO / suma


# ============================================================
# DIVISORES
# ============================================================

def divisor_voltaje(V_in, R1, R2):
    """V_out = V_in · R2 / (R1 + R2)."""
    V_in = Fraction(V_in)
    R1 = Fraction(R1)
    R2 = Fraction(R2)
    den = R1 + R2
    if den == _CERO:
        raise ValueError("R1 + R2 no puede ser cero")
    return V_in * R2 / den


def divisor_corriente(I_in, R1, R2):
    """I_1 = I_in · R2 / (R1 + R2)."""
    I_in = Fraction(I_in)
    R1 = Fraction(R1)
    R2 = Fraction(R2)
    den = R1 + R2
    if den == _CERO:
        raise ValueError("R1 + R2 no puede ser cero")
    return I_in * R2 / den


# ============================================================
# LEYES DE KIRCHHOFF
# ============================================================

def ley_kirchhoff_corriente(corrientes):
    """Σ I_i = 0."""
    return sum(Fraction(c) for c in corrientes)


def ley_kirchhoff_voltaje(voltajes):
    """Σ V_i = 0."""
    return sum(Fraction(v) for v in voltajes)


# ============================================================
# SEMICONDUCTORES
# ============================================================

def corriente_diodo(V, I_s=None, n=1, V_T=None, k=1):
    """
    Ecuación del diodo de Shockley helicoidal.

        I = I_s · (9^k - 1)

    donde k = V / (n · V_T).

    Solo se admite si k es entero.

    Args:
        V (Fraction): Voltaje
        I_s (Fraction): Corriente de saturación
        n (int): Factor de idealidad
        V_T (Fraction): Voltaje térmico
        k (int): Exponente (si None, se calcula de V/(n·V_T))

    Returns:
        Fraction: Corriente

    Raises:
        ValueError: Si k no es entero
    """
    if I_s is None:
        I_s = I_S_9
    if V_T is None:
        V_T = V_T_9

    V = Fraction(V)
    I_s = Fraction(I_s)
    V_T = Fraction(V_T)
    n = Fraction(n)

    if V_T == _CERO or n == _CERO:
        raise ValueError("V_T y n no pueden ser cero")

    exponente = V / (n * V_T)

    if exponente.denominator != 1:
        raise ValueError(
            f"corriente_diodo: V/(n·V_T) = {exponente} no es entero. "
            f"Solo se admiten valores enteros."
        )

    return I_s * (Fraction(9) ** int(exponente) - _UNO)


def corriente_transistor_emisor(I_B, beta):
    """I_C = β · I_B."""
    return Fraction(beta) * Fraction(I_B)


def corriente_base(I_C, beta):
    """I_B = I_C / β."""
    beta = Fraction(beta)
    if beta == _CERO:
        raise ValueError("β no puede ser cero")
    return Fraction(I_C) / beta


def ganancia_amplificador(V_out, V_in):
    """A = V_out / V_in."""
    V_in = Fraction(V_in)
    if V_in == _CERO:
        raise ValueError("V_in no puede ser cero")
    return Fraction(V_out) / V_in


def ganancia_db_electronica(A):
    """
    Ganancia en dB₉ (voltaje).

        20 · log₉(A)

    Solo se admite si A es potencia exacta de 9.

    Args:
        A (Fraction): Ganancia

    Returns:
        Fraction: Ganancia en dB₉

    Raises:
        ValueError: Si A no es potencia de 9
    """
    A = Fraction(A)
    if A <= _CERO:
        raise ValueError("A debe ser positivo")

    log = log9_exacto(A)
    return 20 * log


def ancho_banda_ganancia(f_T, A):
    """GBW = f_T · A."""
    return Fraction(f_T) * Fraction(A)


# ============================================================
# AMPLIFICADORES OPERACIONALES
# ============================================================

def amplificador_inversor(R_in, R_f):
    """A = -R_f / R_in."""
    R_in = Fraction(R_in)
    if R_in == _CERO:
        raise ValueError("R_in no puede ser cero")
    return -Fraction(R_f) / R_in


def amplificador_no_inversor(R_in, R_f):
    """A = 1 + R_f / R_in."""
    R_in = Fraction(R_in)
    if R_in == _CERO:
        raise ValueError("R_in no puede ser cero")
    return _UNO + Fraction(R_f) / R_in


def integrador_rc(R, C):
    """Frecuencia de corte del integrador: f_c = 1/(2·π₉·R·C)."""
    R = Fraction(R)
    C = Fraction(C)
    if R == _CERO or C == _CERO:
        raise ValueError("R y C no pueden ser cero")
    return Fraction(1) / (2 * PI9 * R * C)

# ============================================================
# FILTROS
# ============================================================

def filtro_rc_pasa_bajos(R, C):
    """f_c = 1 / (2·π₉·R·C)."""
    R = Fraction(R)
    C = Fraction(C)
    if R == _CERO or C == _CERO:
        raise ValueError("R y C no pueden ser cero")
    return Fraction(1) / (2 * PI9 * R * C)


def filtro_rl_pasa_altos(R, L):
    """f_c = R / (2·π₉·L)."""
    R = Fraction(R)
    L = Fraction(L)
    if L == _CERO:
        raise ValueError("L no puede ser cero")
    return R / (2 * PI9 * L)


def resonancia_cuadrado(L, C):
    """
    Cuadrado de la frecuencia de resonancia.

    En lugar de f₀ = 1/(2π₉√(LC)), devuelve f₀².

    f₀² = 1 / (4·π₉²·L·C)

    Args:
        L (Fraction): Inductancia
        C (Fraction): Capacitancia

    Returns:
        Fraction: f₀²
    """
    L = Fraction(L)
    C = Fraction(C)
    if L == _CERO or C == _CERO:
        raise ValueError("L y C no pueden ser cero")
    return _UNO / (4 * PI9 ** 2 * L * C)


def factor_calidad_cuadrado(R, L, C):
    """
    Cuadrado del factor de calidad.

    En lugar de Q = (1/R)·√(L/C), devuelve Q².

    Q² = L / (R²·C)
    """
    R = Fraction(R)
    L = Fraction(L)
    C = Fraction(C)
    if R == _CERO or C == _CERO:
        raise ValueError("R y C no pueden ser cero")
    return L / (R ** 2 * C)


def frecuencia_corte_9(f_c, k=1):
    """
    Frecuencia de corte helicoidal.

        f_9 = f_c · φ₉^k

    Args:
        f_c (Fraction): Frecuencia de corte
        k (int): Exponente entero

    Returns:
        Fraction: Frecuencia helicoidal
    """
    return Fraction(f_c) * (PHI9 ** int(k))


# ============================================================
# IMPEDANCIAS (como pares R, X)
# ============================================================

def impedancia_rc(R, C, omega):
    """
    Impedancia RC como par (R, X).

    Z = R + 1/(iωC) → (R, -1/(ωC))
    """
    R = Fraction(R)
    C = Fraction(C)
    omega = Fraction(omega)

    if C == _CERO or omega == _CERO:
        raise ValueError("C y omega no pueden ser cero")

    return (R, -_UNO / (omega * C))


def impedancia_rl(R, L, omega):
    """
    Impedancia RL como par (R, X).

    Z = R + iωL → (R, ωL)
    """
    R = Fraction(R)
    L = Fraction(L)
    omega = Fraction(omega)

    return (R, omega * L)


def impedancia_rlc(R, L, C, omega):
    """
    Impedancia RLC como par (R, X).

    Z = R + iωL + 1/(iωC) → (R, ωL - 1/(ωC))
    """
    R = Fraction(R)
    L = Fraction(L)
    C = Fraction(C)
    omega = Fraction(omega)

    if C == _CERO or omega == _CERO:
        raise ValueError("C y omega no pueden ser cero")

    X = omega * L - _UNO / (omega * C)
    return (R, X)


def resonancia_lc_cuadrado(L, C):
    """
    Cuadrado de la frecuencia de resonancia LC.

    ω₀² = 1/(L·C)
    """
    L = Fraction(L)
    C = Fraction(C)
    if L == _CERO or C == _CERO:
        raise ValueError("L y C no pueden ser cero")
    return _UNO / (L * C)


# ============================================================
# TRANSISTORES
# ============================================================

def punto_q_transistor(V_CC, R_C, I_C):
    """V_CE = V_CC - I_C · R_C."""
    return Fraction(V_CC) - Fraction(I_C) * Fraction(R_C)


def transconductancia(I_C, V_T=None):
    """g_m = I_C / V_T."""
    if V_T is None:
        V_T = V_T_9
    V_T = Fraction(V_T)
    if V_T == _CERO:
        raise ValueError("V_T no puede ser cero")
    return Fraction(I_C) / V_T


# ============================================================
# CONVERSIÓN
# ============================================================

def rms_cuadrado(V_pico):
    """
    Cuadrado del voltaje RMS.

    En lugar de V_rms = V_pico/√2, devuelve V_rms².

    V_rms² = V_pico² / 2
    """
    V_pico = Fraction(V_pico)
    return V_pico ** 2 / 2


def pico_desde_rms_cuadrado(V_rms):
    """
    Cuadrado del voltaje pico desde RMS.

    V_pico² = 2 · V_rms²
    """
    V_rms = Fraction(V_rms)
    return 2 * V_rms ** 2


def factor_rizo(V_rizo, V_dc):
    """r = V_rizo / V_dc."""
    V_dc = Fraction(V_dc)
    if V_dc == _CERO:
        raise ValueError("V_dc no puede ser cero")
    return Fraction(V_rizo) / V_dc


# ============================================================
# CONSTANTES DE ELECTRÓNICA
# ============================================================

def constantes_electronica():
    """
    Diccionario con constantes de electrónica del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "E9_ELEC": {"valor": str(E9_ELEC), "descripcion": "Constante exponencial"},
        "V_T_9": {"valor": str(V_T_9), "descripcion": "Voltaje térmico"},
        "I_S_9": {"valor": str(I_S_9), "descripcion": "Corriente de saturación"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "π helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "E9_ELEC", "V_T_9", "I_S_9",
    # Circuitos
    "ley_ohm", "potencia_electrica",
    "resistencias_serie", "resistencias_paralelo",
    "capacitores_serie", "capacitores_paralelo",
    "inductores_serie", "inductores_paralelo",
    # Divisores
    "divisor_voltaje", "divisor_corriente",
    # Kirchhoff
    "ley_kirchhoff_corriente", "ley_kirchhoff_voltaje",
    # Semiconductores
    "corriente_diodo", "corriente_transistor_emisor",
    "corriente_base", "ganancia_amplificador",
    "ganancia_db_electronica", "ancho_banda_ganancia",
    # Amplificadores
    "amplificador_inversor", "amplificador_no_inversor",
    "integrador_rc",
    # Filtros
    "filtro_rc_pasa_bajos", "filtro_rl_pasa_altos",
    "resonancia_cuadrado", "factor_calidad_cuadrado",
    "frecuencia_corte_9",
    # Impedancias
    "impedancia_rc", "impedancia_rl", "impedancia_rlc",
    "resonancia_lc_cuadrado",
    # Transistores
    "punto_q_transistor", "transconductancia",
    # Conversión
    "rms_cuadrado", "pico_desde_rms_cuadrado", "factor_rizo",
    # Constantes
    "constantes_electronica",
]





# === FIX CANONICO v8 (definitivo) ===
# Aliases que apuntan DIRECTAMENTE a las funciones canonicas.
# NO crean stubs. NO usan math. NO usan float.

# mod_electronica importa 'rms' -> apunta a rms_cuadrado
rms = rms_cuadrado

# mod_electronica importa 'pico_desde_rms' -> apunta a pico_desde_rms_cuadrado
pico_desde_rms = pico_desde_rms_cuadrado

# === FIN FIX CANONICO v8 ===
