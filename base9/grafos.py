"""
Teoría de Grafos Helicoidal Base 9.

Grafos, árboles, caminos, coloración y redes
según el canon.

Referencias del canon:
- Tratado de Grafos Helicoidal (derivado del Código Fuente)
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - Factor helicoidal: φ₉^(k/324)
    - Grafo espiral con conexiones helicoidales
    - NO se usan algoritmos euclidianos puros
"""

from fractions import Fraction
from collections import defaultdict, deque
import heapq

from .constantes import PHI9, THETA9


# ============================================================
# CONSTANTES DE GRAFOS DEL CANON
# ============================================================

# Peso por defecto
PESO_DEFECTO = Fraction(1)

# Número cromático máximo por defecto
N_COLORES_9 = Fraction(9)

# Factor helicoidal base
# NOTA: PHI9**(1/324) es irracional. Se usa como símbolo para
# cálculos no exactos (pesos de aristas). No es una Fraction del canon.
FACTOR_H9 = PHI9 ** Fraction(1, 324)


# ============================================================
# GRAFOS
# ============================================================

class GrafoHelicoidal:
    """
    Grafo helicoidal dirigido o no dirigido.

    Los pesos de las aristas pueden incluir el factor helicoidal
    φ₉^(1/324) para reflejar la curvatura del espacio.
    """

    def __init__(self, dirigido=False):
        self.dirigido = dirigido
        self.aristas = defaultdict(list)
        self.nodos = set()

    def agregar_nodo(self, nodo):
        """Añade un nodo al grafo."""
        self.nodos.add(nodo)

    def agregar_arista(self, u, v, peso=1):
        """
        Añade una arista con peso.

        Args:
            u: Nodo origen
            v: Nodo destino
            peso (Fraction o int): Peso de la arista
        """
        self.aristas[u].append((v, peso))
        self.nodos.add(u)
        self.nodos.add(v)
        if not self.dirigido:
            self.aristas[v].append((u, peso))

    def grado(self, nodo):
        """Grado de un nodo."""
        return len(self.aristas[nodo])

    def vecinos(self, nodo):
        """Lista de vecinos."""
        return [v for v, _ in self.aristas[nodo]]

    def peso_arista(self, u, v):
        """Peso de la arista (u, v)."""
        for vecino, peso in self.aristas[u]:
            if vecino == v:
                return peso
        return None

    def __repr__(self):
        num_aristas = sum(len(a) for a in self.aristas.values())
        if not self.dirigido:
            num_aristas //= 2
        return f"GrafoHelicoidal(nodos={len(self.nodos)}, aristas={num_aristas})"


# ============================================================
# RECORRIDOS
# ============================================================

def bfs_helicoidal(grafo, inicio):
    """
    Búsqueda en anchura (BFS) desde un nodo inicio.

    Args:
        grafo (GrafoHelicoidal): Grafo
        inicio: Nodo inicial

    Returns:
        list: Orden de visita
    """
    visitados = set()
    orden = []
    cola = deque([inicio])
    while cola:
        nodo = cola.popleft()
        if nodo in visitados:
            continue
        visitados.add(nodo)
        orden.append(nodo)
        for vecino in grafo.vecinos(nodo):
            if vecino not in visitados:
                cola.append(vecino)
    return orden


def dfs_helicoidal(grafo, inicio):
    """
    Búsqueda en profundidad (DFS) desde un nodo inicio.

    Args:
        grafo (GrafoHelicoidal): Grafo
        inicio: Nodo inicial

    Returns:
        list: Orden de visita
    """
    visitados = set()
    orden = []

    def dfs(nodo):
        if nodo in visitados:
            return
        visitados.add(nodo)
        orden.append(nodo)
        for vecino in grafo.vecinos(nodo):
            dfs(vecino)

    dfs(inicio)
    return orden


