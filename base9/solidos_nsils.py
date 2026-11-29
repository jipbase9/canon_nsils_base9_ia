# -*- coding: utf-8 -*-
"""
Sólidos NSils — 3D nativos con estructura trinitaria.

REGLA FUNDAMENTAL:
    - Retícula TRIGONOMÉTRICA: 9 vértices por capa.
      Ángulos: 0°, 36°, 72°, ..., 288° (múltiplos de u₉ = 36°).
      Estos son los ÚNICOS ángulos donde cos₉/sin₉ están definidos
      en la tabla canónica del Tratado de Trigonometría Helicoidal.
    - Núcleo: Fraction puro. CERO float, math, numpy.
    - La conversión a float vive FUERA (capa de render).
    - Las caras son TRIÁNGULOS explícitos (no quads ambiguos).

¿POR QUÉ 9 Y NO 12?
    La retícula cromática (12 × 27° = 324°) requiere floats para
    su render porque cos₉(27°) no está en la tabla del canon.
    La retícula trigonométrica (9 × 36° = 324°) sí tiene todos
    sus valores en la tabla, así que el núcleo permanece Fraction.

ESTRUCTURA TRINITARIA:
    - 9 capas (una por cada nota u₉).
    - Agrupadas de 3 en 3: el radio crece por φ₉ cada 3 capas.
    - Frecuencias: 40.5 · 2^m Hz (MI del canon).
    - Aspect: 16:9 = φ₉.
"""
from fractions import Fraction

from .vectores import Vector3_9
from .constantes import PHI9, U9, THETA9, F0
from .trigonometria import sin9, cos9


# ============================================================
# CONSTANTES NSils
# ============================================================

VERTICES_POR_CAPA = 9         # retícula trigonométrica
N_CAPAS_NSILS = 9             # 9 capas trinitarias
TOTAL_VERTICES = VERTICES_POR_CAPA * N_CAPAS_NSILS   # 81
F0_HZ = Fraction(81, 2)       # 40.5 Hz

# Salto angular canónico entre vértices de una capa
PASO_ANGULAR = U9             # 36°

# Agrupación trinitaria: el radio crece cada 3 capas
CAPAS_POR_GRUPO = 3
GRUPOS = N_CAPAS_NSILS // CAPAS_POR_GRUPO   # 3 grupos


# ============================================================
# HELPERS PRIVADOS
# ============================================================

def _validar_capa(capa):
    if not (0 <= capa < N_CAPAS_NSILS):
        raise ValueError(
            f"capa debe estar en [0, {N_CAPAS_NSILS-1}], recibido {capa}"
        )


def _validar_indice(k):
    if not (0 <= k < VERTICES_POR_CAPA):
        raise ValueError(
            f"índice k debe estar en [0, {VERTICES_POR_CAPA-1}], recibido {k}"
        )


def _angulo_vertice(k):
    """Ángulo canónico del vértice k de una capa (múltiplo de 36°)."""
    return (k * PASO_ANGULAR) % int(THETA9)


def _radio_capa(capa, r0):
    """
    Radio de la capa según agrupación trinitaria.

    El radio crece por φ₉ cada CAPAS_POR_GRUPO capas:
        capas 0,1,2 → r0
        capas 3,4,5 → r0 · φ₉
        capas 6,7,8 → r0 · φ₉²
    """
    grupo = capa // CAPAS_POR_GRUPO
    return Fraction(r0) * (PHI9 ** grupo)


def _capa_de_grupo(grupo, r0, dz):
    """
    Genera los VERTICES_POR_CAPA vértices de una capa perteneciente
    a un grupo trinitario dado.
    """
    capa = grupo * CAPAS_POR_GRUPO
    r_capa = _radio_capa(capa, r0)
    z_capa = Fraction(capa) * Fraction(dz)
    return [
        Vector3_9(
            r_capa * cos9(_angulo_vertice(k)),
            r_capa * sin9(_angulo_vertice(k)),
            z_capa,
        )
        for k in range(VERTICES_POR_CAPA)
    ]


def _caras_laterales(n_lados, n_capas):
    """
    Caras laterales como TRIÁNGULOS explícitos.

    Cada quad (capa c, lado k) se descompone en 2 triángulos:
        (a, b, c) y (a, c, d)
    donde a,b en capa c y c,d en capa c+1.
    """
    caras = []
    for capa in range(n_capas - 1):
        for k in range(n_lados):
            k_next = (k + 1) % n_lados
            a = capa * n_lados + k
            b = capa * n_lados + k_next
            c = (capa + 1) * n_lados + k_next
            d = (capa + 1) * n_lados + k
            caras.append((a, b, c))
            caras.append((a, c, d))
    return caras


