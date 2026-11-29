# -*- coding: utf-8 -*-
"""
Constructor de sólidos 3D desde el GrafoCanon.

El GRAFO aporta:
    - Valores canónicos exactos (φ₉, sin₉(36), ℏ₉, ...)
    - Relaciones verificadas (φ₉·ψ₉=T₉, φ₉²=π₉, ...)

Este módulo aporta:
    - Topología (cuántos vértices, cómo se conectan)
    - Geometría (cómo se ubican los vértices en 3D)
    - Caras TRIANGULADAS explícitamente para evitar la
      triangulación ambigua de Plotly cuando los quads no
      son coplanares (pirámides, conos, reticulas cónicas).

REGLA FUNDAMENTAL:
    - Vértices: Vector3_9 con Fraction.
    - CERO float, math, numpy.
    - Toda constante se consulta al grafo, no se hardcodea.
    - Las caras laterales son TRIÁNGULOS explícitos, no quads.
    - Las tapas se triangulan en fan desde un vértice.
    - El cubo SÍ usa quads coplanares (caso especial).
"""
from fractions import Fraction

from .grafo import GrafoCanon
from .vectores import Vector3_9
from .render_3d import Objeto9, Escena9
from .colores import COLORES_9
from .trigonometria import sin9, cos9


_CERO = Fraction(0)


# ============================================================
# CATÁLOGO DE FAMILIAS
# ============================================================

FAMILIAS = {
    "espiral_canon": {
        "nombre": "Espiral logarítmica del canon",
        "descripcion": "r(θ) = R · φ₉^(θ/36). Crece por φ₉ cada 36°.",
        "constructor": "espiral_canon",
        "color": "amarillo",
    },
    "prisma_9": {
        "nombre": "Prisma de 9 lados",
        "descripcion": "n_lados = e₉ = 9, n_capas = 9, radio = π₉, dz = f₀/u₉.",
        "constructor": "prisma_9",
        "color": "cian",
    },
    "piramide_9": {
        "nombre": "Pirámide de 9 lados",
        "descripcion": "Base de 9 lados, 9 capas decrecientes.",
        "constructor": "piramide_9",
        "color": "violeta",
    },
    "cono_canon": {
        "nombre": "Cono del canon",
        "descripcion": "Radio decrece linealmente, 9 capas.",
        "constructor": "cono_canon",
        "color": "naranja",
    },
    "cubo_phi9": {
        "nombre": "Cubo con arista φ₉",
        "descripcion": "Arista = φ₉ = 16/9.",
        "constructor": "cubo_phi9",
        "color": "verde",
    },
    "reticula_cromatica": {
        "nombre": "Retícula cromática 12×9",
        "descripcion": "12 notas × 9 capas, paso angular u₉/3 = 12°.",
        "constructor": "reticula_cromatica",
        "color": "magenta",
    },
    "espiral_cromatica": {
        "nombre": "Espiral cromática",
        "descripcion": "12 notas por vuelta, radio crece por φ₉ cada vuelta.",
        "constructor": "espiral_cromatica",
        "color": "amarillo",
    },
    "helice_phi9": {
        "nombre": "Hélice del canon",
        "descripcion": "Radio = φ₉^(k/36), z = k.",
        "constructor": "helice_phi9",
        "color": "rosa",
    },
}


# ============================================================
# HELPERS
# ============================================================

def _g(g):
    """Valida y normaliza el grafo de entrada."""
    if not isinstance(g, GrafoCanon):
        raise TypeError(
            f"Se espera GrafoCanon, recibí {type(g).__name__}"
        )
    return g


def _valor(g, nombre, default=None):
    """
    Consulta un valor al grafo. Si no existe, usa `default`.
    Siempre devuelve Fraction o el default.
    """
    v = g.valor_de(nombre)
    if v is None:
        if default is None:
            raise KeyError(
                f"El grafo no conoce '{nombre}'. "
                f"Carga conjeturas_base9.json o añade el átomo."
            )
        return Fraction(default)
    return Fraction(v)


