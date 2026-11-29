# -*- coding: utf-8 -*-
"""
Teoremas de teoría de grafos del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_grafos.py
    - grafos.py

REGLA CRÍTICA:
    - PESO_DEFECTO = 1
    - N_COLORES_9 = 9
    - FACTOR_H9 = φ₉^(1/324)
"""
from fractions import Fraction

from base9.grafos import (
    PESO_DEFECTO, N_COLORES_9, FACTOR_H9,
    GrafoHelicoidal,
    bfs_helicoidal, dfs_helicoidal, camino_mas_corto,
    es_arbol, es_conexo_helicoidal, componentes_conexas,
    colorear_helicoidal, numero_cromatico_aproximado,
    dijkstra_helicoidal, floyd_warshall_helicoidal,
    prim_mst_helicoidal,
    grafo_ciclo_helicoidal, grafo_completo_helicoidal,
    grafo_espiral_helicoidal,
)
from base9.constantes import PHI9


CAT = "Grafos"


# ============================================================
# HELPERS
# ============================================================

def _peso_defecto():
    return Fraction(PESO_DEFECTO)


def _n_colores_9():
    return Fraction(N_COLORES_9)


def _factor_h9_es_valido():
    """
    Verifica que FACTOR_H9 es un valor positivo.

    FACTOR_H9 = φ₉^(1/324) puede ser Fraction o float
    según cómo Python evalúe Fraction ** Fraction.
    Solo verificamos que sea positivo.
    """
    try:
        es_positivo = FACTOR_H9 > 0
        return Fraction(int(es_positivo))
    except (TypeError, ValueError):
        return Fraction(0)


def _bfs_simple():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1)
    g.agregar_arista(1, 2)
    g.agregar_arista(2, 3)
    orden = bfs_helicoidal(g, 0)
    return Fraction(len(orden))


def _dfs_simple():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1)
    g.agregar_arista(1, 2)
    g.agregar_arista(2, 3)
    orden = dfs_helicoidal(g, 0)
    return Fraction(len(orden))


def _camino_corto():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1)
    g.agregar_arista(1, 2)
    g.agregar_arista(2, 3)
    camino = camino_mas_corto(g, 0, 3)
    return Fraction(len(camino))


def _es_arbol_ok():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1)
    g.agregar_arista(1, 2)
    return Fraction(int(es_arbol(g)))


def _es_conexo_ok():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1)
    g.agregar_arista(1, 2)
    return Fraction(int(es_conexo_helicoidal(g)))


def _componentes_conexas_3():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1)
    g.agregar_arista(2, 3)
    g.agregar_nodo(5)
    comps = componentes_conexas(g)
    return Fraction(len(comps))


def _colorear_c4():
    g = grafo_ciclo_helicoidal(4)  # C4
    colores = colorear_helicoidal(g)
    return Fraction(len(set(colores.values())))


def _num_cromatico_k3():
    g = grafo_completo_helicoidal(3)  # K3
    n = numero_cromatico_aproximado(g)
    return Fraction(n)


def _num_cromatico_k4():
    g = grafo_completo_helicoidal(4)  # K4
    n = numero_cromatico_aproximado(g)
    return Fraction(n)


def _dijkstra_3():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1, peso=1)
    g.agregar_arista(1, 2, peso=2)
    dist = dijkstra_helicoidal(g, 0)
    return Fraction(int(dist[2]))


def _dijkstra_alternativo_2():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1, peso=10)
    g.agregar_arista(0, 2, peso=1)
    g.agregar_arista(2, 1, peso=1)
    dist = dijkstra_helicoidal(g, 0)
    return Fraction(int(dist[1]))


def _floyd_warshall_3():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1, peso=1)
    g.agregar_arista(1, 2, peso=2)
    dist = floyd_warshall_helicoidal(g)
    return Fraction(int(dist[(0, 2)]))


def _prim_mst_2():
    g = GrafoHelicoidal()
    g.agregar_arista(0, 1, peso=1)
    g.agregar_arista(1, 2, peso=2)
    g.agregar_arista(0, 2, peso=10)
    mst = prim_mst_helicoidal(g)
    return Fraction(len(mst))


def _grafo_ciclo_5_grado():
    g = grafo_ciclo_helicoidal(5)
    grados = [g.grado(n) for n in g.nodos]
    return Fraction(max(grados))


