"""
Geometría Diferencial Helicoidal Base 9.

Curvas, superficies y métrica en la retícula del sistema.

REGLA FUNDAMENTAL:
    - Retícula angular: múltiplos de u₉ = 36°
    - Curvas: puntos en la retícula con coordenadas Fraction
    - Superficies: parámetros en la retícula
    - Métrica: matriz de Fraction
    - NO usa np.radians, np.cos, np.sin, np.linalg.norm
    - NO usa float(PHI9), math.log, math.sqrt
    - NO usa π euclidiano, 360°
    - La "norma" se reformula como norma al cuadrado

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba np.linspace, np.radians, np.cos, np.sin, np.linalg.norm
    - Ahora: usa la retícula de 36°, sin9, cos9, y Fraction
    - Las funciones con norma devuelven el cuadrado de la norma
    - curvatura_espiral_helicoidal se elimina (usa ln, irracional)
"""

from fractions import Fraction

from .constantes import PHI9, PSI9, PI9, T9, U9, THETA9, C9
from .trigonometria import sin9, cos9
from .calculo import factor_radial


# ============================================================
# CONSTANTES AUXILIARES
# ============================================================

_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# CURVAS
# ============================================================

def curva_espiral(n_pasos=None, r0=1):
    """
    Curva espiral helicoidal en 2D/3D sobre la retícula.

    r(t) = r0 · φ₉^(t/36)  con  t múltiplo de u₉ = 36°.

    Args:
        n_pasos (int): Número de pasos (por defecto: 9, un ciclo completo)
        r0 (int): Radio inicial

    Returns:
        list[tuple]: [(t, x, y, z)] con todos Fraction
    """
    if n_pasos is None:
        n_pasos = 9

    r0 = Fraction(r0)
    resultados = []

    for k in range(n_pasos):
        t = k * U9  # t en grados, múltiplo de 36
        t_mod = t % THETA9

        # Radio: r(t) = r0 · φ₉^(t/36) = r0 · φ₉^k
        r = r0 * (PHI9 ** k)

        # Coordenadas: x = r·cos₉(t), y = r·sin₉(t)
        x = r * cos9(t_mod)
        y = r * sin9(t_mod)

        # z = t/324
        z = Fraction(t, THETA9)

        resultados.append((Fraction(t), x, y, z))

    return resultados


def derivada_numerica(f, t, n_pasos=1):
    """
    Derivada discreta de una función vectorial en la retícula.

    Usa diferencias finitas con paso Δt = n_pasos · u₉ = n_pasos · 36°.

    Args:
        f (callable): Función vectorial f(t) → tuple[Fraction]
        t (int): Punto de evaluación (múltiplo de 36)
        n_pasos (int): Número de pasos

    Returns:
        tuple[Fraction]: Derivada aproximada
    """
    t = Fraction(t)
    if t % U9 != 0:
        raise ValueError(f"t = {t} no es múltiplo de u₉ = 36°")

    delta = Fraction(n_pasos * U9)
    f_t = f(t)
    f_t_mas = f(t + delta)

    return tuple((b - a) / delta for a, b in zip(f_t, f_t_mas))


def tangente_curva(f, t, n_pasos=1):
    """
    Vector tangente (sin normalizar) a una curva.

    Devuelve el vector tangente tal cual (sin dividir por la norma).
    Para la norma al cuadrado, usar tangente_curva_cuadrado.

    Args:
        f (callable): Función vectorial
        t (int): Punto de evaluación
        n_pasos (int): Número de pasos

    Returns:
        tuple[Fraction]: Vector tangente
    """
    return derivada_numerica(f, t, n_pasos)


def tangente_curva_cuadrado(f, t, n_pasos=1):
    """
    Cuadrado de la norma del vector tangente.

    En lugar de ||T|| = √(T·T), devuelve T·T (que es Fraction).

    Args:
        f (callable): Función vectorial
        t (int): Punto de evaluación
        n_pasos (int): Número de pasos

    Returns:
        Fraction: ||T||²
    """
    T = tangente_curva(f, t, n_pasos)
    return sum(c * c for c in T)


# ============================================================
# PRODUCTO VECTORIAL Y PUNTO (3D, algebraicos)
# ============================================================

def producto_vectorial_3d(u, v):
    """
    Producto vectorial u × v en 3D.

    Todos los valores son Fraction.

    Args:
        u (tuple[Fraction]): Vector 3D
        v (tuple[Fraction]): Vector 3D

    Returns:
        tuple[Fraction]: u × v
    """
    if len(u) != 3 or len(v) != 3:
        raise ValueError("Los vectores deben ser 3D")
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def producto_punto_3d(u, v):
    """Producto punto u · v en 3D."""
    if len(u) != 3 or len(v) != 3:
        raise ValueError("Los vectores deben ser 3D")
    return sum(a * b for a, b in zip(u, v))


def norma_cuadrado_3d(v):
    """Norma al cuadrado ||v||²."""
    if len(v) != 3:
        raise ValueError("El vector debe ser 3D")
    return sum(c * c for c in v)


# ============================================================
# CURVATURA Y TORSIÓN (reformuladas)
# ============================================================