def _int_valor(g, nombre, default=None):
    """Consulta un valor y lo convierte a int (asume denominador 1)."""
    v = _valor(g, nombre, default)
    if v.denominator != 1:
        raise ValueError(
            f"'{nombre}' no es entero: {v}. No se puede usar como índice."
        )
    return int(v)


def _caras_laterales_prisma(n_lados, n_capas):
    """
    Genera las caras laterales de un prisma/pirámide/cono como
    TRIÁNGULOS explícitos.

    ¿Por qué triángulos y no quads?
        Cuando el radio varía entre capas (pirámides, conos,
        reticulas cónicas), los 4 vértices de un quad NO son
        coplanares. Plotly triangula quads de forma ambigua,
        produciendo triángulos "retorcidos" o cruzados.

        Al triangular explícitamente con orientación consistente
        (a→b→c y a→c→d), evitamos ese problema.

    Cada quad (capa k, lado i) se convierte en:
        - Triángulo 1: (a, b, c)
        - Triángulo 2: (a, c, d)
    donde:
        a = (capa k, lado i)
        b = (capa k, lado i+1)
        c = (capa k+1, lado i+1)
        d = (capa k+1, lado i)
    """
    caras = []
    for capa in range(n_capas - 1):
        for k in range(n_lados):
            k_next = (k + 1) % n_lados
            a = capa * n_lados + k
            b = capa * n_lados + k_next
            c = (capa + 1) * n_lados + k_next
            d = (capa + 1) * n_lados + k
            # Dos triángulos con la misma orientación
            caras.append((a, b, c))
            caras.append((a, c, d))
    return caras


def _caras_tapas_prisma(n_lados, n_capas):
    """
    Genera las caras de las tapas superior e inferior.

    Como los polígonos pueden tener N lados (no siempre 3),
    se triangulan en fan desde el vértice 0 de cada tapa.
    """
    caras = []

    # Tapa inferior (capa 0): fan desde el vértice 0
    for k in range(1, n_lados - 1):
        caras.append((0, k, k + 1))

    # Tapa superior (capa n_capas-1): fan desde el primer vértice de esa capa
    base_sup = (n_capas - 1) * n_lados
    for k in range(1, n_lados - 1):
        caras.append((base_sup, base_sup + k, base_sup + k + 1))

    return caras


def _caras_tapa_inferior(n_lados):
    """Solo la tapa inferior triangulada (para conos)."""
    caras = []
    for k in range(1, n_lados - 1):
        caras.append((0, k, k + 1))
    return caras


# ============================================================
# CONSTRUCTORES
# ============================================================

def espiral_canon(g, n_pasos=9, r0=1, dz=1):
    """
    Espiral logarítmica del canon. Es una curva → sin caras.
    """
    g = _g(g)
    phi = _valor(g, "φ₉")
    u9 = _int_valor(g, "u₉", 36)
    r0 = Fraction(r0)
    dz = Fraction(dz)

    vertices = []
    r = r0
    for k in range(n_pasos):
        ang = (k * u9) % 324
        vertices.append(Vector3_9(
            r * cos9(ang),
            r * sin9(ang),
            Fraction(k) * dz,
        ))
        r *= phi

    aristas = [(i, i + 1) for i in range(n_pasos - 1)]
    return Objeto9(
        nombre=f"espiral_canon({n_pasos})",
        vertices=vertices,
        aristas=aristas,
        caras=[],
        color=COLORES_9["amarillo"],
    )


