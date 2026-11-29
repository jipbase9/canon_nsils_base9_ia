# -*- coding: utf-8 -*-
"""
Sólidos 3D del canon Base 9.

Reglas:
    - Platónicos (cubo, tetraedro, octaedro, dodecaedro, icosaedro):
      coordenadas cartesianas explícitas en Fraction. NO usan cos9/sin9
      porque son puntos fijos, no rotaciones.
    - Sólidos de revolución (cilindro, cono) y curvas (espiral, rosa,
      cardioide, torsión, codo): usan cos9/sin9 y φ₉^k del canon.
    - Todos los vértices son Vector3_9 con componentes Fraction.
"""
from fractions import Fraction

from .vectores import Vector3_9
from .constantes import PHI9, U9, THETA9, F0
from .trigonometria import sin9, cos9


_CERO = Fraction(0)
_UNO = Fraction(1)
DZ_DEFECTO = Fraction(81, 2)
R0_DEFECTO = Fraction(100)


# ============================================================
# HELPERS
# ============================================================

def _vertice_polar(r, angulo, z):
    """Vértice en coordenadas polares canónicas (usa cos9/sin9)."""
    r = Fraction(r)
    angulo = int(angulo) % THETA9
    z = Fraction(z)
    return Vector3_9(
        r * cos9(angulo),
        r * sin9(angulo),
        z,
    )


def _validar_n(n, max_n=36):
    n = int(n)
    if n < 3:
        raise ValueError(f"n debe ser >= 3, recibido {n}")
    if n > max_n:
        raise ValueError(f"n debe ser <= {max_n}, recibido {n}")
    return n


def _angulo_por_vertice(n):
    if THETA9 % n == 0:
        return THETA9 // n
    return Fraction(THETA9, n)


# ============================================================
# PLATÓNICOS (cartesianos puros)
# ============================================================

def cubo(lado=2):
    """Cubo: 8 vértices cartesianos (±s, ±s, ±s) con s = lado/2."""
    s = Fraction(lado, 2)
    return [
        Vector3_9(-s, -s, -s),  # 0
        Vector3_9( s, -s, -s),  # 1
        Vector3_9( s,  s, -s),  # 2
        Vector3_9(-s,  s, -s),  # 3
        Vector3_9(-s, -s,  s),  # 4
        Vector3_9( s, -s,  s),  # 5
        Vector3_9( s,  s,  s),  # 6
        Vector3_9(-s,  s,  s),  # 7
    ]


def aristas_cubo():
    return [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]


def tetraedro(lado=2):
    """Tetraedro regular: 4 vértices cartesianos."""
    s = Fraction(lado, 2)
    return [
        Vector3_9( s,  s,  s),
        Vector3_9( s, -s, -s),
        Vector3_9(-s,  s, -s),
        Vector3_9(-s, -s,  s),
    ]


def aristas_tetraedro():
    return [
        (0, 1), (0, 2), (0, 3),
        (1, 2), (1, 3), (2, 3),
    ]


def octaedro(lado=2):
    """Octaedro: 6 vértices cartesianos (±s, 0, 0), (0, ±s, 0), (0, 0, ±s)."""
    s = Fraction(lado, 2)
    return [
        Vector3_9( s,  0,  0),
        Vector3_9(-s,  0,  0),
        Vector3_9( 0,  s,  0),
        Vector3_9( 0, -s,  0),
        Vector3_9( 0,  0,  s),
        Vector3_9( 0,  0, -s),
    ]


def aristas_octaedro():
    return [
        (0, 2), (0, 3), (0, 4), (0, 5),
        (1, 2), (1, 3), (1, 4), (1, 5),
        (2, 4), (2, 5),
        (3, 4), (3, 5),
    ]


def dodecaedro(lado=2):
    """Dodecaedro: 20 vértices cartesianos usando φ₉ = 16/9."""
    phi = PHI9
    inv_phi = Fraction(1) / phi
    s = Fraction(lado, 2)

    vertices = []
    # 8 vértices (±1, ±1, ±1)
    for x in (-1, 1):
        for y in (-1, 1):
            for z in (-1, 1):
                vertices.append(Vector3_9(x * s, y * s, z * s))
    # 4 vértices (0, ±1/φ₉, ±φ₉)
    for y in (-1, 1):
        for z in (-1, 1):
            vertices.append(Vector3_9(_CERO, y * inv_phi * s, z * phi * s))
    # 4 vértices (±1/φ₉, ±φ₉, 0)
    for x in (-1, 1):
        for y in (-1, 1):
            vertices.append(Vector3_9(x * inv_phi * s, y * phi * s, _CERO))
    # 4 vértices (±φ₉, 0, ±1/φ₉)
    for x in (-1, 1):
        for z in (-1, 1):
            vertices.append(Vector3_9(x * phi * s, _CERO, z * inv_phi * s))
    return vertices


