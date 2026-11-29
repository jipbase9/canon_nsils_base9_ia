# -*- coding: utf-8 -*-
"""
Geometría Primitivas 3D — Motor paramétrico con 20 primitivas profesionales.

Cada función devuelve (vertices, caras):
    - vertices: list[tuple[float, float, float]]
    - caras:    list[tuple[int, int, int]]   (triángulos)

USO:
    from base9.geometria_primitivas import obtener_primitiva
    vertices, caras = obtener_primitiva("esfera", radio=1.5, n_anillos=24)

CATEGORÍAS:
    - Platónicos       (5): tetraedro, cubo, octaedro, dodecaedro, icosaedro
    - Revolución       (5): esfera, cilindro, cono, toro, casquete
    - Prismas/Pirámides(5): prisma_n, piramide_n, tronco_cono, tronco_piramide, antiprisma
    - Avanzadas        (5): toroide_nudo, helice, moebius, klein, parametrica

REGLA:
    - Esta geometría es VISUAL, no canónica.
    - Usa numpy/float sin problema.
    - NO se mezcla con el canon Base 9 (Fraction).
"""
import numpy as np


# ============================================================
# UTILIDADES
# ============================================================

def _triangular_cuadrilateros(caras_quad):
    """
    Convierte caras cuadriláteras (i1,i2,i3,i4) en triángulos (i1,i2,i3), (i1,i3,i4).
    """
    triangulos = []
    for quad in caras_quad:
        if len(quad) == 3:
            triangulos.append(tuple(quad))
        elif len(quad) == 4:
            i1, i2, i3, i4 = quad
            triangulos.append((i1, i2, i3))
            triangulos.append((i1, i3, i4))
        elif len(quad) > 4:
            # Abanico desde el primero
            for k in range(1, len(quad) - 1):
                triangulos.append((quad[0], quad[k], quad[k + 1]))
    return triangulos


def _malla_uv(func, u_range, v_range, nu, nv, cerrado_u=False, cerrado_v=False):
    """
    Genera una malla UV a partir de una función paramétrica.

    Args:
        func: función f(u, v) → (x, y, z)
        u_range: (u_min, u_max)
        v_range: (v_min, v_max)
        nu, nv: número de divisiones
        cerrado_u: si True, el u final coincide con el inicial (no duplica)
        cerrado_v: idem para v

    Returns:
        (vertices, caras)
    """
    u_vals = np.linspace(u_range[0], u_range[1], nu + (0 if cerrado_u else 1))
    v_vals = np.linspace(v_range[0], v_range[1], nv + (0 if cerrado_v else 1))

    vertices = []
    for i, u in enumerate(u_vals):
        for j, v in enumerate(v_vals):
            x, y, z = func(u, v)
            vertices.append((float(x), float(y), float(z)))

    def idx(i, j):
        # Envoltura para cerrado
        if cerrado_u:
            i = i % nu
        if cerrado_v:
            j = j % nv
        return i * len(v_vals) + j

    caras = []
    for i in range(nu if cerrado_u else nu):
        for j in range(nv if cerrado_v else nv):
            if not cerrado_u and i >= nu:
                continue
            if not cerrado_v and j >= nv:
                continue
            i1 = idx(i, j)
            i2 = idx(i + 1, j)
            i3 = idx(i + 1, j + 1)
            i4 = idx(i, j + 1)
            caras.append((i1, i2, i3, i4))

    return vertices, _triangular_cuadrilateros(caras)


# ============================================================
# FAMILIA 1 — SÓLIDOS PLATÓNICOS
# ============================================================

def tetraedro(lado=1.0):
    """Tetraedro regular."""
    a = lado / np.sqrt(2)
    vertices = [
        (a, a, a), (a, -a, -a), (-a, a, -a), (-a, -a, a),
    ]
    caras = [
        (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3),
    ]
    return vertices, caras


