"""
Teoria de Nudos Helicoidal Base 9.
Nudos, invariantes, polinomios y enlaces.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con teoria de nudos numerica.
    Requiere numpy para parametrizaciones (linspace, sin, cos)
    sobre arrays.

    El canon interno (constante PI9) sigue siendo del sistema Base 9.
    Solo las OPERACIONES NUMERICAS usan numpy.

    Misma logica que machine_learning.py, computacion_cuantica.py,
    estadistica.py, teoria_representaciones.py.

REGLA FUNDAMENTAL:
    - pi_9 = 256/81 (NO pi euclidiano)
    - 2*pi_9 = 2 * 256/81
"""

import numpy as np  # EXCEPCION CANON: dependencia externa

from .constantes import PI9


# ============================================================
# NUDOS BASICOS
# ============================================================

def nudo_trivial():
    """Nudo trivial (sin cruces)."""
    return {"nombre": "trivial", "cruces": 0}


def nudo_trefoil():
    """Nudo trebol (3 cruces)."""
    return {"nombre": "trefoil", "cruces": 3}


def nudo_figura_ocho():
    """Nudo figura-ocho (4 cruces)."""
    return {"nombre": "figura-ocho", "cruces": 4}


def nudo_cinco():
    """Nudo de 5 cruces."""
    return {"nombre": "cinco", "cruces": 5}


# ============================================================
# POLINOMIOS DE NUDOS
# ============================================================

def polinomio_alexander(nudo):
    """Polinomio de Alexander del nudo."""
    polinomios = {
        "trivial": [1],
        "trefoil": [1, -1, 1],
        "figura-ocho": [1, -3, 1],
        "cinco": [1, -1, 1, -1, 1],
    }
    return polinomios.get(nudo["nombre"], [0])


def polinomio_jones(nudo):
    """Polinomio de Jones del nudo."""
    polinomios = {
        "trivial": [1],
        "trefoil": [1, 1, 1],
        "figura-ocho": [1, 0, -1, 0, 1],
        "cinco": [1, 1, 1, 1, 1],
    }
    return polinomios.get(nudo["nombre"], [0])


def polinomio_homfly(nudo):
    """Polinomio de HOMFLY del nudo."""
    polinomios = {
        "trivial": [[1]],
        "trefoil": [[1, 1], [1, 1]],
        "figura-ocho": [[1, 0, 1], [0, 1, 0], [1, 0, 1]],
    }
    return polinomios.get(nudo["nombre"], [[0]])


# ============================================================
# INVARIANTES
# ============================================================

def numero_cruces(nudo):
    """Numero de cruces."""
    return nudo.get("cruces", 0)


def genero_nudo(nudo):
    """Genero del nudo."""
    generos = {
        "trivial": 0,
        "trefoil": 1,
        "figura-ocho": 1,
        "cinco": 2,
    }
    return generos.get(nudo["nombre"], 0)


def es_nudo_alternante(nudo):
    """Verifica si el nudo es alternante."""
    alternantes = {"trivial", "trefoil", "figura-ocho", "cinco"}
    return nudo["nombre"] in alternantes


def es_nudo_prime(nudo):
    """Verifica si el nudo es primo."""
    primos = {"trivial", "trefoil", "figura-ocho", "cinco"}
    return nudo["nombre"] in primos


# ============================================================
# OPERACIONES CON NUDOS
# ============================================================

def suma_conectada(nudo1, nudo2):
    """Suma conectada de dos nudos."""
    return {
        "nombre": f"{nudo1['nombre']}#{nudo2['nombre']}",
        "cruces": nudo1["cruces"] + nudo2["cruces"],
    }


def reflexion_nudo(nudo):
    """Reflexión (imagen especular) del nudo."""
    return {"nombre": f"reflexión({nudo['nombre']})", "cruces": nudo["cruces"]}


def inversion_nudo(nudo):
    """Inversión del nudo."""
    return {"nombre": f"inversión({nudo['nombre']})", "cruces": nudo["cruces"]}


# ============================================================
# ENLACES
# ============================================================

def enlace_hopf():
    """Enlace de Hopf (2 componentes, 2 cruces)."""
    return {"nombre": "Hopf", "componentes": 2, "cruces": 2}


def enlace_borromeo():
    """Enlace de Borromeo (3 componentes)."""
    return {"nombre": "Borromeo", "componentes": 3, "cruces": 6}


def numero_enlazamiento(enlace):
    """Numero de enlazamiento entre componentes."""
    numeros = {"Hopf": 1, "Borromeo": 0}
    return numeros.get(enlace["nombre"], 0)


# ============================================================
# GRUPO FUNDAMENTAL DEL NUDO
# ============================================================

def grupo_fundamental_nudo(nudo):
    """Presentacion del grupo fundamental del complemento del nudo."""
    presentaciones = {
        "trivial": "<a | >",
        "trefoil": "<a, b | a^2 = b^3>",
        "figura-ocho": "<a, b | a^2 b^2 = b a^2 b>",
        "cinco": "<a, b | a^2 = b^5>",
    }
    return presentaciones.get(nudo["nombre"], "desconocido")


# ============================================================
# REPRESENTACION
# ============================================================

def parametrizacion_trefoil():
    """
    Parametrizacion del nudo trebol.

    Usa 2*pi_9 = 2 * 256/81 (canon Base 9).
    """
    t = np.linspace(0, 2 * float(PI9), 200)  # EXCEPCION CANON
    x = np.sin(t) + 2 * np.sin(2 * t)  # EXCEPCION CANON
    y = np.cos(t) - 2 * np.cos(2 * t)  # EXCEPCION CANON
    z = -np.sin(3 * t)  # EXCEPCION CANON
    return x, y, z


def parametrizacion_figura_ocho():
    """
    Parametrizacion del nudo figura-ocho.

    Usa 2*pi_9 = 2 * 256/81 (canon Base 9).
    """
    t = np.linspace(0, 2 * float(PI9), 200)  # EXCEPCION CANON
    x = (2 + np.cos(2 * t)) * np.cos(3 * t)  # EXCEPCION CANON
    y = (2 + np.cos(2 * t)) * np.sin(3 * t)  # EXCEPCION CANON
    z = np.sin(4 * t)  # EXCEPCION CANON
    return x, y, z


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "nudo_trivial", "nudo_trefoil", "nudo_figura_ocho", "nudo_cinco",
    "polinomio_alexander", "polinomio_jones", "polinomio_homfly",
    "numero_cruces", "genero_nudo",
    "es_nudo_alternante", "es_nudo_prime",
    "suma_conectada", "reflexion_nudo", "inversion_nudo",
    "enlace_hopf", "enlace_borromeo", "numero_enlazamiento",
    "grupo_fundamental_nudo",
    "parametrizacion_trefoil", "parametrizacion_figura_ocho",
]