def aristas_dodecaedro():
    """Aristas del dodecaedro: 30 aristas."""
    # Para simplificar, usamos aristas del convex hull aproximado.
    # Se puede calcular algorítmicamente, aquí las dejamos vacías
    # y el render usa solo los vértices (malla de puntos).
    return []


def icosaedro(lado=2):
    """Icosaedro: 12 vértices cartesianos usando φ₉ = 16/9."""
    phi = PHI9
    s = Fraction(lado, 2)
    return [
        Vector3_9(_CERO,  s,   phi * s),
        Vector3_9(_CERO,  s,  -phi * s),
        Vector3_9(_CERO, -s,   phi * s),
        Vector3_9(_CERO, -s,  -phi * s),
        Vector3_9( s,   phi * s, _CERO),
        Vector3_9( s,  -phi * s, _CERO),
        Vector3_9(-s,   phi * s, _CERO),
        Vector3_9(-s,  -phi * s, _CERO),
        Vector3_9( phi * s, _CERO,  s),
        Vector3_9( phi * s, _CERO, -s),
        Vector3_9(-phi * s, _CERO,  s),
        Vector3_9(-phi * s, _CERO, -s),
    ]


def aristas_icosaedro():
    """Aristas del icosaedro: 30 aristas."""
    return []


# ============================================================
# PRISMAS Y PIRÁMIDES (usando cos9/sin9)
# ============================================================

def prisma_nsils(n_lados=4, n_capas=2, r0=R0_DEFECTO, dz=DZ_DEFECTO):
    n_lados = _validar_n(n_lados, 36)
    n_capas = int(n_capas)
    if n_capas < 2:
        raise ValueError("n_capas debe ser >= 2")
    r0 = Fraction(r0)
    dz = Fraction(dz)
    angulo = _angulo_por_vertice(n_lados)
    vertices = []
    for capa in range(n_capas):
        for k in range(n_lados):
            ang = int(Fraction(k) * angulo)
            z = Fraction(capa) * dz
            vertices.append(_vertice_polar(r0, ang, z))
    return vertices


def aristas_prisma(n_lados, n_capas):
    n_lados = int(n_lados)
    n_capas = int(n_capas)
    aristas = []
    for capa in range(n_capas):
        for k in range(n_lados):
            i1 = capa * n_lados + k
            i2 = capa * n_lados + (k + 1) % n_lados
            aristas.append((i1, i2))
    for capa in range(n_capas - 1):
        for k in range(n_lados):
            i1 = capa * n_lados + k
            i2 = (capa + 1) * n_lados + k
            aristas.append((i1, i2))
    return aristas


def piramide_nsils(n_lados=4, n_capas=5, r0=R0_DEFECTO, dz=DZ_DEFECTO):
    n_lados = _validar_n(n_lados, 36)
    n_capas = int(n_capas)
    if n_capas < 2:
        raise ValueError("n_capas debe ser >= 2")
    r0 = Fraction(r0)
    dz = Fraction(dz)
    angulo = _angulo_por_vertice(n_lados)
    vertices = []
    for capa in range(n_capas):
        factor = Fraction(n_capas - capa, n_capas)
        r_capa = r0 * factor
        for k in range(n_lados):
            ang = int(Fraction(k) * angulo)
            z = Fraction(capa) * dz
            vertices.append(_vertice_polar(r_capa, ang, z))
    return vertices


def aristas_piramide(n_lados, n_capas):
    return aristas_prisma(n_lados, n_capas)


# ============================================================
# CILINDROS Y CONOS
# ============================================================

def cilindro_nsils(n_lados=12, n_capas=9, r0=R0_DEFECTO, dz=DZ_DEFECTO):
    return prisma_nsils(n_lados, n_capas, r0, dz)


def cono_nsils(n_lados=12, n_capas=9, r0_inicial=R0_DEFECTO,
               r0_final=Fraction(0), dz=DZ_DEFECTO):
    n_lados = _validar_n(n_lados, 36)
    n_capas = int(n_capas)
    if n_capas < 2:
        raise ValueError("n_capas debe ser >= 2")
    r0_inicial = Fraction(r0_inicial)
    r0_final = Fraction(r0_final)
    dz = Fraction(dz)
    angulo = _angulo_por_vertice(n_lados)
    vertices = []
    for capa in range(n_capas):
        t = Fraction(capa, n_capas - 1)
        r_capa = r0_inicial * (_UNO - t) + r0_final * t
        for k in range(n_lados):
            ang = int(Fraction(k) * angulo)
            z = Fraction(capa) * dz
            vertices.append(_vertice_polar(r_capa, ang, z))
    return vertices