def curvatura_cuadrado(f, t, n_pasos=1):
    """
    Cuadrado de la curvatura de una curva.

    En lugar de κ = ||T'|| / ||f'||, devuelve
    κ² = ||T'||² / ||f'||²  (que es Fraction).

    Args:
        f (callable): Función vectorial
        t (int): Punto de evaluación
        n_pasos (int): Número de pasos

    Returns:
        Fraction: κ²
    """
    T = tangente_curva(f, t, n_pasos)
    df = derivada_numerica(f, t, n_pasos)

    # ||T'||² usando diferencias finitas
    delta = Fraction(n_pasos * U9)
    T_t_mas = tangente_curva(f, t + delta, n_pasos)
    dT = tuple((b - a) / delta for a, b in zip(T, T_t_mas))

    norma_dT_cuad = sum(c * c for c in dT)
    norma_df_cuad = sum(c * c for c in df)

    if norma_df_cuad == 0:
        return _CERO

    return norma_dT_cuad / norma_df_cuad


def torsion_cuadrado(f, t, n_pasos=1):
    """
    Cuadrado de la torsión de una curva.

    En lugar de τ, devuelve τ² (que es Fraction cuando es posible).

    Fórmula: τ = (f' × f'') · f''' / ||f' × f''||²

    Args:
        f (callable): Función vectorial
        t (int): Punto de evaluación
        n_pasos (int): Número de pasos

    Returns:
        Fraction: τ²
    """
    df = derivada_numerica(f, t, n_pasos)

    # Segunda derivada
    delta = Fraction(n_pasos * U9)
    df_t_mas = derivada_numerica(f, t + delta, n_pasos)
    d2f = tuple((b - a) / delta for a, b in zip(df, df_t_mas))

    # Tercera derivada
    d2f_t_mas = derivada_numerica(
        lambda s: derivada_numerica(f, s, n_pasos), t + delta, n_pasos
    )
    d3f = tuple((b - a) / delta for a, b in zip(d2f, d2f_t_mas))

    # Producto vectorial df × d2f
    cruz = producto_vectorial_3d(df, d2f)
    norma_cruz_cuad = norma_cuadrado_3d(cruz)

    if norma_cruz_cuad == 0:
        return _CERO

    # τ = (df × d2f) · d3f / ||df × d2f||²
    numerador = producto_punto_3d(cruz, d3f)
    return numerador / norma_cruz_cuad


# ============================================================
# SUPERFICIES
# ============================================================

def superficie_helicoidal(n_u=None, n_v=None, r0=1):
    """
    Superficie helicoidal parametrizada.

    r(u, v) = r0 · φ₉^(u/36) · φ₉^(v/36)

    Args:
        n_u (int): Número de pasos en u (por defecto 9)
        n_v (int): Número de pasos en v (por defecto 9)
        r0 (int): Radio inicial

    Returns:
        list[tuple]: [(u, v, x, y, z)] con todos Fraction
    """
    if n_u is None:
        n_u = 9
    if n_v is None:
        n_v = 9

    r0 = Fraction(r0)
    resultados = []

    for i in range(n_u):
        u = i * U9  # u en grados
        u_mod = u % THETA9
        r_u = PHI9 ** i

        for j in range(n_v):
            v = j * U9
            v_mod = v % THETA9
            r_v = PHI9 ** j

            R = r0 * r_u * r_v

            # Coordenadas esféricas
            cos_u = cos9(u_mod)
            sin_u = sin9(u_mod)
            cos_v = cos9(v_mod)
            sin_v = sin9(v_mod)

            x = R * cos_u * cos_v
            y = R * sin_u * cos_v
            z = R * sin_v

            resultados.append((Fraction(u), Fraction(v), x, y, z))

    return resultados


# ============================================================
# MÉTRICA
# ============================================================

def metrica_helicoidal(r):
    """
    Métrica helicoidal en coordenadas (r, θ).

    g = [[1, 0], [0, r²]]

    Args:
        r (Fraction): Radio

    Returns:
        list[list[Fraction]]: Matriz 2×2
    """
    r = Fraction(r)
    return [
        [_UNO, _CERO],
        [_CERO, r ** 2],
    ]


def longitud_arco_cuadrado(f, t_inicio, t_fin):
    """
    Cuadrado de la longitud de arco (reformulada).

    En lugar de L = ∫||f'(t)|| dt, devuelve L² (que es Fraction).

    Usa diferencias finitas con paso u₉ = 36°.

    Args:
        f (callable): Función vectorial
        t_inicio (int): Punto inicial
        t_fin (int): Punto final

    Returns:
        Fraction: L²
    """
    t_inicio = Fraction(t_inicio)
    t_fin = Fraction(t_fin)

    if t_inicio % U9 != 0 or t_fin % U9 != 0:
        raise ValueError("Los extremos deben ser múltiplos de u₉ = 36°")

    n_pasos = int((t_fin - t_inicio) / U9)
    if n_pasos <= 0:
        return _CERO

    delta = Fraction(U9)
    suma_cuadrados = _CERO

    for k in range(n_pasos):
        t_k = t_inicio + k * U9
        f_k = f(t_k)
        f_k_mas = f(t_k + delta)

        dif = tuple(b - a for a, b in zip(f_k, f_k_mas))
        suma_cuadrados += sum(c * c for c in dif)

    return suma_cuadrados


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Curvas
    "curva_espiral",
    "derivada_numerica",
    "tangente_curva",
    "tangente_curva_cuadrado",
    # Producto vectorial y punto
    "producto_vectorial_3d",
    "producto_punto_3d",
    "norma_cuadrado_3d",
    # Curvatura y torsión
    "curvatura_cuadrado",
    "torsion_cuadrado",
    # Superficies
    "superficie_helicoidal",
    # Métrica y longitud
    "metrica_helicoidal",
    "longitud_arco_cuadrado",
]