def cubo(lado=1.0):
    """Cubo de 8 vértices y 12 caras triangulares."""
    h = lado / 2
    vertices = [
        (-h, -h, -h), (h, -h, -h), (h, h, -h), (-h, h, -h),
        (-h, -h, h), (h, -h, h), (h, h, h), (-h, h, h),
    ]
    caras_quad = [
        (0, 1, 2, 3),  # base inferior
        (4, 5, 6, 7),  # base superior
        (0, 1, 5, 4),  # frontal
        (1, 2, 6, 5),  # derecha
        (2, 3, 7, 6),  # trasera
        (3, 0, 4, 7),  # izquierda
    ]
    return vertices, _triangular_cuadrilateros(caras_quad)


def octaedro(lado=1.0):
    """Octaedro regular."""
    a = lado / np.sqrt(2)
    vertices = [
        (a, 0, 0), (-a, 0, 0),
        (0, a, 0), (0, -a, 0),
        (0, 0, a), (0, 0, -a),
    ]
    caras = [
        (0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4),
        (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5),
    ]
    return vertices, caras


def dodecaedro(lado=1.0):
    """Dodecaedro regular (20 vértices, 36 caras triangulares)."""
    phi = (1 + np.sqrt(5)) / 2
    inv_phi = 1 / phi
    a = lado / 2

    # 20 vértices del dodecaedro
    vertices = [
        (a, a, a), (a, a, -a), (a, -a, a), (a, -a, -a),
        (-a, a, a), (-a, a, -a), (-a, -a, a), (-a, -a, -a),
        (0, a * inv_phi, a * phi), (0, a * inv_phi, -a * phi),
        (0, -a * inv_phi, a * phi), (0, -a * inv_phi, -a * phi),
        (a * inv_phi, a * phi, 0), (a * inv_phi, -a * phi, 0),
        (-a * inv_phi, a * phi, 0), (-a * inv_phi, -a * phi, 0),
        (a * phi, 0, a * inv_phi), (a * phi, 0, -a * inv_phi),
        (-a * phi, 0, a * inv_phi), (-a * phi, 0, -a * inv_phi),
    ]

    # 12 caras pentagonales → 36 triangulares
    pentagonos = [
        (0, 8, 10, 2, 16),
        (0, 16, 17, 1, 12),
        (12, 1, 9, 5, 14),
        (14, 5, 19, 18, 4),
        (4, 18, 6, 10, 8),
        (3, 17, 16, 2, 13),
        (3, 13, 15, 7, 11),
        (11, 7, 19, 5, 9),
        (9, 1, 17, 3, 11),
        (7, 15, 6, 18, 19),
        (13, 2, 10, 6, 15),
        (0, 12, 14, 4, 8),
    ]
    caras = _triangular_cuadrilateros(pentagonos)
    return vertices, caras


