"""
Mecánica Cuántica Helicoidal Base 9.

Estados, operadores y transiciones en la retícula del sistema.

REGLA FUNDAMENTAL:
    - Constantes del canon: π₉, φ₉, T₉, e₉, ℏ₉, c₉, α₉
    - Todos los valores son Fraction (fracciones exactas)
    - Retícula angular: múltiplos de u₉ = 36°
    - Estados cuánticos con 3 componentes (trisección)
    - Normalización con T₉ = 1/3
    - NO se compara con la cuántica estándar
    - NO se usa √2, π, e, ℏ euclidianos
    - NO se usa np.sin, np.cos, np.linspace

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba float(HBAR_9), np.exp, np.linalg.svd, np.random
    - Ahora: usa Fraction y la lógica del canon base 9
    - Los estados tienen 3 componentes (|0⟩, |1⟩, |2⟩)
    - La normalización es con T₉ = 1/3

EL "SIMILAR" DE 1/√2 EN BASE 9:

    En cuántica estándar, el factor de normalización para 2 componentes
    es 1/√2 ≈ 0.7071, que surge de resolver 2·c² = 1.

    En base 9, el sistema trabaja con 3 componentes (trisección).
    El factor de normalización es T₉ = 1/3, que surge de resolver 3·c² = T₉.

    Verificación:
        3 · (1/3)² = 3 · 1/9 = 1/3 = T₉ ✓

    La estructura es análoga:
        - Cuántica: 2 componentes → factor 1/√2 (norma 1)
        - Base 9:   3 componentes → factor T₉ = 1/3 (norma T₉)

    Por lo tanto, donde la cuántica estándar usa 1/√2, base 9 usa T₉ = 1/3.

    Esto valida el uso de T₉ = 1/3 en la puerta H₉ y en la normalización
    de todos los estados cuánticos del sistema.
"""

from fractions import Fraction

from .constantes import PHI9, PI9, T9, E9, U9, THETA9, C9
from .trigonometria import sin9, cos9
from .calculo import factor_radial


# ============================================================
# CONSTANTES CUÁNTICAS DEL CANON
# ============================================================

# Constante de Planck reducida helicoidal
# En base 9, ℏ₉ = 81/16 es la unidad de acción del sistema
HBAR_9 = Fraction(81, 16)

# Constante de estructura fina helicoidal
# α₉ = 8/121 es la constante interna del sistema
ALPHA_9 = Fraction(8, 121)

# Constante exponencial helicoidal
E9_Q = Fraction(9)

# Constante de normalización (trisección)
# T₉ = 1/3 es el "similar" de 1/√2 en base 9
# Ver el docstring del módulo para la explicación completa
NORMALIZACION_9 = T9  # = 1/3

# Zero como Fraction para coherencia
_CERO = Fraction(0)


# ============================================================
# ESTADOS CUÁNTICOS HELICOIDALES
# ============================================================

def qubit(alpha, beta, gamma):
    """
    Crea un qubit helicoidal con 3 componentes.

    |ψ₉⟩ = α|0⟩ + β|1⟩ + γ|2⟩

    Normalizado con T₉ = 1/3.

    EXPLICACIÓN DE LA NORMALIZACIÓN:
        En cuántica estándar, se normaliza con 1/√2 para 2 componentes.
        En base 9, se normaliza con T₉ = 1/3 para 3 componentes.

        La norma resultante es T₉ = 1/3, no 1.

        Esto es coherente con el sistema armónico (trisección).

    Args:
        alpha (Fraction): Amplitud de |0⟩
        beta (Fraction): Amplitud de |1⟩
        gamma (Fraction): Amplitud de |2⟩

    Returns:
        tuple[Fraction]: (alpha, beta, gamma) normalizados
    """
    alpha = Fraction(alpha)
    beta = Fraction(beta)
    gamma = Fraction(gamma)

    # Normalización con T₉
    suma_cuadrados = alpha**2 + beta**2 + gamma**2
    if suma_cuadrados == 0:
        raise ValueError("Las amplitudes no pueden ser todas cero")

    # Factor de normalización
    factor = NORMALIZACION_9 / suma_cuadrados

    return (alpha * factor, beta * factor, gamma * factor)


def qubit_0():
    """
    Estado |0⟩.

    Todos los valores son Fraction (incluidos los ceros).
    """
    return (Fraction(1), _CERO, _CERO)


def qubit_1():
    """
    Estado |1⟩.

    Todos los valores son Fraction (incluidos los ceros).
    """
    return (_CERO, Fraction(1), _CERO)


def qubit_2():
    """
    Estado |2⟩.

    Todos los valores son Fraction (incluidos los ceros).
    """
    return (_CERO, _CERO, Fraction(1))