# ============================================================
# CROMÁTICOS Y ESPIRALES
# ============================================================

def anillo_cromatico(r0=R0_DEFECTO, z=_CERO):
    """Anillo cromático: 12 vértices a 27°."""
    r0 = Fraction(r0)
    z = Fraction(z)
    vertices = []
    for k in range(12):
        ang = k * 27
        vertices.append(_vertice_polar(r0, ang, z))
    return vertices


def cilindro_cromatico(n_capas=9, r0=R0_DEFECTO, dz=DZ_DEFECTO):
    n_capas = int(n_capas)
    r0 = Fraction(r0)
    dz = Fraction(dz)
    vertices = []
    for capa in range(n_capas):
        for k in range(12):
            ang = k * 27
            z = Fraction(capa) * dz
            vertices.append(_vertice_polar(r0, ang, z))
    return vertices


def aristas_cromatico(n_capas):
    return aristas_prisma(12, n_capas)


def espiral_log_3d(r0=_UNO, n_pasos=36, dz=Fraction(1, 4)):
    vertices = []
    for i in range(n_pasos):
        ang = (i * U9) % 324
        r = Fraction(r0) * (PHI9 ** i)
        vertices.append(Vector3_9(
            r * cos9(ang),
            r * sin9(ang),
            Fraction(i) * dz,
        ))
    return vertices


def espiral_arquimedes_3d(r0=_UNO, n_pasos=36, dz=Fraction(1, 4)):
    vertices = []
    for i in range(n_pasos):
        ang = (i * U9) % 324
        r = Fraction(r0) * Fraction(i + 1)
        vertices.append(Vector3_9(
            r * cos9(ang),
            r * sin9(ang),
            Fraction(i) * dz,
        ))
    return vertices


def espiral_fermat_3d(r0=_UNO, n_pasos=36, dz=Fraction(1, 4)):
    """Espiral de Fermat: r² = a²·θ."""
    vertices = []
    for i in range(n_pasos):
        ang = (i * U9) % 324
        r = Fraction(r0) * Fraction(i + 1) ** 2
        vertices.append(Vector3_9(
            r * cos9(ang),
            r * sin9(ang),
            Fraction(i) * dz,
        ))
    return vertices


def rosa_polar_3d(n_petalos=3, r0=_UNO, n_pasos=36, dz=Fraction(1, 4)):
    vertices = []
    for i in range(n_pasos):
        ang = (i * U9) % 324
        r = Fraction(r0) * abs(Fraction(n_petalos * i, n_pasos) % 2 - 1)
        vertices.append(Vector3_9(
            r * cos9(ang),
            r * sin9(ang),
            Fraction(i) * dz,
        ))
    return vertices


def cardioide_3d(r0=_UNO, n_pasos=36, dz=Fraction(1, 4)):
    vertices = []
    for i in range(n_pasos):
        ang = (i * U9) % 324
        # Aproximación canónica de cardioide
        r = Fraction(r0) * (1 - cos9(ang))
        vertices.append(Vector3_9(
            r * cos9(ang),
            r * sin9(ang),
            Fraction(i) * dz,
        ))
    return vertices