def icosaedro(lado=1.0):
    """Icosaedro regular (12 vértices, 20 caras triangulares)."""
    phi = (1 + np.sqrt(5)) / 2
    a = lado / 2

    vertices = [
        (-a, a * phi, 0), (a, a * phi, 0), (-a, -a * phi, 0), (a, -a * phi, 0),
        (0, -a, a * phi), (0, a, a * phi), (0, -a, -a * phi), (0, a, -a * phi),
        (a * phi, 0, -a), (a * phi, 0, a), (-a * phi, 0, -a), (-a * phi, 0, a),
    ]
    caras = [
        (0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11),
        (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
        (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9),
        (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1),
    ]
    return vertices, caras


# ============================================================
# FAMILIA 2 — SÓLIDOS DE REVOLUCIÓN
# ============================================================

def esfera(radio=1.0, n_anillos=24, n_segmentos=32):
    """Esfera paramétrica."""
    def f(u, v):
        # u: ángulo vertical (0..pi), v: ángulo horizontal (0..2pi)
        x = radio * np.sin(u) * np.cos(v)
        y = radio * np.sin(u) * np.sin(v)
        z = radio * np.cos(u)
        return x, y, z

    return _malla_uv(
        f,
        u_range=(0, np.pi),
        v_range=(0, 2 * np.pi),
        nu=n_anillos,
        nv=n_segmentos,
        cerrado_u=False,
        cerrado_v=True,
    )


def cilindro(radio=1.0, altura=2.0, n_lados=32):
    """Cilindro con tapas."""
    def lateral(u, v):
        # u: ángulo, v: altura
        x = radio * np.cos(u)
        y = radio * np.sin(u)
        z = -altura / 2 + v * altura
        return x, y, z

    v_lat, c_lat = _malla_uv(
        lateral,
        u_range=(0, 2 * np.pi),
        v_range=(0, 1),
        nu=n_lados,
        nv=1,
        cerrado_u=True,
        cerrado_v=False,
    )

    # Tapas como abanicos
    vertices = list(v_lat)
    caras = list(c_lat)

    # Tapa inferior
    idx_centro_inf = len(vertices)
    vertices.append((0, 0, -altura / 2))
    for i in range(n_lados):
        i1 = i
        i2 = (i + 1) % n_lados
        caras.append((idx_centro_inf, i2, i1))

    # Tapa superior
    idx_centro_sup = len(vertices)
    vertices.append((0, 0, altura / 2))
    offset_sup = n_lados
    for i in range(n_lados):
        i1 = offset_sup + i
        i2 = offset_sup + (i + 1) % n_lados
        caras.append((idx_centro_sup, i1, i2))

    return vertices, caras


def cono(radio_base=1.0, altura=2.0, n_lados=32):
    """Cono con base y punta."""
    def lateral(u, v):
        # u: ángulo, v: 0 (base) a 1 (punta)
        r = radio_base * (1 - v)
        x = r * np.cos(u)
        y = r * np.sin(u)
        z = -altura / 2 + v * altura
        return x, y, z

    v_lat, c_lat = _malla_uv(
        lateral,
        u_range=(0, 2 * np.pi),
        v_range=(0, 1),
        nu=n_lados,
        nv=1,
        cerrado_u=True,
        cerrado_v=False,
    )

    vertices = list(v_lat)
    caras = list(c_lat)

    # Tapa inferior
    idx_centro = len(vertices)
    vertices.append((0, 0, -altura / 2))
    for i in range(n_lados):
        i1 = i
        i2 = (i + 1) % n_lados
        caras.append((idx_centro, i2, i1))

    return vertices, caras


def toro(radio_mayor=1.0, radio_menor=0.3, n_u=32, n_v=16):
    """Toro (donut)."""
    def f(u, v):
        x = (radio_mayor + radio_menor * np.cos(v)) * np.cos(u)
        y = (radio_mayor + radio_menor * np.cos(v)) * np.sin(u)
        z = radio_menor * np.sin(v)
        return x, y, z

    return _malla_uv(
        f,
        u_range=(0, 2 * np.pi),
        v_range=(0, 2 * np.pi),
        nu=n_u,
        nv=n_v,
        cerrado_u=True,
        cerrado_v=True,
    )


def casquete_esferico(radio=1.0, angulo_grados=90, n_anillos=12, n_segmentos=24):
    """Casquete esférico (parte de una esfera)."""
    angulo_max = np.radians(angulo_grados)

    def f(u, v):
        x = radio * np.sin(u) * np.cos(v)
        y = radio * np.sin(u) * np.sin(v)
        z = radio * np.cos(u)
        return x, y, z

    v, c = _malla_uv(
        f,
        u_range=(0, angulo_max),
        v_range=(0, 2 * np.pi),
        nu=n_anillos,
        nv=n_segmentos,
        cerrado_u=False,
        cerrado_v=True,
    )

    # Tapa plana inferior
    vertices = list(v)
    caras = list(c)
    idx_centro = len(vertices)
    vertices.append((0, 0, radio * np.cos(angulo_max)))

    # Anillo del borde inferior
    offset = n_anillos * n_segmentos  # índice del primer vértice del anillo inferior
    for i in range(n_segmentos):
        i1 = offset + i
        i2 = offset + (i + 1) % n_segmentos
        caras.append((idx_centro, i2, i1))

    return vertices, caras


# ============================================================
# FAMILIA 3 — PRISMAS Y PIRÁMIDES
# ============================================================

def prisma_n_lados(n=6, radio=1.0, altura=2.0):
    """Prisma regular de N lados."""
    if n < 3:
        n = 3

    vertices = []
    # Base inferior
    for i in range(n):
        ang = 2 * np.pi * i / n
        vertices.append((radio * np.cos(ang), radio * np.sin(ang), -altura / 2))
    # Base superior
    for i in range(n):
        ang = 2 * np.pi * i / n
        vertices.append((radio * np.cos(ang), radio * np.sin(ang), altura / 2))

    caras = []
    # Lateral
    for i in range(n):
        i1 = i
        i2 = (i + 1) % n
        i3 = n + (i + 1) % n
        i4 = n + i
        caras.append((i1, i2, i3, i4))

    # Tapas
    caras.append(tuple(range(n - 1, -1, -1)))         # inferior
    caras.append(tuple(range(n, 2 * n)))              # superior

    return vertices, _triangular_cuadrilateros(caras)


def piramide_n_lados(n=4, radio=1.0, altura=2.0):
    """Pirámide regular de N lados."""
    if n < 3:
        n = 3

    vertices = []
    for i in range(n):
        ang = 2 * np.pi * i / n
        vertices.append((radio * np.cos(ang), radio * np.sin(ang), -altura / 2))

    # Punta
    idx_punta = len(vertices)
    vertices.append((0, 0, altura / 2))

    caras = []
    # Caras laterales (triángulos)
    for i in range(n):
        i1 = i
        i2 = (i + 1) % n
        caras.append((i1, i2, idx_punta))

    # Base
    caras.append(tuple(range(n - 1, -1, -1)))

    return vertices, _triangular_cuadrilateros(caras)


def tronco_cono(r_sup=0.5, r_inf=1.0, altura=2.0, n_lados=32):
    """Tronco de cono (cilindro truncado)."""
    def f(u, v):
        r = r_inf + (r_sup - r_inf) * v
        x = r * np.cos(u)
        y = r * np.sin(u)
        z = -altura / 2 + v * altura
        return x, y, z

    v_lat, c_lat = _malla_uv(
        f,
        u_range=(0, 2 * np.pi),
        v_range=(0, 1),
        nu=n_lados,
        nv=1,
        cerrado_u=True,
        cerrado_v=False,
    )

    vertices = list(v_lat)
    caras = list(c_lat)

    # Tapa inferior
    idx_inf = len(vertices)
    vertices.append((0, 0, -altura / 2))
    for i in range(n_lados):
        caras.append((idx_inf, (i + 1) % n_lados, i))

    # Tapa superior
    idx_sup = len(vertices)
    vertices.append((0, 0, altura / 2))
    offset = n_lados
    for i in range(n_lados):
        caras.append((idx_sup, offset + i, offset + (i + 1) % n_lados))

    return vertices, caras


def tronco_piramide(n=4, r_sup=0.5, r_inf=1.0, altura=2.0):
    """Tronco de pirámide de N lados."""
    if n < 3:
        n = 3

    vertices = []
    for i in range(n):
        ang = 2 * np.pi * i / n
        vertices.append((r_inf * np.cos(ang), r_inf * np.sin(ang), -altura / 2))
    for i in range(n):
        ang = 2 * np.pi * i / n
        vertices.append((r_sup * np.cos(ang), r_sup * np.sin(ang), altura / 2))

    caras = []
    for i in range(n):
        i1 = i
        i2 = (i + 1) % n
        i3 = n + (i + 1) % n
        i4 = n + i
        caras.append((i1, i2, i3, i4))

    caras.append(tuple(range(n - 1, -1, -1)))
    caras.append(tuple(range(n, 2 * n)))

    return vertices, _triangular_cuadrilateros(caras)


def antiprisma(n=6, radio=1.0, altura=2.0):
    """Antiprisma: dos polígonos rotados 180°."""
    if n < 3:
        n = 3

    vertices = []
    for i in range(n):
        ang = 2 * np.pi * i / n
        vertices.append((radio * np.cos(ang), radio * np.sin(ang), -altura / 2))
    for i in range(n):
        ang = 2 * np.pi * i / n + np.pi / n  # rotado
        vertices.append((radio * np.cos(ang), radio * np.sin(ang), altura / 2))

    caras = []
    # Triángulos laterales
    for i in range(n):
        # Triángulo "hacia arriba"
        caras.append((i, (i + 1) % n, n + i))
        # Triángulo "hacia abajo"
        caras.append(((i + 1) % n, n + (i + 1) % n, n + i))

    # Tapas
    caras.append(tuple(range(n - 1, -1, -1)))
    caras.append(tuple(range(n, 2 * n)))

    return vertices, caras


# ============================================================
# FAMILIA 4 — SUPERFICIES AVANZADAS
# ============================================================

def toroide_nudo(p=2, q=3, radio_mayor=1.0, radio_menor=0.3, n_u=64, n_v=16):
    """
    Toroide con nudo (p, q) — como el nudo trébol paramétrico.
    p, q: enteros coprimos. (2,3) = nudo trébol.
    """
    def f(u, v):
        # Curva del nudo en el toro
        cos_q = np.cos(q * u / p)
        sin_q = np.sin(q * u / p)
        r_curva = radio_mayor + radio_menor * cos_q
        x0 = r_curva * np.cos(u)
        y0 = r_curva * np.sin(u)
        z0 = radio_menor * sin_q

        # Tubo alrededor de la curva
        # Vector tangente aproximado
        eps = 0.001
        cos_q2 = np.cos(q * (u + eps) / p)
        sin_q2 = np.sin(q * (u + eps) / p)
        r2 = radio_mayor + radio_menor * cos_q2
        x1 = r2 * np.cos(u + eps)
        y1 = r2 * np.sin(u + eps)
        z1 = radio_menor * sin_q2

        tx = (x1 - x0) / eps
        ty = (y1 - y0) / eps
        tz = (z1 - z0) / eps
        norm = np.sqrt(tx ** 2 + ty ** 2 + tz ** 2) + 1e-9
        tx /= norm
        ty /= norm
        tz /= norm

        # Vector normal (aprox)
        nx = -ty
        ny = tx
        nz = 0
        norm2 = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2) + 1e-9
        nx /= norm2
        ny /= norm2
        nz /= norm2

        # Vector binormal
        bx = ty * nz - tz * ny
        by = tz * nx - tx * nz
        bz = tx * ny - ty * nx

        # Punto del tubo
        x = x0 + radio_menor * (nx * np.cos(v) + bx * np.sin(v))
        y = y0 + radio_menor * (ny * np.cos(v) + by * np.sin(v))
        z = z0 + radio_menor * (nz * np.cos(v) + bz * np.sin(v))
        return x, y, z

    return _malla_uv(
        f,
        u_range=(0, 2 * np.pi * p),
        v_range=(0, 2 * np.pi),
        nu=n_u,
        nv=n_v,
        cerrado_u=False,  # la curva del nudo no cierra en u=0
        cerrado_v=True,
    )


