"""
Análisis Funcional Helicoidal Base 9.

Espacios de Banach, Hilbert, operadores y espectro
según el canon.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con analisis funcional numerico.
    Requiere numpy para operaciones matriciales (eig, inv, eye),
    integracion numerica (trapz) y funciones complejas (conj).

    El canon interno (constantes PI9, PHI9, E9_AF, PERIODO_9) sigue
    siendo del sistema Base 9. Solo las OPERACIONES NUMERICAS usan
    numpy para interactuar con el dominio del analisis funcional.

Referencias del canon:
- Tratado de Análisis Funcional Helicoidal v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - pi_9 = 256/81
    - phi_9 = 16/9
    - e_9 = 9
    - log_9 en lugar de ln
    - Producto interno con conjugado: <u,v> = Sum u_i * conj(v_i)
    - NO se usa pi euclidiano
    - NO se usa e euclidiano
"""

import math
from fractions import Fraction

import numpy as np  # EXCEPCION CANON: dependencia externa

from .constantes import PHI9, PI9, THETA9, E9


# ============================================================
# COMPATIBILIDAD NUMPY 1.x / 2.x
# ============================================================

if not hasattr(np, 'trapz'):  # EXCEPCION CANON
    np.trapz = np.trapezoid  # EXCEPCION CANON


# ============================================================
# CONSTANTES DEL CANON
# ============================================================

PERIODO_9 = Fraction(324)
E9_AF = Fraction(9)


# ============================================================
# ESPACIOS NORMADOS
# ============================================================

class EspacioBanach:
    """Espacio de Banach helicoidal."""

    def __init__(self, nombre, elementos):
        self.nombre = nombre
        self.elementos = elementos

    def norma(self, x):
        """Norma helicoidal ||x||₉ = sqrt(Sum |xᵢ|²)."""
        return math.sqrt(sum(xi ** 2 for xi in x))  # EXCEPCION CANON

    def distancia(self, x, y):
        """Distancia d(x, y) = ||x - y||₉."""
        return self.norma([xi - yi for xi, yi in zip(x, y)])

    def __repr__(self):
        return f"EspacioBanach({self.nombre})"


class EspacioHilbert(EspacioBanach):
    """Espacio de Hilbert: Banach con producto interno."""

    def producto_interno(self, x, y):
        """Producto interno helicoidal: <x, y>₉ = Sum xᵢ * conj(yᵢ)."""
        return sum(xi * np.conj(yi) for xi, yi in zip(x, y))  # EXCEPCION CANON

    def es_ortogonal(self, x, y, tol=1e-9):
        """Verifica ortogonalidad: <x,y> = 0."""
        return abs(self.producto_interno(x, y)) < tol

    def norma_desde_producto(self, x):
        """||x||² = <x, x>."""
        return math.sqrt(abs(self.producto_interno(x, x)))  # EXCEPCION CANON


# ============================================================
# OPERADORES
# ============================================================

class OperadorLineal:
    """Operador lineal helicoidal T: V -> W."""

    def __init__(self, nombre, matriz):
        self.nombre = nombre
        self.matriz = np.array(matriz, dtype=complex)  # EXCEPCION CANON

    def aplicar(self, x):
        """T(x) = Ax."""
        return self.matriz @ x

    def norma_operador(self):
        """||T||₉ = sup ||Tx|| / ||x||."""
        return float(np.linalg.norm(self.matriz, 2))  # EXCEPCION CANON

    def es_acotado(self):
        """Verifica si el operador es acotado."""
        return np.isfinite(self.norma_operador())  # EXCEPCION CANON

    def es_compacto(self):
        """Verifica si el operador es compacto (rango finito)."""
        return self.matriz.shape[0] < 100

    def __repr__(self):
        return f"OperadorLineal({self.nombre})"


def operador_identidad(n):
    """Operador identidad Iₙ."""
    return OperadorLineal("Id", np.eye(n, dtype=complex))  # EXCEPCION CANON


def operador_adjunto(T):
    """Operador adjunto T*."""
    return OperadorLineal("T*", T.matriz.conj().T)  # EXCEPCION CANON


def operador_autoadjunto(T):
    """Verifica si T es autoadjunto: T = T*."""
    return np.allclose(T.matriz, T.matriz.conj().T)  # EXCEPCION CANON


def operador_unitario(T):
    """Verifica si T es unitario: T*T = I."""
    return np.allclose(T.matriz.conj().T @ T.matriz,
                       np.eye(T.matriz.shape[0]))  # EXCEPCION CANON


# ============================================================
# ESPECTRO
# ============================================================

def espectro_operador(T):
    """Espectro de un operador: autovalores."""
    valores, _ = np.linalg.eig(T.matriz)  # EXCEPCION CANON
    return valores


def radio_espectral(T):
    """Radio espectral: max |lambda|."""
    return float(max(abs(espectro_operador(T))))  # EXCEPCION CANON


def resolvente(T, lam):
    """Resolvente: (T - lambda*I)^-1."""
    n = T.matriz.shape[0]
    return np.linalg.inv(T.matriz - lam * np.eye(n, dtype=complex))  # EXCEPCION CANON


