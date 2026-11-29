"""
Estadística Helicoidal Base 9.

Medidas de tendencia central, dispersión, correlación y distribuciones
según el canon.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con estadistica numerica y aleatoriedad.
    Requiere numpy para distribuciones (random.normal, binomial, poisson)
    y operaciones sobre arrays.

    El canon interno (constantes MU_9, SIGMA_9, NIVEL_CONFIANZA_9,
    FACTOR_H9, PHI9) sigue siendo del sistema Base 9. Solo las
    OPERACIONES NUMERICAS y ALEATORIEDAD usan numpy.

    Misma logica que machine_learning.py, computacion_cuantica.py, etc.

Referencias del canon:
- Tratado de Estadística Helicoidal (derivado del Código Fuente)
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - mu_9 = media helicoidal con phi_9^(1/324)
    - sigma_9 = desviacion estandar con phi_9^(2/324)
    - Distribucion normal con e_9 = 9
    - Distribucion uniforme en {0, 1, ..., 8}
    - NO se usa e euclidiano
    - NO se usa mu = 0, sigma = 1 (valores euclidianos)
"""

import math
from fractions import Fraction
from collections import Counter

import numpy as np  # EXCEPCION CANON: dependencia externa

from .constantes import PHI9, F0, E9


# ============================================================
# CONSTANTES ESTADISTICAS DEL CANON
# ============================================================

# Media poblacional del canon
MU_9 = F0  # = 40.5 Hz

# Desviacion estandar del canon
SIGMA_9 = Fraction(1, 9)

# Nivel de confianza del canon (0.9)
NIVEL_CONFIANZA_9 = Fraction(9, 10)

# Factor de correccion helicoidal
FACTOR_H9 = PHI9 ** Fraction(1, 324)


# ============================================================
# MEDIDAS DE TENDENCIA CENTRAL
# ============================================================

def media_helicoidal(datos):
    """Media helicoidal: mu_9 = (Sum x_i)/n * phi_9^(1/324)."""
    if not datos:
        raise ValueError("Los datos no pueden estar vacios")
    n = len(datos)
    suma = sum(datos)
    factor = float(FACTOR_H9)  # EXCEPCION CANON: float
    return (suma / n) * factor


