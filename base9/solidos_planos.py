# -*- coding: utf-8 -*-
"""
Figuras planas 2D del canon Base 9.

Reglas:
    - Cuadriláteros (cuadrado, rectángulo): coordenadas cartesianas
      explícitas en Fraction.
    - Polígonos regulares (triángulo, pentágono, hexágono, etc.):
      coordenadas cartesianas calculadas con cos9/sin9 del canon.
    - Curvas planas (círculo, disco, elipse, estrella):
      usan cos9/sin9 del canon.

Auditado por test_coherencia_canon.py como CANÓNICO.

CERO math. CERO float. CERO numpy.
El corazón clásico euclídeo NO está aquí: vive en
modulos/corazon_euclideo.py (capa de interfaz).
"""
from fractions import Fraction

from .vectores import Vector3_9
from .constantes import PHI9, PI9, T9, THETA9, U9
from .trigonometria import sin9, cos9


_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# HELPERS
# ============================================================

def _polar_a_xy(r, angulo_grados):
    """Convierte (r, ángulo) a (x, y) usando cos9/sin9 del canon."""
    ang = int(angulo_grados) % 324
    x = Fraction(r) * cos9(ang)
    y = Fraction(r) * sin9(ang)
    return x, y


def _cerrar(aristas, n):
    if n > 2:
        aristas.append((n - 1, 0))
    return aristas


# ============================================================
# CUADRILÁTEROS (cartesianos puros)
# ============================================================

def cuadrado_plano(lado=2):
    """Cuadrado de lado L centrado en el origen, plano XY."""
    s = Fraction(lado, 2)
    return [
        Vector3_9(-s, -s, _CERO),
        Vector3_9( s, -s, _CERO),
        Vector3_9( s,  s, _CERO),
        Vector3_9(-s,  s, _CERO),
    ]


def aristas_cuadrado():
    return [(0, 1), (1, 2), (2, 3), (3, 0)]


def rectangulo_plano(ancho=2, alto=1):
    """Rectángulo centrado en el origen."""
    w = Fraction(ancho, 2)
    h = Fraction(alto, 2)
    return [
        Vector3_9(-w, -h, _CERO),
        Vector3_9( w, -h, _CERO),
        Vector3_9( w,  h, _CERO),
        Vector3_9(-w,  h, _CERO),
    ]


def aristas_rectangulo():
    return [(0, 1), (1, 2), (2, 3), (3, 0)]


# ============================================================
# POLÍGONOS REGULARES (cos9/sin9 del canon)
# ============================================================

def poligono_regular(n_lados, r0=50):
    """Polígono regular con N lados usando ángulos del canon."""
    if 324 % n_lados != 0:
        raise ValueError(
            f"n_lados={n_lados} no divide a 324. "
            f"Divisores válidos: 1,2,3,4,6,9,12,18,27,36,54,81,108,162,324"
        )
    r0 = Fraction(r0)
    angulo_central = 324 // n_lados
    vertices = []
    for i in range(n_lados):
        ang = (i * angulo_central) % 324
        x, y = _polar_a_xy(r0, ang)
        vertices.append(Vector3_9(x, y, _CERO))
    return vertices


def aristas_poligono(n_lados):
    return _cerrar([(i, i + 1) for i in range(n_lados - 1)], n_lados)


def triangulo_plano(r0=50):
    return poligono_regular(3, r0)


def pentagono_plano(r0=50):
    return poligono_regular(5, r0)


def hexagono_plano(r0=50):
    return poligono_regular(6, r0)


def heptagono_plano(r0=50):
    return poligono_regular(7, r0)


def octogono_plano(r0=50):
    return poligono_regular(8, r0)


def eneagono_plano(r0=50):
    return poligono_regular(9, r0)


def decagono_plano(r0=50):
    return poligono_regular(10, r0)


# ============================================================
# CÍRCULO, DISCO, ELIPSE
# ============================================================

def circulo_plano(r0=50, n_puntos=12):
    """
    Círculo plano con N puntos en el contorno.
    Usa 12 puntos (uno por nota cromática) por defecto.
    """
    r0 = Fraction(r0)
    vertices = []
    for i in range(n_puntos):
        ang = (i * 324) // n_puntos
        x, y = _polar_a_xy(r0, ang)
        vertices.append(Vector3_9(x, y, _CERO))
    return vertices


def aristas_circulo(n_puntos=12):
    return _cerrar([(i, i + 1) for i in range(n_puntos - 1)], n_puntos)


def disco_plano(r0=50, n_anillos=3, n_por_anillo=12):
    """Disco relleno con anillos concéntricos."""
    r0 = Fraction(r0)
    vertices = [Vector3_9(_CERO, _CERO, _CERO)]  # centro
    for k in range(1, n_anillos + 1):
        r_k = r0 * Fraction(k, n_anillos)
        for i in range(n_por_anillo):
            ang = (i * 324) // n_por_anillo
            x, y = _polar_a_xy(r_k, ang)
            vertices.append(Vector3_9(x, y, _CERO))
    return vertices


def aristas_disco(n_anillos=3, n_por_anillo=12):
    aristas = []
    # Centro a primer anillo
    for i in range(n_por_anillo):
        aristas.append((0, 1 + i))
    # Anillos concéntricos
    for k in range(1, n_anillos):
        inicio_k = 1 + (k - 1) * n_por_anillo
        inicio_k1 = 1 + k * n_por_anillo
        for i in range(n_por_anillo):
            aristas.append((inicio_k + i, inicio_k1 + i))
    # Tangenciales (dentro de cada anillo)
    for k in range(1, n_anillos + 1):
        inicio = 1 + (k - 1) * n_por_anillo
        for i in range(n_por_anillo):
            aristas.append((inicio + i, inicio + (i + 1) % n_por_anillo))
    return aristas