def helice(radio=1.0, paso=0.5, vueltas=3, grosor=0.1, n_u=64, n_v=12):
    """Hélice tubular."""
    def f(u, v):
        # u: 0..1 (parámetro de la hélice), v: ángulo del tubo
        ang = 2 * np.pi * vueltas * u
        x0 = radio * np.cos(ang)
        y0 = radio * np.sin(ang)
        z0 = paso * ang

        # Tangente
        tx = -radio * np.sin(ang)
        ty = radio * np.cos(ang)
        tz = paso
        norm = np.sqrt(tx ** 2 + ty ** 2 + tz ** 2) + 1e-9
        tx /= norm
        ty /= norm
        tz /= norm

        # Normal (aproximación radial)
        nx, ny, nz = -tx, -ty, 0
        norm2 = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2) + 1e-9
        nx /= norm2
        ny /= norm2
        nz /= norm2

        # Binormal
        bx = ty * nz - tz * ny
        by = tz * nx - tx * nz
        bz = tx * ny - ty * nx

        x = x0 + grosor * (nx * np.cos(v) + bx * np.sin(v))
        y = y0 + grosor * (ny * np.cos(v) + by * np.sin(v))
        z = z0 + grosor * (nz * np.cos(v) + bz * np.sin(v))
        return x, y, z

    return _malla_uv(
        f,
        u_range=(0, 1),
        v_range=(0, 2 * np.pi),
        nu=n_u,
        nv=n_v,
        cerrado_u=False,
        cerrado_v=True,
    )