def prisma_9(g, n_lados=None, n_capas=None, radio=None, dz=None):
    """
    Prisma N×M con caras laterales trianguladas + tapas en fan.
    """
    g = _g(g)
    if n_lados is None:
        n_lados = _int_valor(g, "e₉", 9)
    if n_capas is None:
        n_capas = _int_valor(g, "e₉", 9)
    if radio is None:
        radio = _valor(g, "π₉")
    if dz is None:
        dz = _valor(g, "f₀") / _valor(g, "u₉")
    radio = Fraction(radio)
    dz = Fraction(dz)

    angulo = Fraction(324, n_lados)
    vertices = []
    for capa in range(n_capas):
        for k in range(n_lados):
            ang = int(k * angulo) % 324
            vertices.append(Vector3_9(
                radio * cos9(ang),
                radio * sin9(ang),
                Fraction(capa) * dz,
            ))

    # ── Aristas ──
    aristas = []
    for capa in range(n_capas):
        for k in range(n_lados):
            i1 = capa * n_lados + k
            i2 = capa * n_lados + (k + 1) % n_lados
            aristas.append((i1, i2))
    for capa in range(n_capas - 1):
        for k in range(n_lados):
            aristas.append((
                capa * n_lados + k,
                (capa + 1) * n_lados + k,
            ))

    # ── Caras (trianguladas) ──
    caras = _caras_laterales_prisma(n_lados, n_capas)
    caras += _caras_tapas_prisma(n_lados, n_capas)

    return Objeto9(
        nombre=f"prisma_{n_lados}x{n_capas}",
        vertices=vertices,
        aristas=aristas,
        caras=caras,
        color=COLORES_9["cian"],
    )


def piramide_9(g, n_lados=None, n_capas=None, r0=None, dz=None):
    """
    Pirámide: base de N lados, M capas, radio decrece linealmente.
    Caras laterales trianguladas (evita la "arruga" cuando
    los vértices de un quad no son coplanares).
    """
    g = _g(g)
    if n_lados is None:
        n_lados = _int_valor(g, "e₉", 9)
    if n_capas is None:
        n_capas = _int_valor(g, "e₉", 9)
    if r0 is None:
        r0 = _valor(g, "π₉")
    if dz is None:
        dz = _valor(g, "f₀") / _valor(g, "u₉")
    r0 = Fraction(r0)
    dz = Fraction(dz)

    angulo = Fraction(324, n_lados)
    vertices = []
    for capa in range(n_capas):
        factor = Fraction(n_capas - capa, n_capas)
        r_capa = r0 * factor
        for k in range(n_lados):
            ang = int(k * angulo) % 324
            vertices.append(Vector3_9(
                r_capa * cos9(ang),
                r_capa * sin9(ang),
                Fraction(capa) * dz,
            ))

    # ── Aristas ──
    aristas = []
    for capa in range(n_capas):
        for k in range(n_lados):
            aristas.append((
                capa * n_lados + k,
                capa * n_lados + (k + 1) % n_lados,
            ))
    for capa in range(n_capas - 1):
        for k in range(n_lados):
            aristas.append((
                capa * n_lados + k,
                (capa + 1) * n_lados + k,
            ))

    # ── Caras (trianguladas + tapas en fan) ──
    caras = _caras_laterales_prisma(n_lados, n_capas)
    caras += _caras_tapas_prisma(n_lados, n_capas)

    return Objeto9(
        nombre=f"piramide_{n_lados}x{n_capas}",
        vertices=vertices,
        aristas=aristas,
        caras=caras,
        color=COLORES_9["violeta"],
    )


