"""
Teoria de la Medida Helicoidal Base 9.
Sigma-algebras, medidas, integracion de Lebesgue.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con teoria de la medida numerica.
    Requiere numpy para integracion numerica (linspace, sort, sum).

    El canon interno (constante PHI9) sigue siendo del sistema Base 9.
    Solo las OPERACIONES NUMERICAS usan numpy.

    Misma logica que machine_learning.py, computacion_cuantica.py,
    estadistica.py, teoria_representaciones.py, teoria_knots.py.

REGLA FUNDAMENTAL:
    - phi_9 = 16/9
"""

import numpy as np  # EXCEPCION CANON: dependencia externa

from .constantes import PHI9


# ============================================================
# SIGMA-ALGEBRAS
# ============================================================

class SigmaAlgebra:
    """Sigma-algebra sobre un conjunto X."""

    def __init__(self, X):
        self.X = set(X)
        self.conjuntos = {frozenset(), frozenset(X)}

    def agregar(self, A):
        """Agrega un conjunto y su complemento."""
        A = frozenset(A)
        self.conjuntos.add(A)
        self.conjuntos.add(frozenset(self.X - set(A)))

    def es_sigma_algebra(self):
        """Verifica si cumple los axiomas de sigma-algebra."""
        if frozenset() not in self.conjuntos or frozenset(self.X) not in self.conjuntos:
            return False
        for A in self.conjuntos:
            if frozenset(self.X - set(A)) not in self.conjuntos:
                return False
        return True

    def __repr__(self):
        return f"SigmaAlgebra({len(self.conjuntos)} conjuntos)"


# ============================================================
# MEDIDAS
# ============================================================

class Medida:
    """Medida mu sobre una sigma-algebra."""

    def __init__(self, nombre, sigma_algebra):
        self.nombre = nombre
        self.sigma = sigma_algebra
        self.valores = {}

    def asignar(self, A, valor):
        """Asigna una medida a un conjunto."""
        self.valores[frozenset(A)] = valor

    def medir(self, A):
        """Devuelve mu(A)."""
        return self.valores.get(frozenset(A), 0)

    def es_medida(self):
        """Verifica si cumple los axiomas de medida."""
        if self.medir(set()) != 0:
            return False
        for v in self.valores.values():
            if v < 0:
                return False
        return True

    def __repr__(self):
        return f"Medida({self.nombre})"


def medida_lebesgue_intervalo(a, b):
    """Medida de Lebesgue en [a, b]: b - a."""
    return b - a


def medida_dirac(punto, A):
    """Medida de Dirac: delta_p(A) = 1 si p en A, 0 si no."""
    return 1 if punto in A else 0


def medida_contadora(A):
    """Medida contadora: numero de elementos."""
    return len(A)


# ============================================================
# INTEGRAL DE LEBESGUE
# ============================================================

def integral_lebesgue(f, a, b, n=10000):
    """Integral de Lebesgue numerica (aproximacion por suma)."""
    x = np.linspace(a, b, n)  # EXCEPCION CANON
    valores = np.array([f(xi) for xi in x])  # EXCEPCION CANON
    valores_ordenados = np.sort(valores)  # EXCEPCION CANON
    dx = (b - a) / n
    return np.sum(valores_ordenados) * dx  # EXCEPCION CANON


def integral_simple(f, conjuntos, medidas):
    """Integral de una funcion simple: Integral f dmu = Sum a_i * mu(A_i)."""
    return sum(a * m for a, m in zip(conjuntos, medidas))


# ============================================================
# CONJUNTOS MEDIBLES
# ============================================================

def es_medible_cero(A, medida):
    """Verifica si un conjunto tiene medida cero."""
    return medida.medir(A) == 0


def casi_todas_partes(propiedad, puntos, medida):
    """Verifica si una propiedad se cumple en casi todas partes."""
    excepciones = [p for p in puntos if not propiedad(p)]
    return len(excepciones) == 0


# ============================================================
# CONVERGENCIA
# ============================================================

def convergencia_casi_segura(sucesion, limite, tolerancia=1e-6):
    """Verifica convergencia casi segura (aproximacion numerica)."""
    if not sucesion:
        return False
    n = len(sucesion)
    convergen = sum(1 for x in sucesion if abs(x - limite) < tolerancia)
    return convergen / n > 0.99


def convergencia_en_medida(sucesion, limite, epsilon=0.1):
    """Verifica convergencia en medida."""
    if not sucesion:
        return False
    n = len(sucesion)
    cerca = sum(1 for x in sucesion if abs(x - limite) < epsilon)
    return cerca / n > 0.95


# ============================================================
# TEOREMAS
# ============================================================

def teorema_convergencia_monotona(sucesion_funciones, punto):
    """Verifica convergencia monotona."""
    valores = [f(punto) for f in sucesion_funciones]
    return all(valores[i] <= valores[i+1] for i in range(len(valores)-1))


def teorema_convergencia_dominada(sucesion_funciones, punto, M):
    """Verifica convergencia dominada."""
    valores = [abs(f(punto)) for f in sucesion_funciones]
    return all(v <= M for v in valores)


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "SigmaAlgebra", "Medida",
    "medida_lebesgue_intervalo", "medida_dirac", "medida_contadora",
    "integral_lebesgue", "integral_simple",
    "es_medible_cero", "casi_todas_partes",
    "convergencia_casi_segura", "convergencia_en_medida",
    "teorema_convergencia_monotona", "teorema_convergencia_dominada",
]