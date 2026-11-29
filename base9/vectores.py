"""
Vectores 3D canónicos (Fraction puro).

La retícula cromática usa 12 vértices a 27° (12 × 27° = 324°).

REGLA DEL CANON:
    - Lógica interna: Fraction puro, cero float.
    - Frontera (a_tupla): devuelve Fraction; la conversión a float
      ocurre en la capa de presentación (Plotly, matplotlib).
"""
from fractions import Fraction
from base9.trigonometria import sin9, cos9
from base9.constantes import PHI9, THETA9, U9


# ============================================================
# CONSTANTES DE LA RETÍCULA CROMÁTICA
# ============================================================

N_NOTAS_CROMATICAS = 12
ANGULO_POR_NOTA = 27

assert N_NOTAS_CROMATICAS * ANGULO_POR_NOTA == int(THETA9)


class Vector3_9:
    """Vector 3D con componentes Fraction."""

    def __init__(self, x=0, y=0, z=0):
        self.x = Fraction(x)
        self.y = Fraction(y)
        self.z = Fraction(z)

    def __add__(self, otro):
        return Vector3_9(self.x + otro.x, self.y + otro.y, self.z + otro.z)

    def __sub__(self, otro):
        return Vector3_9(self.x - otro.x, self.y - otro.y, self.z - otro.z)

    def __mul__(self, escalar):
        escalar = Fraction(escalar)
        return Vector3_9(self.x * escalar, self.y * escalar, self.z * escalar)

    def __rmul__(self, escalar):
        return self.__mul__(escalar)

    def producto_punto(self, otro):
        return self.x * otro.x + self.y * otro.y + self.z * otro.z

    def norma_cuadrado(self):
        return self.producto_punto(self)

    def producto_cruz(self, otro):
        return Vector3_9(
            self.y * otro.z - self.z * otro.y,
            self.z * otro.x - self.x * otro.z,
            self.x * otro.y - self.y * otro.x,
        )

    def a_tupla(self):
        """Tupla de Fraction (NO float)."""
        return (self.x, self.y, self.z)

    def __repr__(self):
        return f"V9({self.x}, {self.y}, {self.z})"


def vertice_en_reticula_cromatica(r, angulo_grados, z=0):
    """Genera un vértice en la retícula cromática de 27°."""
    r = Fraction(r)
    angulo_grados = int(angulo_grados) % 324
    z = Fraction(z)

    if angulo_grados % ANGULO_POR_NOTA != 0:
        raise ValueError(
            f"angulo {angulo_grados} no es múltiplo de {ANGULO_POR_NOTA}°"
        )

    angulo_canonico = (angulo_grados // 36) * 36
    angulo_canonico = angulo_canonico % 324

    return Vector3_9(
        r * cos9(angulo_canonico),
        r * sin9(angulo_canonico),
        z,
    )


def vertice_capa_indice(capa, i, j, r_base, dz):
    """Genera un vértice de una capa 3×3."""
    if i not in (0, 1, 2) or j not in (0, 1, 2):
        raise ValueError("i y j deben estar en {0, 1, 2}")

    x = (i - 1) * Fraction(1)
    y = (j - 1) * Fraction(1)

    r = Fraction(r_base) * (PHI9 ** (capa // 3))
    z = Fraction(capa) * Fraction(dz)

    return Vector3_9(x * r, y * r, z)


class Camara9:
    """Cámara helicoidal orbital."""

    def __init__(self, r=100, theta=0, phi=0, distancia=500):
        self.r = Fraction(r)
        self.theta = Fraction(theta) % 324
        self.phi = Fraction(phi) % 324
        self.distancia = Fraction(distancia)

    def posicion(self):
        return Vector3_9(
            self.distancia * cos9(self.theta) * cos9(self.phi),
            self.distancia * sin9(self.theta) * cos9(self.phi),
            self.distancia * sin9(self.phi),
        )

    def rotar(self, dtheta=36, dphi=0):
        """Rota la cámara con aritmética exacta (Fraction puro)."""
        dtheta = Fraction(dtheta)
        dphi = Fraction(dphi)
        self.theta = (self.theta + dtheta) % 324
        self.phi = (self.phi + dphi) % 324