def cono_canon(g, n_lados=None, n_capas=None, r0=None, r_final=None, dz=None):
    """
    Cono: base circular, radio decrece linealmente a r_final.
    Caras laterales trianguladas + solo tapa inferior.
    """
    g = _g(g)
    if n_lados is None:
        n_lados = _int_valor(g, "e₉", 9)
    if n_capas is None:
        n_capas = _int_valor(g, "T₉") * 27  # 1/3 * 27 = 9
    if r0 is None:
        r0 = _valor(g, "π₉")
    if r_final is None:
        r_final = Fraction(0)
    if dz is None:
        dz = _valor(g, "f₀") / _valor(g, "u₉")
    r0 = Fraction(r0)
    r_final = Fraction(r_final)
    dz = Fraction(dz)

    angulo = Fraction(324, n_lados)
    vertices = []
    for capa in range(n_capas):
        t = Fraction(capa, n_capas - 1) if n_capas > 1 else _CERO
        r_capa = r0 * (1 - t) + r_final * t
        for k in range(n_lados):
            ang = int(k * angulo) % 324
            vertices.append(Vector3_9(
                r_capa * cos9(ang),
                r_capa * sin9(ang),
                Fraction(capa) * dz,
            ))

    # ── Aristas ──
    aristas = []
    for capa in range(n_capas):
        for k in range(n_lados):
            aristas.append((
                capa * n_lados + k,
                capa * n_lados + (k + 1) % n_lados,
            ))
    for capa in range(n_capas - 1):
        for k in range(n_lados):
            aristas.append((
                capa * n_lados + k,
                (capa + 1) * n_lados + k,
            ))

    # ── Caras: laterales trianguladas + solo tapa inferior ──
    caras = _caras_laterales_prisma(n_lados, n_capas)
    caras += _caras_tapa_inferior(n_lados)

    return Objeto9(
        nombre=f"cono_{n_lados}x{n_capas}",
        vertices=vertices,
        aristas=aristas,
        caras=caras,
        color=COLORES_9["naranja"],
    )


def cubo_phi9(g, lado=None):
    """
    Cubo con arista = φ₉.

    Caso especial: aquí los quads SÍ son coplanares,
    así que se mantienen como quads (no hay triangulación ambigua).
    """
    g = _g(g)
    if lado is None:
        lado = _valor(g, "φ₉")
    lado = Fraction(lado)
    s = lado / 2

    vertices = [
        Vector3_9(-s, -s, -s),   # 0
        Vector3_9( s, -s, -s),   # 1
        Vector3_9( s,  s, -s),   # 2
        Vector3_9(-s,  s, -s),   # 3
        Vector3_9(-s, -s,  s),   # 4
        Vector3_9( s, -s,  s),   # 5
        Vector3_9( s,  s,  s),   # 6
        Vector3_9(-s,  s,  s),   # 7
    ]
    aristas = [
        (0, 1), (1, 2), (2, 3), (3, 0),   # base inferior
        (4, 5), (5, 6), (6, 7), (7, 4),   # base superior
        (0, 4), (1, 5), (2, 6), (3, 7),   # verticales
    ]
    # 6 caras del cubo (quads coplanares → OK sin triangular)
    caras = [
        (0, 1, 2, 3),   # inferior
        (4, 5, 6, 7),   # superior
        (0, 1, 5, 4),   # frontal
        (1, 2, 6, 5),   # derecha
        (2, 3, 7, 6),   # trasera
        (3, 0, 4, 7),   # izquierda
    ]
    return Objeto9(
        nombre=f"cubo_phi9({lado})",
        vertices=vertices,
        aristas=aristas,
        caras=caras,
        color=COLORES_9["verde"],
    )


def reticula_cromatica(g, n_capas=None, radio=None, dz=None):
    """
    Retícula cromática: 12 notas por capa, N capas.
    Caras laterales trianguladas + tapas en fan.
    """
    g = _g(g)
    if n_capas is None:
        n_capas = _int_valor(g, "e₉", 9)
    if radio is None:
        radio = _valor(g, "φ₉")
    if dz is None:
        dz = _valor(g, "T₉")  # 1/3
    radio = Fraction(radio)
    dz = Fraction(dz)

    n_notas = 12
    paso = Fraction(324, n_notas)  # 27
    vertices = []
    for capa in range(n_capas):
        for k in range(n_notas):
            ang = int(k * paso) % 324
            vertices.append(Vector3_9(
                radio * cos9(ang),
                radio * sin9(ang),
                Fraction(capa) * dz,
            ))

    aristas = []
    for capa in range(n_capas):
        for k in range(n_notas):
            aristas.append((
                capa * n_notas + k,
                capa * n_notas + (k + 1) % n_notas,
            ))
    for capa in range(n_capas - 1):
        for k in range(n_notas):
            aristas.append((
                capa * n_notas + k,
                (capa + 1) * n_notas + k,
            ))

    caras = _caras_laterales_prisma(n_notas, n_capas)
    caras += _caras_tapas_prisma(n_notas, n_capas)

    return Objeto9(
        nombre=f"reticula_cromatica_{n_capas}",
        vertices=vertices,
        aristas=aristas,
        caras=caras,
        color=COLORES_9["magenta"],
    )