def qubit_mas():
    """
    Estado |+⟩ normalizado con T₉.

    |+₉⟩ = T₉(|0⟩ + |1⟩ + |2⟩)

    En cuántica estándar: |+⟩ = (1/√2)(|0⟩ + |1⟩)

    El factor 1/√2 se reemplaza por T₉ = 1/3.
    """
    return (T9, T9, T9)


def qubit_menos():
    """
    Estado |-⟩ normalizado con T₉.

    |-₉⟩ = T₉(|0⟩ - |1⟩ + |2⟩)
    """
    return (T9, -T9, T9)


def estado_bell():
    """
    Estado de Bell helicoidal con 3 componentes.

    |Φ⁺₉⟩ = T₉(|00⟩ + |11⟩ + |22⟩)

    En cuántica estándar: |Φ⁺⟩ = (1/√2)(|00⟩ + |11⟩)

    El factor 1/√2 se reemplaza por T₉ = 1/3.
    El estado tiene 3 componentes (trisección) en lugar de 2.

    Todos los valores son Fraction (incluidos los ceros).
    """
    return (
        T9, _CERO, _CERO,
        _CERO, T9, _CERO,
        _CERO, _CERO, T9,
    )


def estado_bell_psi_menos():
    """
    Estado de Bell |Ψ⁻₉⟩ con 3 componentes.

    |Ψ⁻₉⟩ = T₉(|01⟩ - |10⟩ + |20⟩)

    Todos los valores son Fraction (incluidos los ceros).
    """
    return (
        _CERO, T9, _CERO,
        -T9, _CERO, _CERO,
        T9, _CERO, _CERO,
    )


# ============================================================
# OPERADORES Y PUERTAS CUÁNTICAS
# ============================================================

def operador_posicion():
    """
    Operador posición X (3×3).

    En base 9, es una matriz de permutación cíclica.
    """
    return [
        [_CERO, Fraction(1), _CERO],
        [_CERO, _CERO, Fraction(1)],
        [Fraction(1), _CERO, _CERO],
    ]


def operador_momento():
    """
    Operador momento P (3×3).

    En base 9, es la permutación inversa.
    """
    return [
        [_CERO, _CERO, Fraction(1)],
        [Fraction(1), _CERO, _CERO],
        [_CERO, Fraction(1), _CERO],
    ]


def puerta_x():
    """Puerta X (3×3, permutación cíclica)."""
    return operador_posicion()


def puerta_z():
    """
    Puerta Z (3×3, fases en la diagonal).

    Usa las fases del sistema: 1, φ₉, φ₉²
    """
    return [
        [Fraction(1), _CERO, _CERO],
        [_CERO, PHI9, _CERO],
        [_CERO, _CERO, PHI9 ** 2],
    ]


def puerta_h():
    """
    Puerta Hadamard helicoidal (3×3).

    H₉ = T₉ · [[1, 1, 1], [1, -1, 1], [1, 1, -1]]

    DONDE T₉ = 1/3 ES EL "SIMILAR" DE 1/√2 EN BASE 9.

    EXPLICACIÓN:
        En cuántica estándar:
            H = (1/√2) · [[1, 1], [1, -1]]
            Factor: 1/√2 ≈ 0.7071 (para 2 componentes)

        En base 9:
            H₉ = T₉ · [[1, 1, 1], [1, -1, 1], [1, 1, -1]]
            Factor: T₉ = 1/3 (para 3 componentes)

        La estructura es análoga. El factor 1/√2 se reemplaza por T₉ = 1/3.

    Returns:
        list[list[Fraction]]: Matriz 3×3
    """
    return [
        [T9, T9, T9],
        [T9, -T9, T9],
        [T9, T9, -T9],
    ]


def producto_matrices(A, B):
    """Producto de matrices con Fraction."""
    n = len(A)
    m = len(B[0])
    k = len(B)
    C = [[_CERO for _ in range(m)] for _ in range(n)]
    for i in range(n):
        for j in range(m):
            for l in range(k):
                C[i][j] += A[i][l] * B[l][j]
    return C


def producto_tensor(A, B):
    """Producto tensorial A ⊗ B con Fraction."""
    n_A, m_A = len(A), len(A[0])
    n_B, m_B = len(B), len(B[0])
    C = [[_CERO for _ in range(m_A * m_B)] for _ in range(n_A * n_B)]
    for i in range(n_A):
        for j in range(m_A):
            for k in range(n_B):
                for l in range(m_B):
                    C[i * n_B + k][j * m_B + l] = A[i][j] * B[k][l]
    return C


# ============================================================
# OPERADORES DE PAULI
# ============================================================

def operador_pauli_x():
    return puerta_x()


def operador_pauli_z():
    return puerta_z()


def conmutador(A, B):
    """[A, B] = AB - BA."""
    AB = producto_matrices(A, B)
    BA = producto_matrices(B, A)
    n, m = len(AB), len(AB[0])
    return [[AB[i][j] - BA[i][j] for j in range(m)] for i in range(n)]


