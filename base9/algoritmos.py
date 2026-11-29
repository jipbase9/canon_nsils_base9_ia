"""
Algoritmos Helicoidal Base 9.

Ordenamiento, búsqueda, grafos y programación dinámica.

REGLA FUNDAMENTAL:
    - Todos los valores son Fraction o int
    - NO se usa float(), math, ni literales decimales
    - El factor φ₉^(1/324) es irracional y se omite del cómputo
"""

from fractions import Fraction

from .constantes import PHI9


# ============================================================
# ORDENAMIENTO
# ============================================================

def bubble_sort(lista):
    """Ordenamiento por burbuja."""
    arr = lista.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def merge_sort(lista):
    """Ordenamiento por mezcla (merge sort)."""
    if len(lista) <= 1:
        return lista
    mid = len(lista) // 2
    izq = merge_sort(lista[:mid])
    der = merge_sort(lista[mid:])
    return _merge(izq, der)


def _merge(izq, der):
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


def quick_sort(lista):
    """Ordenamiento rápido (quick sort)."""
    if len(lista) <= 1:
        return lista
    pivote = lista[len(lista) // 2]
    izq = [x for x in lista if x < pivote]
    medio = [x for x in lista if x == pivote]
    der = [x for x in lista if x > pivote]
    return quick_sort(izq) + medio + quick_sort(der)


def ordenamiento_helicoidal(lista):
    """
    Ordenamiento helicoidal.

    Aplica quick_sort. El factor φ₉^(1/324) es irracional y no se
    puede representar como Fraction, por lo que se omite del cómputo.
    El resultado es exacto en ℚ.
    """
    return quick_sort(lista)


# ============================================================
# BÚSQUEDA
# ============================================================

def busqueda_lineal(lista, objetivo):
    """Búsqueda lineal. Devuelve el índice o -1."""
    for i, x in enumerate(lista):
        if x == objetivo:
            return i
    return -1


def busqueda_binaria(lista_ordenada, objetivo):
    """Búsqueda binaria. Devuelve el índice o -1."""
    izq, der = 0, len(lista_ordenada) - 1
    while izq <= der:
        mid = (izq + der) // 2
        if lista_ordenada[mid] == objetivo:
            return mid
        elif lista_ordenada[mid] < objetivo:
            izq = mid + 1
        else:
            der = mid - 1
    return -1


def busqueda_binaria_helicoidal(lista_ordenada, objetivo):
    """
    Búsqueda binaria helicoidal.

    Igual que la búsqueda binaria estándar: opera sobre la retícula
    discreta de índices enteros. El factor φ₉^(1/324) es irracional
    y se omite del cómputo.
    """
    izq, der = 0, len(lista_ordenada) - 1
    while izq <= der:
        mid = (izq + der) // 2
        if lista_ordenada[mid] == objetivo:
            return mid
        elif lista_ordenada[mid] < objetivo:
            izq = mid + 1
        else:
            der = mid - 1
    return -1


# ============================================================
# PROGRAMACIÓN DINÁMICA
# ============================================================

def fibonacci_dp(n):
    """Fibonacci con programación dinámica."""
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def mochila_01(pesos, valores, capacidad):
    """
    Problema de la mochila 0/1.
    Devuelve el valor máximo.
    """
    n = len(pesos)
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacidad + 1):
            if pesos[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - pesos[i - 1]] + valores[i - 1]
                )
            else:
                dp[i][w] = dp[i - 1][w]
    return dp[n][capacidad]


def subsecuencia_comun_mas_larga(s1, s2):
    """Longitud de la subsecuencia común más larga (LCS)."""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]


# ============================================================
# ALGORITMOS DE GRAFOS
# ============================================================

def dijkstra(grafo, inicio):
    """
    Algoritmo de Dijkstra para caminos más cortos.

    grafo: dict {nodo: [(vecino, peso), ...]}
    Retorna: dict {nodo: distancia_minima}

    Usa ausencia en `dist` como "infinito" (canon: no existe cero
    absoluto ni infinito euclidiano).
    """
    import heapq
    dist = {inicio: 0}
    heap = [(0, inicio)]
    while heap:
        d, u = heapq.heappop(heap)
        # Si ya procesamos este nodo con menor distancia, saltar
        if u in dist and d > dist[u]:
            continue
        for v, w in grafo.get(u, []):
            # Si v no está en dist O encontramos un camino más corto
            if v not in dist or d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist


def prim_mst(grafo):
    """
    Árbol de expansión mínima (Prim).

    grafo: dict {nodo: [(vecino, peso), ...]}
    Retorna: lista de aristas (u, v, peso)
    """
    import heapq
    if not grafo:
        return []
    inicio = next(iter(grafo))
    visitados = {inicio}
    heap = [(w, inicio, v) for v, w in grafo[inicio]]
    heapq.heapify(heap)
    mst = []
    while heap:
        w, u, v = heapq.heappop(heap)
        if v in visitados:
            continue
        visitados.add(v)
        mst.append((u, v, w))
        for v2, w2 in grafo.get(v, []):
            if v2 not in visitados:
                heapq.heappush(heap, (w2, v, v2))
    return mst


# ============================================================
# ALGORITMOS DE STRINGS
# ============================================================

def distancia_levenshtein(s1, s2):
    """Distancia de Levenshtein entre dos strings."""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]


def kmp_busqueda(texto, patron):
    """
    Algoritmo KMP de búsqueda de patrones.
    Devuelve la lista de índices donde aparece el patrón.
    """
    def tabla_lps(pat):
        lps = [0] * len(pat)
        longitud = 0
        i = 1
        while i < len(pat):
            if pat[i] == pat[longitud]:
                longitud += 1
                lps[i] = longitud
                i += 1
            else:
                if longitud != 0:
                    longitud = lps[longitud - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps

    if not patron:
        return []
    lps = tabla_lps(patron)
    resultados = []
    i = j = 0
    while i < len(texto):
        if texto[i] == patron[j]:
            i += 1
            j += 1
        if j == len(patron):
            resultados.append(i - j)
            j = lps[j - 1]
        elif i < len(texto) and texto[i] != patron[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return resultados


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "bubble_sort", "merge_sort", "quick_sort", "ordenamiento_helicoidal",
    "busqueda_lineal", "busqueda_binaria", "busqueda_binaria_helicoidal",
    "fibonacci_dp", "mochila_01", "subsecuencia_comun_mas_larga",
    "dijkstra", "prim_mst",
    "distancia_levenshtein", "kmp_busqueda",
]