"""
Física Cuántica Helicoidal Base 9.

Referencias del canon:
- Tratado de Física Cuántica Base 9 v1.0
- Tratado de Constantes, Operadores e Imaginarios
- Tratado de Método de Resolución de Problemas

REGLA FUNDAMENTAL:
    - Cero euclidiano: NO se usa la raiz de -1, NO se usa h/2pi, NO se usa e^{iS/h}
    - Unidad imaginaria: i₉ = (0, 1) como par de Fraction
    - Constante de Planck: ℏ₉ = 81/16
    - Círculo pleno: Θ₉ = 324°
    - Cuantización por resonancia: E_n = f₀ · n · φ₉^k
    - Función de onda: usa la Fórmula de Euler canónica e₉^{i₉θ} = (cos₉θ, sin₉θ)
    - Decoherencia: φ₉^(-Γt), no e^(-Γt)
"""

from fractions import Fraction

from .constantes import PHI9, PI9, F0, THETA9, U9
from .fisica import H9, ALPHA9, energia_cinetica
from .trigonometria import sin9, cos9


# ============================================================
# UNIDAD IMAGINARIA HELICOIDAL
# ============================================================

# i₉ = (0, 1) definido como par ordenado de Fraction
I9 = (Fraction(0), Fraction(1))
I9_NEG = (Fraction(0), Fraction(-1))
I9_CUAD = (Fraction(-1), Fraction(0))  # i₉² = -1
I9_UNIDAD = (Fraction(1), Fraction(0)) # i₉⁴ = 1

def mult_complejo(z1, z2):
    """
    Multiplicación de pares helicoidales: (a, b) ⊗ (c, d) = (ac - bd, ad + bc).
    """
    a, b = z1
    c, d = z2
    return (a * c - b * d, a * d + b * c)

def euler_helicoidal(theta):
    """
    Fórmula de Euler canónica: e₉^{i₉θ} = (cos₉θ, sin₉θ).
    """
    theta_redondeado = (int(theta) // U9) * U9
    return (cos9(theta_redondeado), sin9(theta_redondeado))


# ============================================================
# FUNCIÓN DE ONDA HELICOIDAL
# ============================================================

def funcion_onda(A, k, omega, x, t):
    """
    Función de onda helicoidal: ψ(x,t) = A ⊗ e₉^{i₉(kx ⊖ ωt)}.

    Devuelve un par ordenado (parte_real, parte_imaginaria) de Fraction.
    """
    A = Fraction(A)
    k = Fraction(k)
    omega = Fraction(omega)
    x = Fraction(x)
    t = Fraction(t)

    # Fase helicoidal
    fase = (k * x - omega * t)
    fase_redondeada = (int(fase) // U9) * U9

    # e₉^{i₉fase} = (cos₉, sin₉)
    real = A * cos9(fase_redondeada)
    imag = A * sin9(fase_redondeada)

    return (real, imag)


def schrodinger_libre(masa, k, x, t):
    """
    Ecuación de Schrödinger helicoidal para una partícula libre.
    ω₉ = ℏ₉ · k₉² / (2m₉)
    """
    masa = Fraction(masa)
    k = Fraction(k)
    omega = (H9 * k * k) / (2 * masa)
    return funcion_onda(1, k, omega, x, t)


# ============================================================
# CUANTIZACIÓN POR RESONANCIA
# ============================================================

def niveles_energia(n, k=0):
    """
    Niveles de energía por resonancia: E_{n,9} = f₀ ⊗ n ⊗ φ₉^k.
    """
    n = Fraction(n)
    k = int(k)
    return F0 * n * (PHI9 ** k)


def niveles_hidrogeno(n):
    """
    Niveles de energía del átomo de hidrógeno helicoidal:
    E_{n,9} = -(13.6 / n²) ⊗ (81/256) eV
    """
    n = Fraction(n)
    factor_ev = Fraction(81, 256)
    return -(Fraction(136, 10) / (n * n)) * factor_ev


def niveles_oscilador(n, omega, k=0):
    """
    Oscilador armónico helicoidal: E_{n,9} = ℏ₉ ⊗ ω₉ ⊗ (n ⊕ 1/2) ⊗ φ₉^k.
    """
    n = Fraction(n)
    omega = Fraction(omega)
    k = int(k)
    return H9 * omega * (n + Fraction(1, 2)) * (PHI9 ** k)


# ============================================================
# PRINCIPIO DE INCERTIDUMBRE
# ============================================================

def incertidumbre(df, dt):
    """
    Incertidumbre helicoidal: Δf₉ ⊗ Δt₉ ≥ 1 / Θ₉ = 1 / 324.
    """
    df = Fraction(df)
    dt = Fraction(dt)
    producto = df * dt
    limite = Fraction(1, THETA9)
    
    if producto < limite:
        raise ValueError(f"Viola el principio de incertidumbre: {producto} < {limite}")
    return producto


# ============================================================
# ESPÍN HELICOIDAL
# ============================================================

def espin(alpha=ALPHA9):
    """
    Espín helicoidal: s₉ = (1/2) ⊗ α₉ = 4/121.
    """
    return Fraction(1, 2) * alpha


# ============================================================
# ENTRELAZAMIENTO
# ============================================================

def entrelazamiento(f1, f2, k):
    """
    Dos partículas están entrelazadas si f₁ = f₂ ⊗ φ₉^k.
    """
    f1 = Fraction(f1)
    f2 = Fraction(f2)
    k = int(k)
    return f1 == f2 * (PHI9 ** k)


# ============================================================
# DECOHERENCIA
# ============================================================

def decoherencia(rho0, gamma, t, k=0):
    """
    Decoherencia helicoidal: ρ₉(t) = ρ₀ ⊗ φ₉^(-Γ₉·t) ⊗ φ₉^k.
    """
    rho0 = Fraction(rho0)
    gamma = Fraction(gamma)
    t = Fraction(t)
    k = int(k)
    return rho0 * (PHI9 ** (-gamma * t)) * (PHI9 ** k)


# ============================================================
# INTEGRAL DE CAMINO
# ============================================================

def integral_camino(acciones):
    """
    Integral de camino helicoidal: K = ⨁ e₉^{i₉S₉ / ℏ₉}.
    Retorna un par (real, imag) que es la suma de los caminos.
    """
    real_total = Fraction(0)
    imag_total = Fraction(0)

    for S in acciones:
        S = Fraction(S)
        # fase = S / ℏ₉
        fase = S / H9
        # e₉^{i₉·fase} = (cos₉, sin₉)
        real, imag = euler_helicoidal(fase)
        real_total += real
        imag_total += imag

    return (real_total, imag_total)


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "I9", "I9_NEG", "I9_CUAD", "I9_UNIDAD",
    "mult_complejo", "euler_helicoidal",
    "funcion_onda", "schrodinger_libre",
    "niveles_energia", "niveles_hidrogeno", "niveles_oscilador",
    "incertidumbre", "espin", "entrelazamiento",
    "decoherencia", "integral_camino",
]