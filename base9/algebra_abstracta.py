"""
Álgebra Abstracta Helicoidal Base 9.
Grupos, anillos, cuerpos y homomorfismos.

REGLA FUNDAMENTAL:
    - Todas las operaciones con enteros o Fraction
    - NO se usa math (gcd propio)
    - NO se usa numpy ni float
"""

from .constantes import PHI9


# ============================================================
# HELPERS CANÓNICOS (sin math)
# ============================================================

def _gcd(a, b):
    """Máximo común divisor (algoritmo de Euclides)."""
    a, b = abs(int(a)), abs(int(b))
    while b:
        a, b = b, a % b
    return a


# ============================================================
# GRUPOS
# ============================================================

class GrupoHelicoidal:
    """
    Grupo helicoidal (G, ⊗, e).

    Args:
        nombre (str): Nombre del grupo
        elementos (iterable): Elementos del grupo
        operacion (callable): Operación binaria
        neutro: Elemento neutro
    """

    def __init__(self, nombre, elementos, operacion, neutro):
        self.nombre = nombre
        self.elementos = set(elementos)
        self.operacion = operacion
        self.neutro = neutro

    def verificar_cierre(self):
        """Verifica que el grupo es cerrado bajo la operación."""
        for a in self.elementos:
            for b in self.elementos:
                if self.operacion(a, b) not in self.elementos:
                    return False
        return True

    def verificar_asociatividad(self):
        """Verifica la asociatividad."""
        for a in self.elementos:
            for b in self.elementos:
                for c in self.elementos:
                    if self.operacion(self.operacion(a, b), c) != \
                       self.operacion(a, self.operacion(b, c)):
                        return False
        return True

    def inverso(self, a):
        """Encuentra el inverso de a."""
        for b in self.elementos:
            if self.operacion(a, b) == self.neutro:
                return b
        raise ValueError(f"No existe inverso para {a}")

    def verificar_inversos(self):
        """Verifica que todos los elementos tienen inverso."""
        for a in self.elementos:
            try:
                self.inverso(a)
            except ValueError:
                return False
        return True

    def verificar_grupo(self):
        """Verifica si cumple los axiomas de grupo."""
        return (self.verificar_cierre() and
                self.verificar_asociatividad() and
                self.verificar_inversos())

    def __repr__(self):
        return f"GrupoHelicoidal({self.nombre}, |G|={len(self.elementos)})"


class GrupoAbelianoHelicoidal(GrupoHelicoidal):
    """Grupo abeliano (conmutativo)."""

    def verificar_conmutatividad(self):
        for a in self.elementos:
            for b in self.elementos:
                if self.operacion(a, b) != self.operacion(b, a):
                    return False
        return True

    def verificar_grupo(self):
        return super().verificar_grupo() and self.verificar_conmutatividad()


# ============================================================
# ANILLOS
# ============================================================

class AnilloHelicoidal:
    """
    Anillo helicoidal (R, ⊕, ⊗).
    """

    def __init__(self, nombre, elementos, suma, producto, cero, uno):
        self.nombre = nombre
        self.elementos = set(elementos)
        self.suma = suma
        self.producto = producto
        self.cero = cero
        self.uno = uno

    def verificar_distributividad(self):
        """Verifica a·(b+c) = a·b + a·c."""
        for a in self.elementos:
            for b in self.elementos:
                for c in self.elementos:
                    izq = self.producto(a, self.suma(b, c))
                    der = self.suma(self.producto(a, b), self.producto(a, c))
                    if izq != der:
                        return False
        return True

    def __repr__(self):
        return f"AnilloHelicoidal({self.nombre}, |R|={len(self.elementos)})"


# ============================================================
# HOMOMORFISMOS
# ============================================================

def homomorfismo_grupos(G1, G2, f):
    """
    Verifica si f: G1 → G2 es un homomorfismo de grupos.
    f(a · b) = f(a) · f(b)
    """
    for a in G1.elementos:
        for b in G1.elementos:
            izq = f(G1.operacion(a, b))
            der = G2.operacion(f(a), f(b))
            if izq != der:
                return False
    return True


def isomorfismo_grupos(G1, G2, f):
    """
    Verifica si f es un isomorfismo (biyectivo + homomorfismo).
    """
    if not homomorfismo_grupos(G1, G2, f):
        return False
    imagenes = {f(a) for a in G1.elementos}
    return imagenes == G2.elementos


# ============================================================
# GRUPOS ESPECÍFICOS DEL CANON
# ============================================================

def grupo_ciclico_helicoidal(n):
    """
    Grupo cíclico Z/nZ helicoidal.
    Elementos: 0, 1, ..., n-1
    Operación: suma módulo n
    """
    elementos = list(range(n))
    operacion = lambda a, b: (a + b) % n
    return GrupoAbelianoHelicoidal(
        f"Z/{n}Z",
        elementos,
        operacion,
        neutro=0
    )


def grupo_multiplicativo_helicoidal(n):
    """
    Grupo multiplicativo (Z/nZ)* helicoidal.
    Elementos: enteros coprimos con n
    Operación: multiplicación módulo n

    Usa _gcd propio (canon Base 9, sin math).
    """
    elementos = [a for a in range(1, n) if _gcd(a, n) == 1]
    operacion = lambda a, b: (a * b) % n
    return GrupoAbelianoHelicoidal(
        f"(Z/{n}Z)*",
        elementos,
        operacion,
        neutro=1
    )


def orden_elemento_helicoidal(G, a):
    """
    Orden de un elemento en un grupo.
    Mínimo k tal que a^k = e.
    """
    actual = a
    k = 1
    while actual != G.neutro:
        actual = G.operacion(actual, a)
        k += 1
        if k > len(G.elementos):
            return None
    return k


__all__ = [
    "GrupoHelicoidal",
    "GrupoAbelianoHelicoidal",
    "AnilloHelicoidal",
    "homomorfismo_grupos",
    "isomorfismo_grupos",
    "grupo_ciclico_helicoidal",
    "grupo_multiplicativo_helicoidal",
    "orden_elemento_helicoidal",
]