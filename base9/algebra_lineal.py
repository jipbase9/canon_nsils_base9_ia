"""
Álgebra Lineal Helicoidal Base 9.

Vectores, matrices, determinantes, eigenvalores.

Referencias del canon:
- Tratado de Álgebra Lineal Helicoidal Base 9 v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - Todos los valores son Fraction
    - Retícula angular: múltiplos de u₉ = 36°
    - Factor radial: φ₉^(θ/36) = φ₉^k
    - NO se usa np.array, np.linalg, float(PHI9)
    - Las normas se reformulan como cuadrados
    - Los determinantes e inversas se calculan manualmente (n ≤ 3)

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba np.array, np.linalg, float(PHI9), tolerancia 1e-9
    - Ahora: usa list[list[Fraction]], cálculo manual, igualdad exacta
    - norma_helicoidal → norma_helicoidal_cuadrado
    - eigen_helicoidal eliminada (intrínsecamente numérica)
"""

from fractions import Fraction

from .constantes import PHI9, U9
from .trigonometria import sin9, cos9
from .calculo import factor_radial


# ============================================================
# CONSTANTES AUXILIARES
# ============================================================

_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# VECTORES HELICOIDALES
# ============================================================

def vector_helicoidal(componentes):
    """
    Crea un vector helicoidal como lista de Fraction.

    Args:
        componentes (list): Lista de números

    Returns:
        list[Fraction]: Vector
    """
    return [Fraction(c) for c in componentes]


def norma_helicoidal_cuadrado(v, k=1):
    """
    Cuadrado de la norma helicoidal.

    En lugar de ||v||₉ = √(Σ vᵢ²) · φ₉^k, devuelve ||v||₉².

    ||v||₉² = (Σ vᵢ²) · φ₉^(2k)

    Args:
        v (list[Fraction]): Vector
        k (int): Exponente entero

    Returns:
        Fraction: ||v||₉²
    """
    suma_cuadrados = sum(Fraction(c) ** 2 for c in v)
    factor2 = PHI9 ** (2 * int(k))
    return suma_cuadrados * factor2


def producto_interno_helicoidal(u, v, k=1):
    """
    Producto interno helicoidal.

    ⟨u, v⟩₉ = (Σ uᵢ·vᵢ) · φ₉^k

    Args:
        u, v (list[Fraction]): Vectores
        k (int): Exponente entero

    Returns:
        Fraction: ⟨u, v⟩₉
    """
    if len(u) != len(v):
        raise ValueError("Los vectores deben tener la misma dimensión")

    suma = sum(Fraction(a) * Fraction(b) for a, b in zip(u, v))
    factor = PHI9 ** int(k)
    return suma * factor


def son_ortogonales(u, v):
    """
    Verifica si dos vectores son ortogonales.

    En base 9, la ortogonalidad es exacta: ⟨u, v⟩₉ = 0.

    Args:
        u, v (list[Fraction]): Vectores

    Returns:
        bool: True si son ortogonales
    """
    return producto_interno_helicoidal(u, v) == _CERO


# ============================================================
# MATRICES HELICOIDALES
# ============================================================

def matriz_helicoidal(filas):
    """
    Crea una matriz helicoidal como lista de listas de Fraction.

    Args:
        filas (list[list]): Lista de listas

    Returns:
        list[list[Fraction]]: Matriz
    """
    return [[Fraction(c) for c in fila] for fila in filas]


def matriz_identidad_helicoidal(n):
    """
    Matriz identidad helicoidal de orden n.

    Args:
        n (int): Orden

    Returns:
        list[list[Fraction]]: Matriz identidad n×n
    """
    return [
        [_UNO if i == j else _CERO for j in range(n)]
        for i in range(n)
    ]


def suma_matrices_helicoidal(A, B):
    """
    Suma helicoidal de matrices.

    Args:
        A, B (list[list[Fraction]]): Matrices

    Returns:
        list[list[Fraction]]: A + B
    """
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        raise ValueError("Las matrices deben tener la misma dimensión")

    return [
        [A[i][j] + B[i][j] for j in range(len(A[0]))]
        for i in range(len(A))
    ]


def producto_matrices_helicoidal(A, B, k=0):
    """
    Producto helicoidal de matrices.

    A ⊗₉ B = (A · B) · φ₉^k

    Args:
        A, B (list[list[Fraction]]): Matrices
        k (int): Exponente entero

    Returns:
        list[list[Fraction]]: A ⊗₉ B
    """
    n = len(A)
    m = len(B[0])
    p = len(B)

    if len(A[0]) != p:
        raise ValueError("Dimensiones incompatibles")

    factor = PHI9 ** int(k)

    C = [[_CERO for _ in range(m)] for _ in range(n)]
    for i in range(n):
        for j in range(m):
            for l in range(p):
                C[i][j] += A[i][l] * B[l][j]
            C[i][j] *= factor

    return C


