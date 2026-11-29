"""
Proyección 16:9 = φ₉ para sólidos NSils.

REGLA DEL CANON:
    La proyección se hace en Fraction puro.
    La conversión a float solo ocurre en la capa de presentación.
"""
from fractions import Fraction
from base9.constantes import PHI9


def proyectar_pantalla(vertice_3d, aspect=PHI9):
    """Proyecta un vértice 3D a pantalla 2D respetando φ₉."""
    if hasattr(vertice_3d, "x"):
        x, y, z = vertice_3d.x, vertice_3d.y, vertice_3d.z
    else:
        x, y, z = vertice_3d

    x = Fraction(x)
    y = Fraction(y)
    z = Fraction(z)
    aspect = Fraction(aspect)

    z_eff = z if z != 0 else Fraction(1, 100)

    x_pant = x / z_eff
    y_pant = y / z_eff
    x_pant *= aspect

    return (x_pant, y_pant)