def _caras_tapas(n_lados, n_capas):
    """
    Tapas inferior y superior trianguladas en fan desde el vértice 0.
    """
    caras = []
    # Tapa inferior
    for k in range(1, n_lados - 1):
        caras.append((0, k, k + 1))
    # Tapa superior
    base_sup = (n_capas - 1) * n_lados
    for k in range(1, n_lados - 1):
        caras.append((base_sup, base_sup + k, base_sup + k + 1))
    return caras


# ============================================================
# CATÁLOGO NSils
# ============================================================
#
# Cada familia aplica un "modulador radial" sobre el radio base
# de la retícula trigonométrica. La geometría SÍ cambia según
# el nombre del sólido.

def _modulador_plano(r, capa, k):
    """Sin modulación: cilindro de base trigonométrica."""
    return r


def _modulador_tetra(r, capa, k):
    """Cuatro picos laterales (evoca tetraedro)."""
    return r * (Fraction(1) + Fraction(k % 3, 6))


def _modulador_cubo(r, capa, k):
    """Cuadrantes planos (evoca cubo)."""
    return r * (Fraction(5, 4) if k % 2 == 0 else Fraction(3, 4))


def _modulador_octa(r, capa, k):
    """Alternancia extrema arriba/abajo (evoca octaedro)."""
    return r * (Fraction(4, 3) if capa % 2 == 0 else Fraction(2, 3))


def _modulador_dodeca(r, capa, k):
    """Modulación φ₉ por lados (evoca dodecaedro)."""
    factor = PHI9 if k % 2 == 0 else Fraction(1) / PHI9
    return r * factor


def _modulador_icosa(r, capa, k):
    """Modulación doble φ₉ por capas y lados (evoca icosaedro)."""
    factor_k = PHI9 if k % 3 == 0 else Fraction(1)
    factor_capa = PHI9 if capa % 3 == 1 else Fraction(1)
    return r * factor_k * factor_capa


SOLIDOS_NSILS = {
    "nsils_plano": {
        "nombre": "NSils plano (9×9)",
        "descripcion": (
            "Cilindro trigonométrico puro: 9 vértices por capa, "
            "radio crece por φ₉ cada 3 capas."
        ),
        "modulador": _modulador_plano,
        "categoria": "cilindrico",
        "frecuencia_base": F0_HZ,
        "nota_base": "MI oct 1",
        "color_rgb9": (0, 8, 8),
    },
    "nsils_tetra": {
        "nombre": "NSils tetraédrico",
        "descripcion": "Modulación ternaria por lado (3 picos).",
        "modulador": _modulador_tetra,
        "categoria": "poliedrico",
        "frecuencia_base": F0_HZ,
        "nota_base": "MI oct 1",
        "color_rgb9": (8, 0, 0),
    },
    "nsils_cubo": {
        "nombre": "NSils cúbico",
        "descripcion": "Alternancia radial por paridad de lado.",
        "modulador": _modulador_cubo,
        "categoria": "poliedrico",
        "frecuencia_base": F0_HZ * 2,
        "nota_base": "MI oct 2",
        "color_rgb9": (8, 4, 0),
    },
    "nsils_octa": {
        "nombre": "NSils octaédrico",
        "descripcion": "Alternancia radial por paridad de capa.",
        "modulador": _modulador_octa,
        "categoria": "poliedrico",
        "frecuencia_base": F0_HZ * 4,
        "nota_base": "MI oct 3",
        "color_rgb9": (8, 8, 0),
    },
    "nsils_dodeca": {
        "nombre": "NSils dodecaédrico",
        "descripcion": "Modulación φ₉ alternada por lado.",
        "modulador": _modulador_dodeca,
        "categoria": "poliedrico",
        "frecuencia_base": F0_HZ * 8,
        "nota_base": "MI oct 4",
        "color_rgb9": (0, 8, 0),
    },
    "nsils_icosa": {
        "nombre": "NSils icosaédrico",
        "descripcion": "Modulación doble φ₉ por lado y capa.",
        "modulador": _modulador_icosa,
        "categoria": "poliedrico",
        "frecuencia_base": F0_HZ * 16,
        "nota_base": "MI oct 5",
        "color_rgb9": (0, 8, 8),
    },
}


# ============================================================
# API PÚBLICA
# ============================================================

def listar_solidos():
    """Nombres de todos los sólidos NSils."""
    return list(SOLIDOS_NSILS.keys())


def obtener_solido(nombre):
    """Info de un sólido NSils (dict del catálogo)."""
    if nombre not in SOLIDOS_NSILS:
        raise ValueError(
            f"Sólido NSils desconocido: {nombre}. "
            f"Válidos: {listar_solidos()}"
        )
    return SOLIDOS_NSILS[nombre]