def cinta_moebius(radio=1.0, ancho=0.4, n_u=64, n_v=8):
    """Cinta de Möbius."""
    def f(u, v):
        # u: 0..2π (vuelta), v: -1..1 (ancho)
        x = (radio + (ancho / 2) * v * np.cos(u / 2)) * np.cos(u)
        y = (radio + (ancho / 2) * v * np.cos(u / 2)) * np.sin(u)
        z = (ancho / 2) * v * np.sin(u / 2)
        return x, y, z

    return _malla_uv(
        f,
        u_range=(0, 2 * np.pi),
        v_range=(-1, 1),
        nu=n_u,
        nv=n_v,
        cerrado_u=False,   # Möbius no es cerrado en u
        cerrado_v=False,
    )


def botella_klein(escala=1.0, n_u=48, n_v=24):
    """Botella de Klein (inmersión clásica)."""
    a = 2.0 * escala

    def f(u, v):
        if u < np.pi:
            x = a * (1 + np.cos(v)) * np.cos(u) + 3 * np.cos(u) * (1 + np.sin(v))
            z = -2 * a * np.sin(v)
        else:
            x = a * (1 + np.cos(v)) * np.cos(u) - 3 * np.cos(u) * (1 + np.sin(v))
            z = -2 * a * np.sin(v) + 6 * np.sin(u)
        y = a * (1 + np.cos(v)) * np.sin(u)
        return x, y, z

    return _malla_uv(
        f,
        u_range=(0, 2 * np.pi),
        v_range=(0, 2 * np.pi),
        nu=n_u,
        nv=n_v,
        cerrado_u=False,
        cerrado_v=True,
    )