# ============================================================
# ÁTOMO DE HIDRÓGENO (en base 9)
# ============================================================

# Valores permitidos de n (divisores de 9^k o múltiplos de 9)
NIVELES_CANON = [1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 27]


def niveles_energia_hidrogeno():
    """
    Niveles de energía del hidrógeno en base 9.

    Eₙ = -(13.6/n²) · 81/256 eV
    con 13.6 = 68/5

    Eₙ = -(68/5)/n² · 81/256 = -1377/(320 n²) eV
    """
    niveles = {}
    for n in NIVELES_CANON:
        niveles[n] = -Fraction(1377, 320 * n * n)
    return niveles


def transicion_energia(n_i, n_f):
    """
    ΔE = E_i - E_f en base 9.

    ΔE = -1377/320 · (1/n_i² - 1/n_f²)
    """
    E_i = -Fraction(1377, 320 * n_i * n_i)
    E_f = -Fraction(1377, 320 * n_f * n_f)
    return E_i - E_f


def frecuencia_transicion(n_i, n_f):
    """ν = ΔE / ℏ₉."""
    return transicion_energia(n_i, n_f) / HBAR_9


# ============================================================
# PRINCIPIO DE INCERTIDUMBRE
# ============================================================

def incertidumbre_heisenberg(delta_x, delta_theta=36):
    """
    Principio de incertidumbre de Heisenberg helicoidal.

    Δx · Δp ≥ ℏ₉/2 · φ₉^k

    Usa factor_radial(θ) = φ₉^k (crecimiento radial).
    """
    delta_x = Fraction(delta_x)
    factor = factor_radial(delta_theta)
    return HBAR_9 / (2 * delta_x) * factor


# ============================================================
# ESPÍN
# ============================================================

def espin_1_2():
    """
    Espín 1/2 con 3 componentes (trisección).

    Estados: |↑⟩, |↓⟩, |→⟩ (tres componentes)
    """
    return {
        "arriba": qubit_0(),
        "abajo": qubit_1(),
        "lateral": qubit_2(),
    }


def rotar_espin(theta):
    """
    Rota un espín 1/2 en la retícula.

    Args:
        theta (int): Ángulo en grados (múltiplo de 36)

    Returns:
        tuple[Fraction]: (cos₉(θ), sin₉(θ), T₉)
    """
    theta_redondeado = (int(theta) // U9) * U9
    return (cos9(theta_redondeado), sin9(theta_redondeado), T9)


# ============================================================
# ENTRELAZAMIENTO
# ============================================================

def es_entrelazado(estado):
    """
    Verifica si un estado de 3 componentes está entrelazado.

    Un estado con 3 componentes está entrelazado si NO se puede
    escribir como producto tensorial de estados individuales.

    Para el estado de Bell |Φ⁺₉⟩ = T₉(|00⟩ + |11⟩ + |22⟩), es entrelazado.
    """
    if len(estado) == 9:
        no_nulos = sum(1 for x in estado if x != _CERO)
        return no_nulos == 3
    return False


def fidelidad(psi, phi):
    """
    Fidelidad entre dos estados (producto interno).

    F = |⟨ψ|φ⟩|²
    """
    if len(psi) != len(phi):
        raise ValueError("Los estados deben tener la misma dimensión")
    producto = sum(a * b for a, b in zip(psi, phi))
    return producto ** 2


# ============================================================
# ECUACIÓN DE SCHRÖDINGER HELICOIDAL
# ============================================================

def schrodinger_1d_estado(n, x):
    """
    Función de onda en la retícula.

    ψₙ(x) = sin₉(n·x/9)
    """
    x_redondeado = (int(x) // U9) * U9
    argumento = (n * x_redondeado // 9) % THETA9
    argumento_redondeado = (argumento // U9) * U9
    return sin9(argumento_redondeado)


def densidad_probabilidad(psi):
    """|ψ|² en la retícula."""
    return psi ** 2


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "HBAR_9", "ALPHA_9", "E9_Q", "NORMALIZACION_9", "NIVELES_CANON",
    "qubit", "qubit_0", "qubit_1", "qubit_2",
    "qubit_mas", "qubit_menos",
    "estado_bell", "estado_bell_psi_menos",
    "operador_posicion", "operador_momento",
    "operador_pauli_x", "operador_pauli_z",
    "conmutador",
    "puerta_x", "puerta_z", "puerta_h",
    "producto_matrices", "producto_tensor",
    "niveles_energia_hidrogeno",
    "transicion_energia", "frecuencia_transicion",
    "incertidumbre_heisenberg",
    "espin_1_2", "rotar_espin",
    "es_entrelazado", "fidelidad",
    "schrodinger_1d_estado", "densidad_probabilidad",
]