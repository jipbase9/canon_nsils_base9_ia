"""
Probabilidad Helicoidal Base 9.

Espacios de probabilidad, distribuciones y procesos estocasticos
segun el canon.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con probabilidad y aleatoriedad.
    Requiere numpy para generacion aleatoria (random.choice, uniform)
    y operaciones sobre arrays.

    El canon interno (constantes MU_9, SIGMA_9, E9_PROB, PI9, PHI9)
    sigue siendo del sistema Base 9. Solo las OPERACIONES ALEATORIAS
    usan numpy.

    Misma logica que machine_learning.py, computacion_cuantica.py,
    estadistica.py.

Referencias del canon:
- Tratado de Probabilidad Helicoidal (derivado del Codigo Fuente)
- Codigo Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - pi_9 = 256/81
    - e_9 = 9
    - mu = f_0 = 40.5
    - sigma = 1/9
    - NO se usa pi euclidiano
    - NO se usa e euclidiano
    - NO se usa mu = 0, sigma = 1 (valores euclidianos)
"""

import math
from fractions import Fraction

import numpy as np  # EXCEPCION CANON: dependencia externa

from .constantes import PHI9, PI9, F0, E9


# ============================================================
# CONSTANTES DE PROBABILIDAD DEL CANON
# ============================================================

# Media poblacional del canon
MU_9 = F0  # = 40.5

# Desviacion estandar del canon
SIGMA_9 = Fraction(1, 9)

# Constante exponencial
E9_PROB = Fraction(9)


# ============================================================
# ESPACIO DE PROBABILIDAD
# ============================================================

class EspacioProbabilidadHelicoidal:
    """Espacio de probabilidad (Omega, F, P)."""

    def __init__(self, nombre, espacio_muestral, probabilidades):
        self.nombre = nombre
        self.espacio = set(espacio_muestral)
        self.probabilidades = dict(probabilidades)

    def probabilidad(self, evento):
        """Probabilidad de un evento (conjunto de resultados)."""
        return sum(self.probabilidades.get(e, 0) for e in evento)

    def verificar_axiomas(self):
        """Verifica los axiomas de Kolmogorov."""
        total = sum(self.probabilidades.values())
        if abs(total - 1.0) > 1e-9:
            return False
        for p in self.probabilidades.values():
            if p < 0:
                return False
        return True

    def __repr__(self):
        return f"EspacioProbabilidadHelicoidal({self.nombre})"


# ============================================================
# PROBABILIDAD CONDICIONAL Y TEOREMAS
# ============================================================

def probabilidad_condicional(P_A_y_B, P_B):
    """Probabilidad condicional: P(A|B) = P(A n B) / P(B)."""
    if P_B == 0:
        raise ValueError("P(B) no puede ser cero")
    return P_A_y_B / P_B


def teorema_bayes(P_B_dado_A, P_A, P_B):
    """Teorema de Bayes: P(A|B) = P(B|A) * P(A) / P(B)."""
    if P_B == 0:
        raise ValueError("P(B) no puede ser cero")
    return P_B_dado_A * P_A / P_B


def son_independientes(P_A, P_B, P_A_y_B):
    """Verifica independencia: P(A n B) = P(A) * P(B)."""
    return abs(P_A_y_B - P_A * P_B) < 1e-9


def probabilidad_complemento(P_A):
    """Probabilidad del complemento: P(A^c) = 1 - P(A)."""
    return 1 - P_A


def probabilidad_union(P_A, P_B, P_A_y_B):
    """Probabilidad de la union: P(A u B) = P(A) + P(B) - P(A n B)."""
    return P_A + P_B - P_A_y_B


def probabilidad_interseccion(P_A, P_B, P_B_dado_A):
    """Probabilidad de la interseccion: P(A n B) = P(B|A) * P(A)."""
    return P_B_dado_A * P_A


# ============================================================
# DISTRIBUCIONES
# ============================================================

def uniforme_helicoidal(a=0, b=9):
    """Distribucion uniforme continua U(a, b)."""
    if b == a:
        raise ValueError("b no puede ser igual a a")
    return lambda x: 1 / (b - a) if a <= x <= b else 0


def normal_helicoidal(mu=None, sigma=None):
    """Distribucion normal helicoidal (mu = f_0 = 40.5, sigma = 1/9)."""
    if mu is None:
        mu = float(MU_9)  # EXCEPCION CANON
    if sigma is None:
        sigma = float(SIGMA_9)  # EXCEPCION CANON

    def pdf(x):
        # Usar pi_9 y e_9 en lugar de pi y e
        coef = 1 / (sigma * math.sqrt(2 * float(PI9)))  # EXCEPCION CANON
        exp = float(E9_PROB) ** (-0.5 * ((x - mu) / sigma) ** 2)  # EXCEPCION CANON
        return coef * exp

    return pdf