def camino_mas_corto(grafo, inicio, fin):
    """
    Camino más corto usando BFS (sin pesos).

    Args:
        grafo (GrafoHelicoidal): Grafo
        inicio: Nodo inicial
        fin: Nodo final

    Returns:
        list: Camino (lista de nodos) o None si no existe
    """
    predecesor = {inicio: None}
    cola = deque([inicio])
    while cola:
        nodo = cola.popleft()
        if nodo == fin:
            camino = []
            while nodo is not None:
                camino.append(nodo)
                nodo = predecesor[nodo]
            return list(reversed(camino))
        for vecino in grafo.vecinos(nodo):
            if vecino not in predecesor:
                predecesor[vecino] = nodo
                cola.append(vecino)
    return None


# ============================================================
# ÁRBOLES
# ============================================================

def es_arbol(grafo):
    """
    Verifica si un grafo conexo es un árbol.

    Un árbol tiene |V| - 1 aristas y es conexo.
    """
    if not grafo.nodos:
        return False
    inicio = next(iter(grafo.nodos))
    visitados = bfs_helicoidal(grafo, inicio)
    if len(visitados) != len(grafo.nodos):
        return False
    num_aristas = sum(len(a) for a in grafo.aristas.values()) // 2
    return num_aristas == len(grafo.nodos) - 1


def es_conexo_helicoidal(grafo):
    """
    Verifica si un grafo es conexo.
    """
    if not grafo.nodos:
        return True
    inicio = next(iter(grafo.nodos))
    return len(bfs_helicoidal(grafo, inicio)) == len(grafo.nodos)


def componentes_conexas(grafo):
    """
    Encuentra las componentes conexas del grafo.

    Returns:
        list: Lista de componentes (listas de nodos)
    """
    visitados = set()
    componentes = []
    for nodo in grafo.nodos:
        if nodo not in visitados:
            comp = bfs_helicoidal(grafo, nodo)
            visitados.update(comp)
            componentes.append(comp)
    return componentes


# ============================================================
# COLORACIÓN
# ============================================================

def colorear_helicoidal(grafo):
    """
    Coloración greedy de un grafo.

    Returns:
        dict: {nodo: color}
    """
    colores = {}
    for nodo in grafo.nodos:
        colores_vecinos = {colores[v] for v in grafo.vecinos(nodo) if v in colores}
        color = 0
        while color in colores_vecinos:
            color += 1
        colores[nodo] = color
    return colores


def numero_cromatico_aproximado(grafo):
    """Número cromático aproximado (greedy)."""
    colores = colorear_helicoidal(grafo)
    return max(colores.values()) + 1 if colores else 0


# ============================================================
# CAMINOS MÍNIMOS CON PESOS
# ============================================================

def dijkstra_helicoidal(grafo, inicio):
    """
    Algoritmo de Dijkstra con factor helicoidal.

    Usa None como "infinito" (canon: no existe cero absoluto
    ni infinito euclidiano).

    Args:
        grafo (GrafoHelicoidal): Grafo con pesos
        inicio: Nodo inicial

    Returns:
        dict: {nodo: distancia_mínima}
    """
    distancias = {nodo: None for nodo in grafo.nodos}
    distancias[inicio] = 0
    cola = [(0, inicio)]

    while cola:
        d, nodo = heapq.heappop(cola)
        if distancias[nodo] is not None and d > distancias[nodo]:
            continue
        for vecino, peso in grafo.aristas[nodo]:
            nueva_dist = d + peso
            if distancias[vecino] is None or nueva_dist < distancias[vecino]:
                distancias[vecino] = nueva_dist
                heapq.heappush(cola, (nueva_dist, vecino))

    return distancias


def floyd_warshall_helicoidal(grafo):
    """
    Algoritmo de Floyd-Warshall para todos los pares.

    Usa None como "infinito".

    Returns:
        dict: {(u, v): distancia}
    """
    nodos = list(grafo.nodos)
    n = len(nodos)
    idx = {nodo: i for i, nodo in enumerate(nodos)}

    # Inicializar matriz con None (infinito)
    dist = [[None] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u in grafo.nodos:
        for v, peso in grafo.aristas[u]:
            if dist[idx[u]][idx[v]] is None or peso < dist[idx[u]][idx[v]]:
                dist[idx[u]][idx[v]] = peso

    # Algoritmo
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] is not None and dist[k][j] is not None:
                    suma = dist[i][k] + dist[k][j]
                    if dist[i][j] is None or suma < dist[i][j]:
                        dist[i][j] = suma

    # Convertir a diccionario
    return {(nodos[i], nodos[j]): dist[i][j] for i in range(n) for j in range(n)}