def indices_capa(capa):
    """Índices globales de los vértices de una capa."""
    _validar_capa(capa)
    inicio = capa * VERTICES_POR_CAPA
    return list(range(inicio, inicio + VERTICES_POR_CAPA))


def indice_vertice(capa, k):
    """Índice global del vértice k de la capa `capa`."""
    _validar_capa(capa)
    _validar_indice(k)
    return capa * VERTICES_POR_CAPA + k


def generar_vertices_nsils(nombre, r0=100, dz=None):
    """
    Genera los VERTICES_POR_CAPA · N_CAPAS_NSILS = 81 vértices
    del sólido NSils indicado.

    Args:
        nombre (str): clave en SOLIDOS_NSILS.
        r0 (int | Fraction): radio base (por defecto 100).
        dz (Fraction | None): paso vertical.
                              Default = F0_HZ = 40.5 (constante del canon).

    Returns:
        list[Vector3_9]: 81 vértices en Fraction puro.

    Raises:
        ValueError si el nombre no existe.
    """
    info = obtener_solido(nombre)
    modulador = info["modulador"]

    if dz is None:
        dz = F0_HZ
    dz = Fraction(dz)
    r0 = Fraction(r0)

    vertices = []
    for capa in range(N_CAPAS_NSILS):
        r_capa = _radio_capa(capa, r0)
        z_capa = Fraction(capa) * dz

        for k in range(VERTICES_POR_CAPA):
            r_mod = modulador(r_capa, capa, k)
            ang = _angulo_vertice(k)
            vertices.append(Vector3_9(
                r_mod * cos9(ang),
                r_mod * sin9(ang),
                z_capa,
            ))

    return vertices


def generar_aristas_nsils(nombre=None):
    """
    Aristas del sólido NSils:
        - Horizontales: 9 por capa × 9 capas = 81
        - Verticales:   9 por salto × 8 saltos = 72
        Total: 153 aristas.

    El nombre no cambia la topología (todos los NSils comparten
    la misma retícula de 9×9). Sí cambia la geometría de los vértices.
    """
    if nombre is not None:
        obtener_solido(nombre)   # valida

    aristas = []

    # Horizontales (una por lado, cerrando el anillo)
    for capa in range(N_CAPAS_NSILS):
        for k in range(VERTICES_POR_CAPA):
            a = indice_vertice(capa, k)
            b = indice_vertice(capa, (k + 1) % VERTICES_POR_CAPA)
            aristas.append((a, b))

    # Verticales (mismo lado, capa c → c+1)
    for capa in range(N_CAPAS_NSILS - 1):
        for k in range(VERTICES_POR_CAPA):
            a = indice_vertice(capa, k)
            b = indice_vertice(capa + 1, k)
            aristas.append((a, b))

    return aristas


def generar_caras_nsils(nombre=None):
    """
    Caras TRIANGULADAS del sólido NSils.

    - Laterales: 9 lados × 8 saltos × 2 triángulos = 144
    - Tapa inferior: 7 triángulos (fan desde v0)
    - Tapa superior: 7 triángulos (fan desde v_{72})
    Total: 158 triángulos.

    El nombre no cambia la topología.
    """
    if nombre is not None:
        obtener_solido(nombre)   # valida

    caras = []
    caras += _caras_laterales(VERTICES_POR_CAPA, N_CAPAS_NSILS)
    caras += _caras_tapas(VERTICES_POR_CAPA, N_CAPAS_NSILS)
    return caras


def resumen_nsils(nombre):
    """
    Devuelve un dict con los conteos canónicos del sólido.
    Útil para verificación.
    """
    info = obtener_solido(nombre)
    return {
        "nombre": info["nombre"],
        "descripcion": info["descripcion"],
        "categoria": info["categoria"],
        "vertices_por_capa": VERTICES_POR_CAPA,
        "n_capas": N_CAPAS_NSILS,
        "total_vertices": TOTAL_VERTICES,
        "total_aristas": len(generar_aristas_nsils(nombre)),
        "total_caras": len(generar_caras_nsils(nombre)),
        "frecuencia_base": str(info["frecuencia_base"]),
        "nota_base": info["nota_base"],
        "color_rgb9": info["color_rgb9"],
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "VERTICES_POR_CAPA",
    "N_CAPAS_NSILS",
    "TOTAL_VERTICES",
    "F0_HZ",
    "PASO_ANGULAR",
    "CAPAS_POR_GRUPO",
    "GRUPOS",
    # Catálogo
    "SOLIDOS_NSILS",
    "listar_solidos",
    "obtener_solido",
    # Índices
    "indices_capa",
    "indice_vertice",
    # Generadores
    "generar_vertices_nsils",
    "generar_aristas_nsils",
    "generar_caras_nsils",
    # Resumen
    "resumen_nsils",
]