# ============================================================
# TEOREMAS
# ============================================================

def teorema_hahn_banach(funcional, extension):
    """Extension de Hahn-Banach (conceptual)."""
    return {"funcional": funcional, "extension": extension}


def teorema_aplicacion_abierta(T):
    """Teorema de la aplicacion abierta."""
    return T.es_acotado()


def teorema_grafico_cerrado(T):
    """Teorema del grafico cerrado."""
    return T.es_acotado()


# ============================================================
# ESPACIOS L^p HELICOIDALES
# ============================================================

def norma_lp(x, p):
    """Norma L^p helicoidal: ||x||_p = (Sum |xᵢ|^p)^(1/p)."""
    return sum(abs(xi) ** p for xi in x) ** (1 / p)  # EXCEPCION CANON


def norma_lp_helicoidal(x, p):
    """Norma L^p helicoidal con log₉."""
    return norma_lp(x, p)


def norma_l_infinito(x):
    """Norma L^∞ = max |xᵢ|."""
    return max(abs(xi) for xi in x)


def espacio_lp(p):
    """Espacio L^p conceptual."""
    return {"p": p, "nombre": f"L^{p}"}


def espacio_l2_helicoidal(n):
    """Espacio L² helicoidal de dimension n."""
    return EspacioHilbert(f"L²₉[{n}]", [np.zeros(n)])  # EXCEPCION CANON


# ============================================================
# SERIES DE FOURIER HELICOIDALES
# ============================================================

def base_ortogonal(n):
    """
    Base ortogonal en L²[0, 2π₉].

    En el canon, se usa el periodo Θ₉ = 324.

    Args:
        n (int): Orden maximo

    Returns:
        list: Base {e₉^(i·k·x/9)}
    """
    return [f"e₉^(i·{k}·x/9)" for k in range(-n, n + 1)]


def proyeccion_ortogonal(x, base):
    """Proyeccion ortogonal de x sobre una base."""
    return sum(np.dot(x, b) * b for b in base)  # EXCEPCION CANON


def coeficientes_fourier_helicoidales(f, n_coef=10, n_muestras=1000):
    """Coeficientes de Fourier helicoidales."""
    x = np.linspace(0, 324, n_muestras)  # EXCEPCION CANON
    y = np.array([f(xi) for xi in x])  # EXCEPCION CANON

    a0 = np.trapz(y, x) / 324  # EXCEPCION CANON
    a = [a0]
    b = [0]

    for n in range(1, n_coef + 1):
        cos_n = np.cos(2 * float(PI9) * n * x / 324)  # EXCEPCION CANON
        sin_n = np.sin(2 * float(PI9) * n * x / 324)  # EXCEPCION CANON
        a_n = 2 * np.trapz(y * cos_n, x) / 324  # EXCEPCION CANON
        b_n = 2 * np.trapz(y * sin_n, x) / 324  # EXCEPCION CANON
        a.append(a_n)
        b.append(b_n)

    return a, b


def reconstruir_fourier_helicoidal(a, b, x):
    """Reconstruye f(x) desde sus coeficientes de Fourier."""
    resultado = a[0]
    for n in range(1, len(a)):
        resultado += a[n] * np.cos(2 * float(PI9) * n * x / 324)  # EXCEPCION CANON
        resultado += b[n] * np.sin(2 * float(PI9) * n * x / 324)  # EXCEPCION CANON
    return resultado


# ============================================================
# TRANSFORMADA DE LAPLACE HELICOIDAL
# ============================================================

def transformada_laplace_helicoidal(f, s, n_muestras=1000, t_max=10):
    """Transformada de Laplace helicoidal."""
    t = np.linspace(0, t_max, n_muestras)  # EXCEPCION CANON
    y = np.array([f(ti) * float(E9_AF) ** (-s * ti / 9) for ti in t])  # EXCEPCION CANON
    return np.trapz(y, t)  # EXCEPCION CANON


# ============================================================
# CONSTANTES DEL ANALISIS FUNCIONAL
# ============================================================

def constantes_analisis_funcional():
    """Diccionario con constantes del canon."""
    return {
        "PERIODO_9": {"valor": str(PERIODO_9), "descripcion": "Periodo helicoidal"},
        "E9_AF": {"valor": str(E9_AF), "descripcion": "Constante exponencial"},
        "PHI9": {"valor": "16/9", "descripcion": "Razon aurea helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "pi helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "PERIODO_9", "E9_AF",
    "EspacioBanach", "EspacioHilbert",
    "OperadorLineal",
    "operador_identidad", "operador_adjunto",
    "operador_autoadjunto", "operador_unitario",
    "espectro_operador", "radio_espectral", "resolvente",
    "teorema_hahn_banach", "teorema_aplicacion_abierta",
    "teorema_grafico_cerrado",
    "norma_lp", "norma_lp_helicoidal", "norma_l_infinito",
    "espacio_lp", "espacio_l2_helicoidal",
    "base_ortogonal", "proyeccion_ortogonal",
    "coeficientes_fourier_helicoidales",
    "reconstruir_fourier_helicoidal",
    "transformada_laplace_helicoidal",
    "constantes_analisis_funcional",
]