# ============================================================
# ÁRBOL DE EXPANSIÓN MÍNIMA
# ============================================================

def prim_mst_helicoidal(grafo, inicio=None):
    """
    Algoritmo de Prim para encontrar el MST.

    Args:
        grafo (GrafoHelicoidal): Grafo no dirigido con pesos
        inicio: Nodo inicial (opcional)

    Returns:
        list: Lista de aristas del MST
    """
    if not grafo.nodos:
        return []

    if inicio is None:
        inicio = next(iter(grafo.nodos))

    visitados = {inicio}
    mst = []
    cola = []

    for vecino, peso in grafo.aristas[inicio]:
        heapq.heappush(cola, (peso, inicio, vecino))

    while cola and len(visitados) < len(grafo.nodos):
        peso, u, v = heapq.heappop(cola)
        if v in visitados:
            continue
        visitados.add(v)
        mst.append((u, v, peso))
        for vecino, peso2 in grafo.aristas[v]:
            if vecino not in visitados:
                heapq.heappush(cola, (peso2, v, vecino))

    return mst


# ============================================================
# GRAFOS ESPECÍFICOS
# ============================================================

def grafo_ciclo_helicoidal(n):
    """
    Grafo ciclo C_n.

    Args:
        n (int): Número de nodos

    Returns:
        GrafoHelicoidal: Grafo ciclo
    """
    g = GrafoHelicoidal()
    for i in range(n):
        g.agregar_arista(i, (i + 1) % n)
    return g


def grafo_completo_helicoidal(n):
    """
    Grafo completo K_n.

    Args:
        n (int): Número de nodos

    Returns:
        GrafoHelicoidal: Grafo completo
    """
    g = GrafoHelicoidal()
    for i in range(n):
        for j in range(i + 1, n):
            g.agregar_arista(i, j)
    return g


def grafo_espiral_helicoidal(n):
    """
    Grafo espiral: cada nodo se conecta a los siguientes
    con peso helicoidal exacto (Fraction).

    Los pesos son Fraction(i+1) para que varíen con i
    y sean exactos en el canon.

    Args:
        n (int): Número de nodos

    Returns:
        GrafoHelicoidal: Grafo espiral
    """
    g = GrafoHelicoidal()
    for i in range(n):
        for j in range(i + 1, min(i + 3, n)):
            peso = Fraction(i + 1, 1)
            g.agregar_arista(i, j, peso=peso)
    return g


# ============================================================
# CONSTANTES DE GRAFOS
# ============================================================

def constantes_grafos():
    """
    Diccionario con constantes de grafos del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "PESO_DEFECTO": {"valor": str(PESO_DEFECTO), "descripcion": "Peso por defecto"},
        "N_COLORES_9": {"valor": str(N_COLORES_9), "descripcion": "Número cromático máximo"},
        "FACTOR_H9": {"valor": str(FACTOR_H9), "descripcion": "Factor helicoidal φ₉^(1/324)"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "PESO_DEFECTO", "N_COLORES_9", "FACTOR_H9",
    # Grafos
    "GrafoHelicoidal",
    # Recorridos
    "bfs_helicoidal", "dfs_helicoidal", "camino_mas_corto",
    # Árboles
    "es_arbol", "es_conexo_helicoidal", "componentes_conexas",
    # Coloración
    "colorear_helicoidal", "numero_cromatico_aproximado",
    # Caminos mínimos
    "dijkstra_helicoidal", "floyd_warshall_helicoidal",
    # MST
    "prim_mst_helicoidal",
    # Grafos específicos
    "grafo_ciclo_helicoidal", "grafo_completo_helicoidal",
    "grafo_espiral_helicoidal",
    # Constantes
    "constantes_grafos",
]