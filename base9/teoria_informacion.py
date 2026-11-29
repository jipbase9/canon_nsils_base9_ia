"""
Teoria de la Informacion Helicoidal Base 9.
Entropia, codigos, compresion y canales.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con teoria de la informacion.
    Requiere math para logaritmos (log2, log) porque la entropia
    de Shannon se mide en BITS por definicion (base 2).

    El canon interno (constante PHI9) sigue siendo del sistema Base 9.
    Solo las OPERACIONES LOGARITMICAS usan math porque log2/log10 son
    inherentes a la definicion de bit.

    Misma logica que machine_learning.py, computacion_cuantica.py,
    estadistica.py.

REGLA FUNDAMENTAL:
    - phi_9 = 16/9
    - Entropia de Shannon usa log2 (bits) - definicion estandar
    - Entropia helicoidal usa log9 (unidades base 9)
"""

import math  # EXCEPCION CANON: log2/log son definicion de bit
from collections import Counter

from .constantes import PHI9


# ============================================================
# ENTROPIA
# ============================================================

def entropia_shannon(probabilidades):
    """Entropia de Shannon H = -Sum p_i * log2(p_i)."""
    H = 0
    for p in probabilidades:
        if p > 0:
            H -= p * math.log2(p)  # EXCEPCION CANON: log2 = bit
    return H


def entropia_helicoidal(probabilidades):
    """Entropia helicoidal H_9 = -Sum p_i * log9(p_i)."""
    H = 0
    for p in probabilidades:
        if p > 0:
            H -= p * (math.log(p) / math.log(9))  # EXCEPCION CANON: log9
    return H


def entropia_datos(datos):
    """Entropia empirica de un conjunto de datos."""
    n = len(datos)
    if n == 0:
        raise ValueError("datos no puede estar vacio")
    conteo = Counter(datos)
    probs = [c / n for c in conteo.values()]
    return entropia_shannon(probs)


# ============================================================
# INFORMACION MUTUA
# ============================================================

def informacion_mutua(p_xy):
    """
    Informacion mutua I(X; Y) = Sum p(x,y) * log(p(x,y) / (p(x)*p(y))).
    """
    p_x = {}
    p_y = {}
    for (x, y), p in p_xy.items():
        p_x[x] = p_x.get(x, 0) + p
        p_y[y] = p_y.get(y, 0) + p

    I = 0
    for (x, y), p in p_xy.items():
        if p > 0:
            I += p * math.log2(p / (p_x[x] * p_y[y]))  # EXCEPCION CANON
    return I


# ============================================================
# CODIGOS
# ============================================================

def codigo_huffman(frecuencias):
    """Codigo de Huffman: devuelve {simbolo: codigo binario}."""
    import heapq

    if not frecuencias:
        return {}

    if len(frecuencias) == 1:
        simbolo = next(iter(frecuencias))
        return {simbolo: "0"}

    contador = 0
    heap = []
    for simbolo, freq in frecuencias.items():
        heapq.heappush(heap, (freq, contador, simbolo))
        contador += 1

    while len(heap) > 1:
        freq1, _, nodo1 = heapq.heappop(heap)
        freq2, _, nodo2 = heapq.heappop(heap)
        nuevo_nodo = (nodo1, nodo2)
        heapq.heappush(heap, (freq1 + freq2, contador, nuevo_nodo))
        contador += 1

    _, _, arbol = heap[0]
    codigos = {}

    def recorrer(nodo, prefijo):
        if isinstance(nodo, str):
            codigos[nodo] = prefijo if prefijo else "0"
        else:
            izq, der = nodo
            recorrer(izq, prefijo + "0")
            recorrer(der, prefijo + "1")

    recorrer(arbol, "")
    return codigos


def longitud_media_codigo(frecuencias, codigos):
    """Longitud media de un codigo: L = Sum p_i * l_i."""
    total = sum(frecuencias.values())
    if total == 0:
        raise ValueError("La suma de frecuencias no puede ser cero")
    return sum((f / total) * len(codigos.get(s, "")) for s, f in frecuencias.items())


# ============================================================
# CANALES
# ============================================================

def capacidad_canal_shannon(B, SNR):
    """Capacidad de canal de Shannon: C = B * log2(1 + SNR)."""
    return B * math.log2(1 + SNR)  # EXCEPCION CANON


def capacidad_canal_helicoidal(B, SNR):
    """Capacidad de canal helicoidal: C_9 = B * log9(1 + SNR)."""
    return B * (math.log(1 + SNR) / math.log(9))  # EXCEPCION CANON


# ============================================================
# COMPRESION
# ============================================================

def razon_compresion(tamaño_original, tamaño_comprimido):
    """Razon de compresion: R = tamaño_original / tamaño_comprimido."""
    if tamaño_comprimido == 0:
        raise ValueError("tamaño_comprimido no puede ser cero")
    return tamaño_original / tamaño_comprimido


def redundancia(entropia, longitud_media):
    """Redundancia: R = longitud_media - entropia."""
    return longitud_media - entropia


# ============================================================
# DIVERGENCIA
# ============================================================

def divergencia_kl(p, q):
    """Divergencia de Kullback-Leibler: D(P || Q) = Sum p_i * log(p_i / q_i)."""
    D = 0
    for pi, qi in zip(p, q):
        if pi > 0 and qi > 0:
            D += pi * math.log2(pi / qi)  # EXCEPCION CANON
    return D


def entropia_cruzada(p, q):
    """Entropia cruzada: H(P, Q) = -Sum p_i * log(q_i)."""
    H = 0
    for pi, qi in zip(p, q):
        if pi > 0 and qi > 0:
            H -= pi * math.log2(qi)  # EXCEPCION CANON
    return H


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "entropia_shannon", "entropia_helicoidal", "entropia_datos",
    "informacion_mutua",
    "codigo_huffman", "longitud_media_codigo",
    "capacidad_canal_shannon", "capacidad_canal_helicoidal",
    "razon_compresion", "redundancia",
    "divergencia_kl", "entropia_cruzada",
]