def figura_torsion_3d(r0=_UNO, n_pasos=36, dz=Fraction(1, 4)):
    vertices = []
    for i in range(n_pasos):
        ang = (i * U9) % 324
        r = Fraction(r0) * (PHI9 ** (i // 3))
        vertices.append(Vector3_9(
            r * cos9(ang),
            r * sin9(ang),
            Fraction(i) * dz,
        ))
    return vertices


def figura_codo_real_3d(r0=Fraction(648), n_pasos=36, dz=Fraction(1, 4)):
    vertices = []
    for i in range(n_pasos):
        ang = (i * U9) % 324
        r = Fraction(r0) * (T9 ** (i // 9))
        vertices.append(Vector3_9(
            r * cos9(ang),
            r * sin9(ang),
            Fraction(i) * dz,
        ))
    return vertices


def aristas_espiral(n_vertices):
    return [(i, i + 1) for i in range(n_vertices - 1)]


# ============================================================
# CATÁLOGO
# ============================================================

def _cubo():
    return cubo(lado=2)


def _tetraedro():
    return tetraedro(lado=2)


def _octaedro():
    return octaedro(lado=2)


def _dodecaedro():
    return dodecaedro(lado=2)


def _icosaedro():
    return icosaedro(lado=2)


def _prisma_triangular():
    return prisma_nsils(3, 2, r0=_UNO, dz=_UNO)


def _prisma_hexagonal():
    return prisma_nsils(6, 2, r0=_UNO, dz=_UNO)


def _prisma_eneagonal():
    return prisma_nsils(9, 2, r0=_UNO, dz=_UNO)


def _piramide_cuadrada():
    return piramide_nsils(4, 5, r0=_UNO, dz=_UNO)


def _piramide_hexagonal():
    return piramide_nsils(6, 4, r0=_UNO, dz=_UNO)


def _piramide_triangular():
    return piramide_nsils(3, 5, r0=_UNO, dz=_UNO)


def _cilindro_12_3():
    return cilindro_nsils(12, 3, r0=_UNO, dz=_UNO)


def _cilindro_12_9():
    return cilindro_nsils(12, 9, r0=_UNO, dz=_UNO)


def _cono_puntiagudo():
    return cono_nsils(12, 9, _UNO, _CERO, _UNO)


def _cono_invertido():
    return cono_nsils(12, 9, Fraction(1, 4), _UNO, _UNO)


def _anillo():
    return anillo_cromatico(r0=_UNO, z=_CERO)


def _espiral_log():
    return espiral_log_3d(r0=Fraction(1, 100), n_pasos=36, dz=Fraction(1, 4))


def _espiral_arq():
    return espiral_arquimedes_3d(r0=Fraction(1, 100), n_pasos=36, dz=Fraction(1, 4))


def _rosa_polar():
    return rosa_polar_3d(3, r0=Fraction(1, 100), n_pasos=36, dz=Fraction(1, 4))


def _cardioide():
    return cardioide_3d(r0=Fraction(1, 100), n_pasos=36, dz=Fraction(1, 4))


def _torsion():
    return figura_torsion_3d(r0=Fraction(1, 100), n_pasos=36, dz=Fraction(1, 4))


def _codo_real():
    return figura_codo_real_3d(r0=Fraction(1, 2), n_pasos=36, dz=Fraction(1, 4))


SOLIDOS_EXTRA = {
    # --- Platónicos (cartesianos) ---
    "cubo": {
        "nombre": "Cubo (8 vértices)",
        "generador": _cubo,
        "aristas_fn": aristas_cubo,
        "categoria": "platonico",
    },
    "tetraedro": {
        "nombre": "Tetraedro (4 vértices)",
        "generador": _tetraedro,
        "aristas_fn": aristas_tetraedro,
        "categoria": "platonico",
    },
    "octaedro": {
        "nombre": "Octaedro (6 vértices)",
        "generador": _octaedro,
        "aristas_fn": aristas_octaedro,
        "categoria": "platonico",
    },
    "dodecaedro": {
        "nombre": "Dodecaedro (20 vértices)",
        "generador": _dodecaedro,
        "aristas_fn": aristas_dodecaedro,
        "categoria": "platonico",
    },
    "icosaedro": {
        "nombre": "Icosaedro (12 vértices)",
        "generador": _icosaedro,
        "aristas_fn": aristas_icosaedro,
        "categoria": "platonico",
    },
    # --- Prismas ---
    "prisma_triangular": {
        "nombre": "Prisma triangular",
        "generador": _prisma_triangular,
        "aristas_fn": lambda: aristas_prisma(3, 2),
        "categoria": "prisma",
    },
    "prisma_hexagonal": {
        "nombre": "Prisma hexagonal",
        "generador": _prisma_hexagonal,
        "aristas_fn": lambda: aristas_prisma(6, 2),
        "categoria": "prisma",
    },
    "prisma_eneagonal": {
        "nombre": "Prisma eneagonal",
        "generador": _prisma_eneagonal,
        "aristas_fn": lambda: aristas_prisma(9, 2),
        "categoria": "prisma",
    },
    # --- Pirámides ---
    "piramide_cuadrada": {
        "nombre": "Pirámide cuadrada",
        "generador": _piramide_cuadrada,
        "aristas_fn": lambda: aristas_piramide(4, 5),
        "categoria": "piramide",
    },
    "piramide_hexagonal": {
        "nombre": "Pirámide hexagonal",
        "generador": _piramide_hexagonal,
        "aristas_fn": lambda: aristas_piramide(6, 4),
        "categoria": "piramide",
    },
    "piramide_triangular": {
        "nombre": "Pirámide triangular",
        "generador": _piramide_triangular,
        "aristas_fn": lambda: aristas_piramide(3, 5),
        "categoria": "piramide",
    },
    # --- Cilindros y conos ---
    "cilindro_12_3": {
        "nombre": "Cilindro 12×3",
        "generador": _cilindro_12_3,
        "aristas_fn": lambda: aristas_cromatico(3),
        "categoria": "cilindro",
    },
    "cilindro_12_9": {
        "nombre": "Cilindro 12×9",
        "generador": _cilindro_12_9,
        "aristas_fn": lambda: aristas_cromatico(9),
        "categoria": "cilindro",
    },
    "cono_puntiagudo": {
        "nombre": "Cono puntiagudo",
        "generador": _cono_puntiagudo,
        "aristas_fn": lambda: aristas_prisma(12, 9),
        "categoria": "cono",
    },
    "cono_invertido": {
        "nombre": "Cono invertido",
        "generador": _cono_invertido,
        "aristas_fn": lambda: aristas_prisma(12, 9),
        "categoria": "cono",
    },
    # --- Cromáticos ---
    "anillo_cromatico": {
        "nombre": "Anillo cromático (12 vértices)",
        "generador": _anillo,
        "aristas_fn": lambda: [(i, (i + 1) % 12) for i in range(12)],
        "categoria": "cromatico",
    },
    # --- Espirales y curvas ---
    "espiral_log_3d": {
        "nombre": "Espiral logarítmica 3D",
        "generador": _espiral_log,
        "aristas_fn": lambda: aristas_espiral(36),
        "categoria": "espiral",
    },
    "espiral_arquimedes_3d": {
        "nombre": "Espiral de Arquímedes 3D",
        "generador": _espiral_arq,
        "aristas_fn": lambda: aristas_espiral(36),
        "categoria": "espiral",
    },
    "rosa_polar_3d": {
        "nombre": "Rosa polar 3D",
        "generador": _rosa_polar,
        "aristas_fn": lambda: aristas_espiral(36),
        "categoria": "curva",
    },
    "cardioide_3d": {
        "nombre": "Cardioide 3D",
        "generador": _cardioide,
        "aristas_fn": lambda: aristas_espiral(36),
        "categoria": "curva",
    },
    "torsion_3d": {
        "nombre": "Tensor de torsión 3D",
        "generador": _torsion,
        "aristas_fn": lambda: aristas_espiral(36),
        "categoria": "curva",
    },
    "codo_real_3d": {
        "nombre": "Codo real 3D",
        "generador": _codo_real,
        "aristas_fn": lambda: aristas_espiral(36),
        "categoria": "curva",
    },
}


def listar_solidos_extra():
    return list(SOLIDOS_EXTRA.keys())


def obtener_solido_extra(nombre):
    if nombre not in SOLIDOS_EXTRA:
        raise ValueError(f"Sólido desconocido: {nombre}")
    return SOLIDOS_EXTRA[nombre]


def generar_vertices_extra(nombre):
    return SOLIDOS_EXTRA[nombre]["generador"]()


def generar_aristas_extra(nombre):
    return SOLIDOS_EXTRA[nombre]["aristas_fn"]()


def categorias_solidos_extra():
    cats = {}
    for nombre, info in SOLIDOS_EXTRA.items():
        cat = info["categoria"]
        cats.setdefault(cat, []).append(nombre)
    return cats


__all__ = [
    "SOLIDOS_EXTRA",
    "listar_solidos_extra",
    "obtener_solido_extra",
    "generar_vertices_extra",
    "generar_aristas_extra",
    "categorias_solidos_extra",
    # Platónicos cartesianos
    "cubo", "aristas_cubo",
    "tetraedro", "aristas_tetraedro",
    "octaedro", "aristas_octaedro",
    "dodecaedro", "aristas_dodecaedro",
    "icosaedro", "aristas_icosaedro",
    # Prismas y pirámides
    "prisma_nsils", "aristas_prisma",
    "piramide_nsils", "aristas_piramide",
    "cilindro_nsils", "cono_nsils",
    "anillo_cromatico", "cilindro_cromatico", "aristas_cromatico",
    # Espirales y curvas
    "espiral_log_3d", "espiral_arquimedes_3d", "espiral_fermat_3d",
    "rosa_polar_3d", "cardioide_3d",
    "figura_torsion_3d", "figura_codo_real_3d",
    "aristas_espiral",
]