def determinante_helicoidal(A):
    """
    Determinante helicoidal (soporta n=1, 2, 3).

    Args:
        A (list[list[Fraction]]): Matriz cuadrada

    Returns:
        Fraction: det(A)

    Raises:
        ValueError: Si el orden no es 1, 2 o 3
    """
    n = len(A)
    if n != len(A[0]):
        raise ValueError("La matriz debe ser cuadrada")

    if n == 1:
        return A[0][0]

    if n == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]

    if n == 3:
        return (
            A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
        )

    raise ValueError(
        f"determinante_helicoidal: orden {n} no soportado. "
        f"Solo se admiten órdenes 1, 2, 3."
    )


def inversa_helicoidal(A):
    """
    Inversa helicoidal (soporta n=2, 3).

    Args:
        A (list[list[Fraction]]): Matriz cuadrada

    Returns:
        list[list[Fraction]]: A⁻¹

    Raises:
        ValueError: Si el orden no es 2 o 3, o si det(A) = 0
    """
    n = len(A)
    if n != len(A[0]):
        raise ValueError("La matriz debe ser cuadrada")

    det = determinante_helicoidal(A)
    if det == _CERO:
        raise ValueError("La matriz no es invertible (det = 0)")

    if n == 2:
        return [
            [A[1][1] / det, -A[0][1] / det],
            [-A[1][0] / det, A[0][0] / det],
        ]

    if n == 3:
        # Adjunta / det
        C = [
            [
                A[1][1] * A[2][2] - A[1][2] * A[2][1],
                -(A[0][1] * A[2][2] - A[0][2] * A[2][1]),
                A[0][1] * A[1][2] - A[0][2] * A[1][1],
            ],
            [
                -(A[1][0] * A[2][2] - A[1][2] * A[2][0]),
                A[0][0] * A[2][2] - A[0][2] * A[2][0],
                -(A[0][0] * A[1][2] - A[0][2] * A[1][0]),
            ],
            [
                A[1][0] * A[2][1] - A[1][1] * A[2][0],
                -(A[0][0] * A[2][1] - A[0][1] * A[2][0]),
                A[0][0] * A[1][1] - A[0][1] * A[1][0],
            ],
        ]
        # Traspuesta de la matriz de cofactores / det
        return [
            [C[j][i] / det for j in range(3)]
            for i in range(3)
        ]

    raise ValueError(
        f"inversa_helicoidal: orden {n} no soportado. "
        f"Solo se admiten órdenes 2, 3."
    )


def traspuesta_helicoidal(A):
    """
    Traspuesta helicoidal.

    Args:
        A (list[list[Fraction]]): Matriz

    Returns:
        list[list[Fraction]]: A^T
    """
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


# ============================================================
# MATRIZ DE ROTACIÓN HELICOIDAL
# ============================================================

def matriz_rotacion_helicoidal(theta):
    """
    Matriz de rotación helicoidal.

        R₉(θ) = [[cos₉(θ), -sin₉(θ)·9/8],
                 [sin₉(θ),  cos₉(θ)]] · φ₉^k

    Args:
        theta (int): Ángulo en grados (múltiplo de 36)

    Returns:
        list[list[Fraction]]: Matriz 2×2

    Raises:
        ValueError: Si theta no es múltiplo de 36
    """
    theta = int(theta)
    if theta % U9 != 0:
        raise ValueError(
            f"theta = {theta} no es múltiplo de u₉ = 36°"
        )

    theta_mod = theta % 324
    s = sin9(theta_mod)
    c = cos9(theta_mod)
    factor = factor_radial(theta) if theta > 0 else _UNO

    return [
        [c * factor, -s * Fraction(9, 8) * factor],
        [s * factor, c * factor],
    ]


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Vectores
    "vector_helicoidal",
    "norma_helicoidal_cuadrado",
    "producto_interno_helicoidal",
    "son_ortogonales",
    # Matrices
    "matriz_helicoidal",
    "matriz_identidad_helicoidal",
    "suma_matrices_helicoidal",
    "producto_matrices_helicoidal",
    "determinante_helicoidal",
    "inversa_helicoidal",
    "traspuesta_helicoidal",
    # Rotación
    "matriz_rotacion_helicoidal",
]