def superficie_parametrica(func, u_range=(0, 2 * np.pi), v_range=(0, 2 * np.pi),
                            n_u=32, n_v=32, cerrado_u=False, cerrado_v=False):
    """
    Superficie paramétrica libre.

    Args:
        func: función f(u, v) → (x, y, z)
        u_range, v_range: rangos
        n_u, n_v: resoluciones
        cerrado_u, cerrado_v: si los bordes coinciden

    Returns:
        (vertices, caras)
    """
    return _malla_uv(
        func,
        u_range=u_range,
        v_range=v_range,
        nu=n_u,
        nv=n_v,
        cerrado_u=cerrado_u,
        cerrado_v=cerrado_v,
    )


# ============================================================
# CATÁLOGO Y API UNIFICADA
# ============================================================

PRIMITIVAS = {
    # ---- Familia 1: Platónicos ----
    "tetraedro": {
        "nombre": "Tetraedro",
        "categoria": "platonicos",
        "funcion": tetraedro,
        "params": {"lado": 1.0},
    },
    "cubo": {
        "nombre": "Cubo",
        "categoria": "platonicos",
        "funcion": cubo,
        "params": {"lado": 1.0},
    },
    "octaedro": {
        "nombre": "Octaedro",
        "categoria": "platonicos",
        "funcion": octaedro,
        "params": {"lado": 1.0},
    },
    "dodecaedro": {
        "nombre": "Dodecaedro",
        "categoria": "platonicos",
        "funcion": dodecaedro,
        "params": {"lado": 1.0},
    },
    "icosaedro": {
        "nombre": "Icosaedro",
        "categoria": "platonicos",
        "funcion": icosaedro,
        "params": {"lado": 1.0},
    },

    # ---- Familia 2: Revolución ----
    "esfera": {
        "nombre": "Esfera",
        "categoria": "revolucion",
        "funcion": esfera,
        "params": {"radio": 1.0, "n_anillos": 24, "n_segmentos": 32},
    },
    "cilindro": {
        "nombre": "Cilindro",
        "categoria": "revolucion",
        "funcion": cilindro,
        "params": {"radio": 1.0, "altura": 2.0, "n_lados": 32},
    },
    "cono": {
        "nombre": "Cono",
        "categoria": "revolucion",
        "funcion": cono,
        "params": {"radio_base": 1.0, "altura": 2.0, "n_lados": 32},
    },
    "toro": {
        "nombre": "Toro",
        "categoria": "revolucion",
        "funcion": toro,
        "params": {"radio_mayor": 1.0, "radio_menor": 0.3, "n_u": 32, "n_v": 16},
    },
    "casquete": {
        "nombre": "Casquete esférico",
        "categoria": "revolucion",
        "funcion": casquete_esferico,
        "params": {"radio": 1.0, "angulo_grados": 90, "n_anillos": 12, "n_segmentos": 24},
    },

    # ---- Familia 3: Prismas y Pirámides ----
    "prisma": {
        "nombre": "Prisma N-lados",
        "categoria": "prismas",
        "funcion": prisma_n_lados,
        "params": {"n": 6, "radio": 1.0, "altura": 2.0},
    },
    "piramide": {
        "nombre": "Pirámide N-lados",
        "categoria": "prismas",
        "funcion": piramide_n_lados,
        "params": {"n": 4, "radio": 1.0, "altura": 2.0},
    },
    "tronco_cono": {
        "nombre": "Tronco de cono",
        "categoria": "prismas",
        "funcion": tronco_cono,
        "params": {"r_sup": 0.5, "r_inf": 1.0, "altura": 2.0, "n_lados": 32},
    },
    "tronco_piramide": {
        "nombre": "Tronco de pirámide",
        "categoria": "prismas",
        "funcion": tronco_piramide,
        "params": {"n": 4, "r_sup": 0.5, "r_inf": 1.0, "altura": 2.0},
    },
    "antiprisma": {
        "nombre": "Antiprisma N-lados",
        "categoria": "prismas",
        "funcion": antiprisma,
        "params": {"n": 6, "radio": 1.0, "altura": 2.0},
    },

    # ---- Familia 4: Superficies Avanzadas ----
    "toroide_nudo": {
        "nombre": "Toroide anudado (2,3)",
        "categoria": "avanzadas",
        "funcion": toroide_nudo,
        "params": {"p": 2, "q": 3, "radio_mayor": 1.0, "radio_menor": 0.3,
                   "n_u": 64, "n_v": 16},
    },
    "helice": {
        "nombre": "Hélice tubular",
        "categoria": "avanzadas",
        "funcion": helice,
        "params": {"radio": 1.0, "paso": 0.5, "vueltas": 3, "grosor": 0.1,
                   "n_u": 64, "n_v": 12},
    },
    "moebius": {
        "nombre": "Cinta de Möbius",
        "categoria": "avanzadas",
        "funcion": cinta_moebius,
        "params": {"radio": 1.0, "ancho": 0.4, "n_u": 64, "n_v": 8},
    },
    "klein": {
        "nombre": "Botella de Klein",
        "categoria": "avanzadas",
        "funcion": botella_klein,
        "params": {"escala": 1.0, "n_u": 48, "n_v": 24},
    },
}