def elipse_plano(a=50, b=30, n_puntos=12):
    """Elipse con semiejes a (X) y b (Y)."""
    a = Fraction(a)
    b = Fraction(b)
    vertices = []
    for i in range(n_puntos):
        ang = (i * 324) // n_puntos
        x = a * cos9(ang)
        y = b * sin9(ang)
        vertices.append(Vector3_9(x, y, _CERO))
    return vertices


def aristas_elipse(n_puntos=12):
    return _cerrar([(i, i + 1) for i in range(n_puntos - 1)], n_puntos)


# ============================================================
# ESTRELLA
# ============================================================

def estrella_plano(n_puntas=5, r_ext=50, r_int=20):
    """Estrella con N puntas."""
    vertices = []
    total = n_puntas * 2
    for i in range(total):
        r = Fraction(r_ext) if i % 2 == 0 else Fraction(r_int)
        ang = (i * 324) // total
        x, y = _polar_a_xy(r, ang)
        vertices.append(Vector3_9(x, y, _CERO))
    return vertices


def aristas_estrella(n_puntas=5):
    total = n_puntas * 2
    return _cerrar([(i, i + 1) for i in range(total - 1)], total)


# ============================================================
# CATÁLOGO
# ============================================================

SOLIDOS_PLANOS = {
    # Cuadriláteros (cartesianos)
    "cuadrado_plano": {
        "nombre": "Cuadrado plano",
        "generador": cuadrado_plano,
        "aristas_fn": aristas_cuadrado,
        "categoria": "cuadrilatero",
    },
    "rectangulo_plano": {
        "nombre": "Rectángulo plano",
        "generador": rectangulo_plano,
        "aristas_fn": aristas_rectangulo,
        "categoria": "cuadrilatero",
    },
    # Polígonos regulares (cos9/sin9)
    "triangulo_plano": {
        "nombre": "Triángulo plano",
        "generador": triangulo_plano,
        "aristas_fn": lambda: aristas_poligono(3),
        "categoria": "poligono",
    },
    "pentagono_plano": {
        "nombre": "Pentágono plano",
        "generador": pentagono_plano,
        "aristas_fn": lambda: aristas_poligono(5),
        "categoria": "poligono",
    },
    "hexagono_plano": {
        "nombre": "Hexágono plano",
        "generador": hexagono_plano,
        "aristas_fn": lambda: aristas_poligono(6),
        "categoria": "poligono",
    },
    "heptagono_plano": {
        "nombre": "Heptágono plano",
        "generador": heptagono_plano,
        "aristas_fn": lambda: aristas_poligono(7),
        "categoria": "poligono",
    },
    "octogono_plano": {
        "nombre": "Octógono plano",
        "generador": octogono_plano,
        "aristas_fn": lambda: aristas_poligono(8),
        "categoria": "poligono",
    },
    "eneagono_plano": {
        "nombre": "Eneágono plano (9 lados)",
        "generador": eneagono_plano,
        "aristas_fn": lambda: aristas_poligono(9),
        "categoria": "poligono",
    },
    "decagono_plano": {
        "nombre": "Decágono plano",
        "generador": decagono_plano,
        "aristas_fn": lambda: aristas_poligono(10),
        "categoria": "poligono",
    },
    # Círculos
    "circulo_plano": {
        "nombre": "Círculo plano",
        "generador": circulo_plano,
        "aristas_fn": aristas_circulo,
        "categoria": "circulo",
    },
    "disco_plano": {
        "nombre": "Disco plano (relleno)",
        "generador": disco_plano,
        "aristas_fn": aristas_disco,
        "categoria": "circulo",
    },
    "elipse_plano": {
        "nombre": "Elipse plana",
        "generador": elipse_plano,
        "aristas_fn": aristas_elipse,
        "categoria": "circulo",
    },
    # Curvas
    "estrella_plano": {
        "nombre": "Estrella de 5 puntas",
        "generador": estrella_plano,
        "aristas_fn": aristas_estrella,
        "categoria": "curva",
    },
}


def listar_solidos_planos():
    return list(SOLIDOS_PLANOS.keys())


def obtener_solido_plano(nombre):
    if nombre not in SOLIDOS_PLANOS:
        raise ValueError(f"Sólido plano desconocido: {nombre}")
    return SOLIDOS_PLANOS[nombre]


def generar_vertices_plano(nombre):
    return SOLIDOS_PLANOS[nombre]["generador"]()


def generar_aristas_plano(nombre):
    return SOLIDOS_PLANOS[nombre]["aristas_fn"]()


def categorias_solidos_planos():
    cats = {}
    for nombre, info in SOLIDOS_PLANOS.items():
        cat = info["categoria"]
        cats.setdefault(cat, []).append(nombre)
    return cats


__all__ = [
    "SOLIDOS_PLANOS",
    "listar_solidos_planos",
    "obtener_solido_plano",
    "generar_vertices_plano",
    "generar_aristas_plano",
    "categorias_solidos_planos",
    # Cuadriláteros
    "cuadrado_plano", "aristas_cuadrado",
    "rectangulo_plano", "aristas_rectangulo",
    # Polígonos
    "poligono_regular", "aristas_poligono",
    "triangulo_plano", "pentagono_plano", "hexagono_plano",
    "heptagono_plano", "octogono_plano", "eneagono_plano", "decagono_plano",
    # Círculos
    "circulo_plano", "aristas_circulo",
    "disco_plano", "aristas_disco",
    "elipse_plano", "aristas_elipse",
    # Curvas
    "estrella_plano", "aristas_estrella",
]