def espiral_cromatica(g, n_vueltas=1, radio=None, dz=None):
    """
    Espiral cromática. Es una curva → sin caras.
    """
    g = _g(g)
    if radio is None:
        radio = _valor(g, "φ₉")
    if dz is None:
        dz = _valor(g, "T₉")
    radio = Fraction(radio)
    dz = Fraction(dz)

    phi = _valor(g, "φ₉")
    n_notas = 12
    paso = Fraction(324, n_notas)

    vertices = []
    r = radio
    for v in range(n_vueltas):
        for k in range(n_notas):
            ang = int(k * paso) % 324
            vertices.append(Vector3_9(
                r * cos9(ang),
                r * sin9(ang),
                Fraction(v * n_notas + k) * dz,
            ))
        r *= phi

    aristas = [(i, i + 1) for i in range(len(vertices) - 1)]
    return Objeto9(
        nombre=f"espiral_cromatica_{n_vueltas}v",
        vertices=vertices,
        aristas=aristas,
        caras=[],
        color=COLORES_9["amarillo"],
    )


def helice_phi9(g, n_pasos=9, radio=None, dz=None):
    """
    Hélice. Es una curva → sin caras.
    """
    g = _g(g)
    if radio is None:
        radio = _valor(g, "φ₉")
    if dz is None:
        dz = _valor(g, "T₉")
    radio = Fraction(radio)
    dz = Fraction(dz)

    phi = _valor(g, "φ₉")
    u9 = _int_valor(g, "u₉", 36)
    theta9 = _int_valor(g, "Θ₉", 324)

    vertices = []
    r = radio
    for k in range(n_pasos):
        ang = (k * u9) % theta9
        vertices.append(Vector3_9(
            r * cos9(ang),
            r * sin9(ang),
            Fraction(k) * dz,
        ))
        r *= phi

    aristas = [(i, i + 1) for i in range(n_pasos - 1)]
    return Objeto9(
        nombre=f"helice_phi9({n_pasos})",
        vertices=vertices,
        aristas=aristas,
        caras=[],
        color=COLORES_9["rosa"],
    )


# ============================================================
# API PÚBLICA
# ============================================================

_CONSTRUCTORES = {
    "espiral_canon":       espiral_canon,
    "prisma_9":            prisma_9,
    "piramide_9":          piramide_9,
    "cono_canon":          cono_canon,
    "cubo_phi9":           cubo_phi9,
    "reticula_cromatica":  reticula_cromatica,
    "espiral_cromatica":   espiral_cromatica,
    "helice_phi9":         helice_phi9,
}


def construir(g, familia, **kwargs):
    """
    Construye un Objeto9 consultando el grafo.
    """
    if familia not in _CONSTRUCTORES:
        raise ValueError(
            f"Familia desconocida: {familia}. "
            f"Válidas: {sorted(_CONSTRUCTORES.keys())}"
        )
    return _CONSTRUCTORES[familia](g, **kwargs)


def catalogo():
    """Devuelve el catálogo de familias disponibles."""
    return FAMILIAS


def escena_con_solidos(g, nombres_familias, **kwargs_por_familia):
    """
    Construye una Escena9 con varios sólidos.
    """
    escena = Escena9()
    for fam in nombres_familias:
        kw = kwargs_por_familia.get(fam, {})
        obj = construir(g, fam, **kw)
        escena.agregar(obj)
    return escena


__all__ = [
    "FAMILIAS",
    "construir",
    "catalogo",
    "escena_con_solidos",
    "espiral_canon",
    "prisma_9",
    "piramide_9",
    "cono_canon",
    "cubo_phi9",
    "reticula_cromatica",
    "espiral_cromatica",
    "helice_phi9",
]