def mediana_helicoidal(datos):
    """Mediana helicoidal: valor central de los datos ordenados."""
    if not datos:
        raise ValueError("Los datos no pueden estar vacios")
    ordenados = sorted(datos)
    n = len(ordenados)
    if n % 2 == 0:
        return (ordenados[n // 2 - 1] + ordenados[n // 2]) / 2
    return ordenados[n // 2]


def moda_helicoidal(datos):
    """Moda helicoidal: valor(es) mas frecuente(s)."""
    if not datos:
        raise ValueError("Los datos no pueden estar vacios")
    conteo = Counter(datos)
    max_freq = max(conteo.values())
    return [v for v, f in conteo.items() if f == max_freq]


# ============================================================
# MEDIDAS DE DISPERSION
# ============================================================

def varianza_helicoidal(datos):
    """Varianza helicoidal: sigma^2_9 = Sum(x_i - mu_9)^2 / n * phi_9^(2/324)."""
    if not datos:
        raise ValueError("Los datos no pueden estar vacios")
    mu = media_helicoidal(datos)
    n = len(datos)
    suma = sum((x - mu) ** 2 for x in datos)
    factor = float(PHI9) ** (2 / 324)  # EXCEPCION CANON: float
    return (suma / n) * factor


def desviacion_estandar_helicoidal(datos):
    """Desviacion estandar helicoidal: sigma_9 = sqrt(sigma^2_9)."""
    return math.sqrt(varianza_helicoidal(datos))  # EXCEPCION CANON


def rango_helicoidal(datos):
    """Rango helicoidal: max - min."""
    if not datos:
        raise ValueError("Los datos no pueden estar vacios")
    return max(datos) - min(datos)


def coeficiente_variacion_helicoidal(datos):
    """Coeficiente de variacion: CV_9 = sigma_9 / mu_9."""
    mu = media_helicoidal(datos)
    if mu == 0:
        raise ValueError("La media es cero")
    return desviacion_estandar_helicoidal(datos) / mu


# ============================================================
# PERCENTILES Y CUARTILES
# ============================================================

def percentil_helicoidal(datos, p):
    """Percentil p de los datos."""
    if not 0 <= p <= 100:
        raise ValueError("p debe estar en [0, 100]")
    ordenados = sorted(datos)
    n = len(ordenados)
    k = (n - 1) * (p / 100)
    f = math.floor(k)  # EXCEPCION CANON
    c = math.ceil(k)  # EXCEPCION CANON
    if f == c:
        return ordenados[int(k)]
    return ordenados[f] * (c - k) + ordenados[c] * (k - f)


def cuartiles_helicoidales(datos):
    """Cuartiles Q1, Q2, Q3."""
    return (
        percentil_helicoidal(datos, 25),
        percentil_helicoidal(datos, 50),
        percentil_helicoidal(datos, 75),
    )


def rango_intercuartilico(datos):
    """Rango intercuartilico: Q3 - Q1."""
    q1, _, q3 = cuartiles_helicoidales(datos)
    return q3 - q1


# ============================================================
# CORRELACION Y COVARIANZA
# ============================================================

def covarianza_helicoidal(x, y):
    """Covarianza helicoidal."""
    if len(x) != len(y):
        raise ValueError("Las listas deben tener la misma longitud")
    if not x:
        raise ValueError("Las listas no pueden estar vacias")
    mx = media_helicoidal(x)
    my = media_helicoidal(y)
    n = len(x)
    suma = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
    factor = float(PHI9) ** (1 / 324)  # EXCEPCION CANON
    return (suma / n) * factor


def correlacion_helicoidal(x, y):
    """Coeficiente de correlacion de Pearson helicoidal."""
    sx = desviacion_estandar_helicoidal(x)
    sy = desviacion_estandar_helicoidal(y)
    if sx == 0 or sy == 0:
        raise ValueError("Desviacion estandar cero")
    return covarianza_helicoidal(x, y) / (sx * sy)


# ============================================================
# DISTRIBUCIONES
# ============================================================

def distribucion_uniforme_helicoidal(n, minimo=0, maximo=9, semilla=None):
    """Distribucion uniforme discreta en el canon (base 9)."""
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON
    return list(np.random.randint(minimo, maximo + 1, size=n))  # EXCEPCION CANON


def distribucion_normal_helicoidal(n, mu=None, sigma=None, semilla=None):
    """Distribucion normal helicoidal (mu = f_0 = 40.5, sigma = 1/9)."""
    if mu is None:
        mu = float(MU_9)  # EXCEPCION CANON
    if sigma is None:
        sigma = float(SIGMA_9)  # EXCEPCION CANON
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON
    return list(np.random.normal(mu, sigma, size=n))  # EXCEPCION CANON


def distribucion_binomial_helicoidal(n, p, size=1, semilla=None):
    """Distribucion binomial helicoidal."""
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON
    return np.random.binomial(n, p, size)  # EXCEPCION CANON


def distribucion_poisson_helicoidal(lam, size=1, semilla=None):
    """Distribucion de Poisson helicoidal."""
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON
    return np.random.poisson(lam, size)  # EXCEPCION CANON


def frecuencia_observada(datos):
    """Tabla de frecuencias observadas."""
    return dict(Counter(datos))


def frecuencia_relativa(datos):
    """Frecuencia relativa con factor helicoidal."""
    n = len(datos)
    if n == 0:
        raise ValueError("Los datos no pueden estar vacios")
    frec = frecuencia_observada(datos)
    factor = float(FACTOR_H9)  # EXCEPCION CANON
    return {v: (f / n) * factor for v, f in frec.items()}


# ============================================================
# MOMENTOS
# ============================================================

def momento_helicoidal(datos, k=1):
    """Momento central de orden k."""
    if not datos:
        raise ValueError("Los datos no pueden estar vacios")
    mu = media_helicoidal(datos)
    n = len(datos)
    suma = sum((x - mu) ** k for x in datos)
    factor = float(PHI9) ** (k / 324)  # EXCEPCION CANON
    return (suma / n) * factor


def asimetria_helicoidal(datos):
    """Coeficiente de asimetria (skewness): gamma_1 = m_3 / sigma_9^3."""
    sigma = desviacion_estandar_helicoidal(datos)
    if sigma == 0:
        raise ValueError("Desviacion estandar cero")
    return momento_helicoidal(datos, 3) / (sigma ** 3)


def curtosis_helicoidal(datos):
    """Coeficiente de curtosis: gamma_2 = m_4 / sigma_9^4 - 3."""
    sigma = desviacion_estandar_helicoidal(datos)
    if sigma == 0:
        raise ValueError("Desviacion estandar cero")
    return momento_helicoidal(datos, 4) / (sigma ** 4) - 3


# ============================================================
# INFERENCIA ESTADISTICA
# ============================================================

def intervalo_confianza(datos, nivel=None):
    """Intervalo de confianza helicoidal."""
    if nivel is None:
        nivel = float(NIVEL_CONFIANZA_9)  # EXCEPCION CANON
    n = len(datos)
    mu = media_helicoidal(datos)
    sigma = desviacion_estandar_helicoidal(datos)
    z = 1.645  # Para 90% de confianza
    error = z * sigma / math.sqrt(n)  # EXCEPCION CANON
    return (mu - error, mu + error)


def prueba_hipotesis_z(media_muestral, media_hipotetica, sigma, n):
    """Prueba de hipotesis (z-test)."""
    return (media_muestral - media_hipotetica) / (sigma / math.sqrt(n))  # EXCEPCION CANON


# ============================================================
# RESUMEN
# ============================================================

def resumen_estadistico(datos):
    """Diccionario con todas las medidas estadisticas."""
    return {
        "n": len(datos),
        "media": media_helicoidal(datos),
        "mediana": mediana_helicoidal(datos),
        "moda": moda_helicoidal(datos),
        "varianza": varianza_helicoidal(datos),
        "desviacion_estandar": desviacion_estandar_helicoidal(datos),
        "minimo": min(datos),
        "maximo": max(datos),
        "rango": rango_helicoidal(datos),
        "coef_variacion": coeficiente_variacion_helicoidal(datos),
        "cuartiles": cuartiles_helicoidales(datos),
        "iqr": rango_intercuartilico(datos),
        "asimetria": asimetria_helicoidal(datos),
        "curtosis": curtosis_helicoidal(datos),
    }


# ============================================================
# CONSTANTES ESTADISTICAS
# ============================================================

def constantes_estadisticas():
    """Diccionario con constantes estadisticas del canon."""
    return {
        "MU_9": {"valor": str(MU_9), "descripcion": "Media poblacional (f_0)"},
        "SIGMA_9": {"valor": str(SIGMA_9), "descripcion": "Desviacion estandar"},
        "NIVEL_CONFIANZA_9": {"valor": str(NIVEL_CONFIANZA_9), "descripcion": "Nivel de confianza"},
        "FACTOR_H9": {"valor": str(FACTOR_H9), "descripcion": "Factor helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "MU_9", "SIGMA_9", "NIVEL_CONFIANZA_9", "FACTOR_H9",
    "media_helicoidal", "mediana_helicoidal", "moda_helicoidal",
    "varianza_helicoidal", "desviacion_estandar_helicoidal",
    "rango_helicoidal", "coeficiente_variacion_helicoidal",
    "percentil_helicoidal", "cuartiles_helicoidales",
    "rango_intercuartilico",
    "covarianza_helicoidal", "correlacion_helicoidal",
    "distribucion_uniforme_helicoidal",
    "distribucion_normal_helicoidal",
    "distribucion_binomial_helicoidal",
    "distribucion_poisson_helicoidal",
    "frecuencia_observada", "frecuencia_relativa",
    "momento_helicoidal", "asimetria_helicoidal", "curtosis_helicoidal",
    "intervalo_confianza", "prueba_hipotesis_z",
    "resumen_estadistico",
    "constantes_estadisticas",
]