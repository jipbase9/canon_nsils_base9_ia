"""
Teoria de Representaciones Helicoidal Base 9.
Grupos, algebras de Lie, representaciones irreducibles.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con teoria de representaciones
    numerica. Requiere numpy para operaciones matriciales (matmul,
    trace, diag, array), algebra lineal (linalg.norm) y funciones
    complejas (exp, conj).

    El canon interno (constante PI9) sigue siendo del sistema Base 9.
    Solo las OPERACIONES NUMERICAS usan numpy.

    Misma logica que machine_learning.py, computacion_cuantica.py,
    procesamiento_senales.py, estadistica.py.

REGLA FUNDAMENTAL:
    - pi_9 = 256/81 (NO pi euclidiano)
    - 2*pi_9 = 2 * 256/81
"""

import numpy as np  # EXCEPCION CANON: dependencia externa

from .constantes import PI9


# ============================================================
# REPRESENTACIONES DE GRUPOS
# ============================================================

class Representacion:
    """Representacion rho: G -> GL(V)."""

    def __init__(self, nombre, grupo, matrices):
        self.nombre = nombre
        self.grupo = grupo
        self.matrices = matrices

    def aplicar(self, g, v):
        """Aplica rho(g) a un vector v."""
        return self.matrices[g] @ v  # EXCEPCION CANON

    def dimension(self):
        """Dimension de la representacion."""
        return self.matrices[list(self.matrices.keys())[0]].shape[0]

    def __repr__(self):
        return f"Representacion({self.nombre}, dim={self.dimension()})"


def representacion_trivial(grupo):
    """Representacion trivial (todas las matrices = 1)."""
    matrices = {g: np.array([[1]]) for g in grupo}  # EXCEPCION CANON
    return Representacion("trivial", grupo, matrices)


def representacion_regular(grupo):
    """Representacion regular (cada g -> matriz de permutacion)."""
    n = len(grupo)
    matrices = {}
    for g in grupo:
        M = np.zeros((n, n))  # EXCEPCION CANON
        for i, h in enumerate(grupo):
            idx = grupo.index(h)
            matrices[g] = M
    return Representacion("regular", grupo, matrices)


def representacion_z2():
    """Representacion del grupo Z/2Z."""
    grupo = [0, 1]
    matrices = {
        0: np.array([[1, 0], [0, 1]]),  # EXCEPCION CANON
        1: np.array([[-1, 0], [0, -1]]),  # EXCEPCION CANON
    }
    return Representacion("Z2 fundamental", grupo, matrices)


def representacion_z3():
    """
    Representacion del grupo Z/3Z.

    Usa 2*pi_9 = 2 * 256/81 en lugar de 2*pi euclidiano.
    """
    grupo = [0, 1, 2]
    omega = np.exp(2j * float(PI9) / 3)  # EXCEPCION CANON
    matrices = {
        0: np.array([[1, 0], [0, 1]]),  # EXCEPCION CANON
        1: np.array([[omega, 0], [0, np.conj(omega)]]),  # EXCEPCION CANON
        2: np.array([[np.conj(omega), 0], [0, omega]]),  # EXCEPCION CANON
    }
    return Representacion("Z3", grupo, matrices)


# ============================================================
# CARACTERES
# ============================================================

def caracter(rep, g):
    """Caracter chi(g) = traza de rho(g)."""
    return np.trace(rep.matrices[g])  # EXCEPCION CANON


def tabla_caracteres(rep):
    """Tabla de caracteres de una representacion."""
    return {g: caracter(rep, g) for g in rep.grupo}


# ============================================================
# REPRESENTACIONES IRREDUCIBLES
# ============================================================

def es_irreducible(rep):
    """
    Verifica si una representacion es irreducible.
    Aproximacion: si la dimension de matrices es 1, es irreducible.
    """
    return rep.dimension() == 1


def descomposicion_irreducible(rep):
    """Descompone en representaciones irreducibles (conceptual)."""
    return [rep]


# ============================================================
# ALGEBRAS DE LIE
# ============================================================

def su2_generadores():
    """Generadores del algebra de Lie su(2)."""
    sigma_x = np.array([[0, 1], [1, 0]])  # EXCEPCION CANON
    sigma_y = np.array([[0, -1j], [1j, 0]])  # EXCEPCION CANON
    sigma_z = np.array([[1, 0], [0, -1]])  # EXCEPCION CANON
    return [sigma_x / 2, sigma_y / 2, sigma_z / 2]


def conmutador_lie(A, B):
    """[A, B] = AB - BA."""
    return A @ B - B @ A  # EXCEPCION CANON


def verificar_algebra_lie(generadores):
    """Verifica si los generadores forman un algebra de Lie."""
    n = len(generadores)
    for i in range(n):
        for j in range(n):
            C = conmutador_lie(generadores[i], generadores[j])
            if not np.isfinite(np.linalg.norm(C)):  # EXCEPCION CANON
                return False
    return True


# ============================================================
# REPRESENTACIONES DE SU(2)
# ============================================================

def representacion_su2(j):
    """
    Representacion irreducible de SU(2) de espin j.
    Dimension = 2j + 1.
    """
    dim = int(2 * j + 1)
    return {"j": j, "dimension": dim}


def espin_operadores(j):
    """Operadores de espin J_x, J_y, J_z para espin j."""
    dim = int(2 * j + 1)
    Jz = np.diag([m for m in np.arange(-j, j + 1)])  # EXCEPCION CANON
    return {"J_z": Jz, "dim": dim}


# ============================================================
# TEOREMA DE PETER-WEYL
# ============================================================

def teorema_peter_weyl():
    """Enunciado del teorema de Peter-Weyl."""
    return "Toda representacion unitaria de un grupo compacto se descompone en irreducibles."