def _grafo_completo_5_grado():
    g = grafo_completo_helicoidal(5)
    grados = [g.grado(n) for n in g.nodos]
    return Fraction(max(grados))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_GRAFOS = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "peso_defecto_1": {
        "nombre": "PESO_DEFECTO = 1",
        "categoria": CAT,
        "lhs": _peso_defecto,
        "rhs": lambda: Fraction(1),
        "pasos": ["Peso por defecto del canon"],
    },

    "n_colores_9_es_9": {
        "nombre": "N_COLORES_9 = 9 (NO 4)",
        "categoria": CAT,
        "lhs": _n_colores_9,
        "rhs": lambda: Fraction(9),
        "pasos": [
            "El canon usa 9 colores, no 4",
            "Coherente con V₉",
        ],
    },

    "factor_h9_es_valido": {
        "nombre": "FACTOR_H9 es positivo",
        "categoria": CAT,
        "lhs": _factor_h9_es_valido,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "FACTOR_H9 = φ₉^(1/324)",
            "Es un número positivo del canon",
            "Verificado sin usar float()",
        ],
    },

    # ============================================================
    # RECORRIDOS
    # ============================================================

    "bfs_visita_4": {
        "nombre": "BFS visita 4 nodos",
        "categoria": CAT,
        "lhs": _bfs_simple,
        "rhs": lambda: Fraction(4),
        "pasos": ["0 → 1 → 2 → 3 (4 nodos)"],
    },

    "dfs_visita_4": {
        "nombre": "DFS visita 4 nodos",
        "categoria": CAT,
        "lhs": _dfs_simple,
        "rhs": lambda: Fraction(4),
        "pasos": ["0 → 1 → 2 → 3 (4 nodos)"],
    },

    "camino_corto_longitud_4": {
        "nombre": "Camino 0→3 = 4 nodos",
        "categoria": CAT,
        "lhs": _camino_corto,
        "rhs": lambda: Fraction(4),
        "pasos": ["[0, 1, 2, 3] (4 nodos)"],
    },

    # ============================================================
    # ÁRBOLES
    # ============================================================

    "es_arbol_linea": {
        "nombre": "Línea 0-1-2 es árbol",
        "categoria": CAT,
        "lhs": _es_arbol_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["n=3, aristas=2, conexo → árbol"],
    },

    "es_conexo_linea": {
        "nombre": "Línea 0-1-2 es conexa",
        "categoria": CAT,
        "lhs": _es_conexo_ok,
        "rhs": lambda: Fraction(1),
        "pasos": ["Todos los nodos están conectados"],
    },

    "componentes_conexas_3": {
        "nombre": "Grafo con 3 componentes",
        "categoria": CAT,
        "lhs": _componentes_conexas_3,
        "rhs": lambda: Fraction(3),
        "pasos": [
            "{0,1}, {2,3}, {5} → 3 componentes",
        ],
    },

    # ============================================================
    # COLORACIÓN
    # ============================================================

    "colorear_c4_2_colores": {
        "nombre": "Ciclo C₄ usa 2 colores",
        "categoria": CAT,
        "lhs": _colorear_c4,
        "rhs": lambda: Fraction(2),
        "pasos": [
            "Ciclo par → 2 colores",
            "Coherente con teoría clásica",
        ],
    },

    "num_cromatico_k3": {
        "nombre": "K₃ requiere 3 colores",
        "categoria": CAT,
        "lhs": _num_cromatico_k3,
        "rhs": lambda: Fraction(3),
        "pasos": ["Completo K₃ → χ(K₃) = 3"],
    },

    "num_cromatico_k4": {
        "nombre": "K₄ requiere 4 colores",
        "categoria": CAT,
        "lhs": _num_cromatico_k4,
        "rhs": lambda: Fraction(4),
        "pasos": ["Completo K₄ → χ(K₄) = 4"],
    },

    # ============================================================
    # CAMINOS MÍNIMOS
    # ============================================================

    "dijkstra_lineal": {
        "nombre": "Dijkstra: 0→2 = 3",
        "categoria": CAT,
        "lhs": _dijkstra_3,
        "rhs": lambda: Fraction(3),
        "pasos": ["0 → 1 (1) → 2 (2) = 3"],
    },

    "dijkstra_alternativo": {
        "nombre": "Dijkstra elige 0→2→1 = 2",
        "categoria": CAT,
        "lhs": _dijkstra_alternativo_2,
        "rhs": lambda: Fraction(2),
        "pasos": [
            "0→1 directo = 10",
            "0→2→1 = 1+1 = 2",
            "Dijkstra elige 2",
        ],
    },

    "floyd_warshall_3": {
        "nombre": "Floyd-Warshall: d(0,2) = 3",
        "categoria": CAT,
        "lhs": _floyd_warshall_3,
        "rhs": lambda: Fraction(3),
        "pasos": ["Todos los pares calculados"],
    },

    "prim_mst_2_aristas": {
        "nombre": "MST tiene 2 aristas",
        "categoria": CAT,
        "lhs": _prim_mst_2,
        "rhs": lambda: Fraction(2),
        "pasos": [
            "Elige (0,1) y (1,2)",
            "NO elige (0,2) peso 10",
        ],
    },

    # ============================================================
    # GRAFOS ESPECÍFICOS
    # ============================================================

    "grafo_ciclo_c5_grado_2": {
        "nombre": "C₅ todos grado 2",
        "categoria": CAT,
        "lhs": _grafo_ciclo_5_grado,
        "rhs": lambda: Fraction(2),
        "pasos": ["Ciclo C₅ → cada nodo conecta a 2"],
    },

    "grafo_completo_k5_grado_4": {
        "nombre": "K₅ todos grado 4",
        "categoria": CAT,
        "lhs": _grafo_completo_5_grado,
        "rhs": lambda: Fraction(4),
        "pasos": ["Completo K₅ → cada nodo conecta a 4"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_colores_4": {
        "nombre": "N_COLORES_9 ≠ 4",
        "categoria": CAT,
        "lhs": _n_colores_9,
        "rhs": lambda: Fraction(4),
        "pasos": [
            "El canon usa 9 colores",
            "NO el teorema de los 4 colores euclidiano",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_GRAFOS", "CAT"]