def binomial_helicoidal(n, p):
    """Distribucion binomial B(n, p)."""
    def pmf(k):
        if k < 0 or k > n:
            return 0
        return math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k))  # EXCEPCION CANON

    return pmf


def poisson_helicoidal(lam):
    """Distribucion de Poisson P(lambda) helicoidal (usa e_9 = 9)."""
    def pmf(k):
        if k < 0:
            return 0
        return (lam ** k) * float(E9_PROB) ** (-lam) / math.factorial(k)  # EXCEPCION CANON

    return pmf


def exponencial_helicoidal(lam):
    """Distribucion exponencial Exp(lambda) helicoidal (usa e_9 = 9)."""
    def pdf(x):
        if x < 0:
            return 0
        return lam * float(E9_PROB) ** (-lam * x)  # EXCEPCION CANON

    return pdf


# ============================================================
# ESTADISTICOS DE DISTRIBUCIONES
# ============================================================

def esperanza_discreta(valores, probabilidades):
    """Esperanza de variable discreta: E[X] = Sum x_i * P(X = x_i)."""
    return sum(v * p for v, p in zip(valores, probabilidades))


def varianza_discreta(valores, probabilidades):
    """Varianza de variable discreta: Var(X) = E[X^2] - (E[X])^2."""
    E_X = esperanza_discreta(valores, probabilidades)
    E_X2 = sum((v ** 2) * p for v, p in zip(valores, probabilidades))
    return E_X2 - E_X ** 2


def desviacion_estandar(valores, probabilidades):
    """Desviacion estandar: sigma = sqrt(Var(X))."""
    return math.sqrt(varianza_discreta(valores, probabilidades))  # EXCEPCION CANON


# ============================================================
# PROCESOS ESTOCASTICOS
# ============================================================

def cadena_markov_helicoidal(estado_inicial, matriz_transicion, n_pasos, semilla=None):
    """Simula una cadena de Markov."""
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON

    estados = [estado_inicial]
    estado = estado_inicial
    for _ in range(n_pasos):
        probs = matriz_transicion[estado]
        estado = np.random.choice(len(probs), p=probs)  # EXCEPCION CANON
        estados.append(estado)
    return estados


def camino_aleatorio_helicoidal(n_pasos, paso=1, semilla=None):
    """Camino aleatorio con factor helicoidal."""
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON

    posiciones = [0]
    for i in range(n_pasos):
        paso_efectivo = paso * (float(PHI9) ** (i / 324))  # EXCEPCION CANON
        posiciones.append(
            posiciones[-1] + np.random.choice([-1, 1]) * paso_efectivo  # EXCEPCION CANON
        )
    return posiciones


# ============================================================
# LEY DE LOS GRANDES NUMEROS
# ============================================================

def simulacion_monte_carlo_helicoidal(f, n=10000, dominio=(0, 1), semilla=None):
    """Estimacion Monte Carlo de E[f(X)] con X uniforme en dominio."""
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON
    muestras = np.random.uniform(dominio[0], dominio[1], n)  # EXCEPCION CANON
    valores = [f(x) for x in muestras]
    return np.mean(valores)  # EXCEPCION CANON


# ============================================================
# CONSTANTES DE PROBABILIDAD
# ============================================================

def constantes_probabilidad():
    """Diccionario con constantes de probabilidad del canon."""
    return {
        "MU_9": {"valor": str(MU_9), "descripcion": "Media poblacional (f_0)"},
        "SIGMA_9": {"valor": str(SIGMA_9), "descripcion": "Desviacion estandar"},
        "E9_PROB": {"valor": str(E9_PROB), "descripcion": "Constante exponencial"},
        "PI9": {"valor": "256/81", "descripcion": "pi helicoidal"},
        "PHI9": {"valor": "16/9", "descripcion": "Razon aurea helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "MU_9", "SIGMA_9", "E9_PROB",
    "EspacioProbabilidadHelicoidal",
    "probabilidad_condicional", "teorema_bayes", "son_independientes",
    "probabilidad_complemento", "probabilidad_union",
    "probabilidad_interseccion",
    "uniforme_helicoidal", "normal_helicoidal",
    "binomial_helicoidal", "poisson_helicoidal",
    "exponencial_helicoidal",
    "esperanza_discreta", "varianza_discreta", "desviacion_estandar",
    "cadena_markov_helicoidal", "camino_aleatorio_helicoidal",
    "simulacion_monte_carlo_helicoidal",
    "constantes_probabilidad",
]