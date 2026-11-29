"""
Renderizado 3D de sólidos NSils.

REGLA DEL CANON:
    - Lógica interna: Fraction puro.
    - a_tupla() devuelve Fraction; la conversión a float
      ocurre en la capa de presentación (Plotly, etc.).
"""
from fractions import Fraction
from base9.vectores import Vector3_9, Camara9


class Objeto9:
    """Objeto 3D canónico."""

    def __init__(self, nombre, vertices, aristas, caras, color=(8, 8, 8)):
        self.nombre = nombre
        self.vertices = vertices
        self.aristas = aristas
        self.caras = caras
        self.color = color


class Escena9:
    """Escena 3D canónica."""

    def __init__(self):
        self.objetos = []
        self.camara = Camara9()

    def agregar(self, objeto):
        self.objetos.append(objeto)

    def renderizar(self):
        """Renderiza la escena en Fraction puro."""
        from base9.colores import rgb9_a_hex

        resultado = []
        for obj in self.objetos:
            color_hex = rgb9_a_hex(*obj.color)
            resultado.append({
                "nombre": obj.nombre,
                "vertices": [v.a_tupla() for v in obj.vertices],
                "aristas": obj.aristas,
                "caras": obj.caras,
                "color": color_hex,
            })
        return resultado