def listar_primitivas():
    """Devuelve lista de nombres de las 19 primitivas."""
    return list(PRIMITIVAS.keys())


def obtener_primitiva(nombre, **kwargs):
    """
    Obtiene la geometría de una primitiva.

    Args:
        nombre: clave de PRIMITIVAS
        **kwargs: parámetros específicos de la primitiva

    Returns:
        (vertices, caras)
    """
    if nombre not in PRIMITIVAS:
        raise ValueError(f"Primitiva desconocida: {nombre}")

    info = PRIMITIVAS[nombre]
    params = dict(info["params"])
    params.update(kwargs)

    return info["funcion"](**params)


def categorias_primitivas():
    """Devuelve {categoria: [nombres]}."""
    cats = {}
    for nombre, info in PRIMITIVAS.items():
        cat = info["categoria"]
        cats.setdefault(cat, []).append(nombre)
    return cats


# ============================================================
# VERIFICACIÓN
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print(" GEOMETRÍA PRIMITIVAS — Verificación")
    print("=" * 70)

    for cat, nombres in categorias_primitivas().items():
        print(f"\n📁 {cat.upper()}:")
        for nombre in nombres:
            v, c = obtener_primitiva(nombre)
            print(f"  ✅ {nombre:<20} {len(v):>5} vértices, {len(c):>5} caras")


__all__ = [
    "PRIMITIVAS",
    "listar_primitivas",
    "obtener_primitiva",
    "categorias_primitivas",
    # Funciones individuales
    "tetraedro", "cubo", "octaedro", "dodecaedro", "icosaedro",
    "esfera", "cilindro", "cono", "toro", "casquete_esferico",
    "prisma_n_lados", "piramide_n_lados",
    "tronco_cono", "tronco_piramide", "antiprisma",
    "toroide_nudo", "helice", "cinta_moebius", "botella_klein",
    "superficie_parametrica",
]