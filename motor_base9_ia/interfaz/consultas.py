# -*- coding: utf-8 -*-
"""
Consultas de alto nivel al grafo canónico.

API pública para:
    - Buscar nodos por valor, nombre, categoría.
    - Detectar equivalencias (φ₉ ≡ ψ₉ · algo).
    - Encontrar el "camino mínimo" entre dos nodos.
    - Filtrar nodos por tipo (enteros, potencias de 9, trigonométricos).
    - Reportar contradicciones (mismo nombre, distinto valor).
    - Consultas semánticas del canon (relaciones, productores, resumen).

Todas las operaciones son sobre Fraction puro.
"""
from fractions import Fraction
from collections import deque


# ============================================================
# CONSULTAS SOBRE NODOS
# ============================================================

def nodos_por_categoria(grafo, categoria):
    """Devuelve todos los nodos de una categoría."""
    return [n for n in grafo.nodos.values() if n.categoria == categoria]


def nodos_enteros(grafo):
    """Todos los nodos cuyo valor es entero."""
    return [n for n in grafo.nodos.values() if n.es_entero]


def nodos_potencia_de_9(grafo):
    """Todos los nodos cuyo valor es 9^k."""
    return [n for n in grafo.nodos.values() if n.es_potencia_de_9]


def nodos_trigonometricos(grafo):
    """Nodos con sin₉, cos₉, tan₉."""
    return [
        n for n in grafo.nodos.values()
        if n.nombre.startswith(("sin₉", "cos₉", "tan₉"))
    ]


def nodos_por_frecuencia(grafo, minimo=1):
    """Nodos que aparecen en al menos `minimo` aristas."""
    return [n for n in grafo.nodos.values() if n.frecuencia >= minimo]


def top_nodos_por_frecuencia(grafo, top=20):
    """Los `top` nodos más frecuentes."""
    ordenados = sorted(
        grafo.nodos.values(),
        key=lambda n: -n.frecuencia,
    )
    return ordenados[:top]


# ============================================================
# EQUIVALENCIAS
# ============================================================

def equivalencias(grafo, valor, excluir=None):
    """
    Devuelve los nombres que valen lo mismo (equivalencias directas).

    Args:
        valor (Fraction | int): valor a buscar
        excluir (set | None): nombres a excluir del resultado

    Returns:
        set[str]: nombres equivalentes (excepto `excluir`)
    """
    nombres = grafo.que_vale(valor)
    if excluir:
        return nombres - set(excluir)
    return nombres


def equivalencias_multiples(grafo, min_repeticiones=2):
    """
    Devuelve un dict {valor: {nombres}} solo de valores que
    tienen al menos `min_repeticiones` nombres distintos.

    Útil para descubrir sinónimos (e₉ ≡ c₉ ≡ V₉).
    """
    resultado = {}
    for valor, nombres in grafo._por_valor.items():
        if len(nombres) >= min_repeticiones:
            resultado[valor] = sorted(nombres)
    return resultado


def clases_de_equivalencia(grafo):
    """
    Devuelve las clases de equivalencia del grafo.

    Cada clase es un frozenset de nombres que tienen el mismo valor.
    """
    clases = []
    for valor, nombres in grafo._por_valor.items():
        if len(nombres) >= 2:
            clases.append(frozenset(nombres))
    return clases


# ============================================================
# CAMINOS ENTRE NODOS
# ============================================================

def camino_entre_nodos(grafo, origen, destino, max_profundidad=4):
    """
    BFS sobre el grafo de nodos (aristas = co-aparición).

    Devuelve una lista de nombres que conecta `origen` con `destino`,
    o None si no hay camino dentro de la profundidad.

    Args:
        grafo (GrafoCanon)
        origen (str): nombre de nodo
        destino (str): nombre de nodo
        max_profundidad (int): límite de saltos

    Returns:
        list[str] | None
    """
    if origen not in grafo.nodos or destino not in grafo.nodos:
        return None
    if origen == destino:
        return [origen]

    visitados = {origen}
    cola = deque([(origen, [origen])])

    while cola:
        actual, camino = cola.popleft()
        if len(camino) > max_profundidad:
            continue

        nodo = grafo.nodos[actual]
        for vecino in nodo.aristas:
            if vecino in visitados:
                continue
            nuevo_camino = camino + [vecino]
            if vecino == destino:
                return nuevo_camino
            visitados.add(vecino)
            cola.append((vecino, nuevo_camino))

    return None


def vecinos_de(grafo, nombre):
    """Devuelve los nombres directamente conectados a `nombre`."""
    nodo = grafo.nodos.get(nombre)
    if nodo is None:
        return set()
    return set(nodo.aristas)


def subgrafo_alrededor(grafo, nombre, radio=1):
    """
    Devuelve todos los nodos a distancia ≤ `radio` de `nombre`.
    """
    if nombre not in grafo.nodos:
        return set()

    visitados = {nombre}
    frontera = {nombre}

    for _ in range(radio):
        nueva_frontera = set()
        for n in frontera:
            nodo = grafo.nodos.get(n)
            if nodo is None:
                continue
            for vecino in nodo.aristas:
                if vecino not in visitados:
                    visitados.add(vecino)
                    nueva_frontera.add(vecino)
        frontera = nueva_frontera

    return visitados


# ============================================================
# DETECCIÓN DE CONTRADICCIONES
# ============================================================

def contradicciones(grafo):
    """
    Detecta inconsistencias en el grafo.

    Casos:
        1. Un nombre tiene dos valores distintos asignados.
        2. Una arista con la misma estructura pero distinto valor.

    Returns:
        dict con listas de problemas.
    """
    problemas = {
        "valores_inconsistentes": [],
        "aristas_inconsistentes": [],
    }

    # 1. Nombres con valores inconsistentes
    valores_por_nombre = {}
    for arista in grafo.aristas:
        for nombre in arista.todos_los_nombres:
            valores_por_nombre.setdefault(nombre, set()).add(arista.valor)

    for nombre, valores in valores_por_nombre.items():
        if len(valores) > 1:
            problemas["valores_inconsistentes"].append({
                "nombre": nombre,
                "valores": sorted(str(v) for v in valores),
            })

    # 2. Misma expresión con valores distintos
    expresiones = {}
    for arista in grafo.aristas:
        clave = (tuple(arista.lhs_nombres), tuple(arista.rhs_nombres))
        if clave in expresiones:
            if expresiones[clave] != arista.valor:
                problemas["aristas_inconsistentes"].append({
                    "expresion": arista.enunciado,
                    "valor_previo": str(expresiones[clave]),
                    "valor_nuevo": str(arista.valor),
                })
        else:
            expresiones[clave] = arista.valor

    return problemas


# ============================================================
# BÚSQUEDA
# ============================================================

def buscar_por_prefijo(grafo, prefijo):
    """Nodos cuyo nombre empieza por `prefijo`."""
    return [n for n in grafo.nodos.values() if n.nombre.startswith(prefijo)]


def buscar_por_contiene(grafo, subcadena):
    """Nodos cuyo nombre contiene `subcadena`."""
    return [n for n in grafo.nodos.values() if subcadena in n.nombre]


def buscar_por_expresion(grafo, subcadena_enunciado):
    """Aristas cuyo enunciado contiene `subcadena_enunciado`."""
    return [a for a in grafo.aristas if subcadena_enunciado in a.enunciado]


def aristas_con_valor(grafo, valor):
    """Todas las aristas cuyo valor es `valor`."""
    v = Fraction(valor)
    return [a for a in grafo.aristas if a.valor == v]


# ============================================================
# GRUPOS POR OPERACIÓN
# ============================================================

def aristas_por_operacion(grafo, operacion):
    """Aristas filtradas por tipo de operación."""
    return [a for a in grafo.aristas if a.operacion == operacion]


def operaciones_disponibles(grafo):
    """Set de operaciones presentes en el grafo."""
    return set(a.operacion for a in grafo.aristas)


def categorias_disponibles(grafo):
    """Set de categorías presentes en el grafo."""
    return set(a.categoria for a in grafo.aristas)


# ============================================================
# CONSULTAS SEMÁNTICAS DEL CANON
# ============================================================

def relaciones_entre(grafo, nombre_a, nombre_b):
    """
    Todas las aristas que conectan simultáneamente a `nombre_a` y `nombre_b`.
    """
    resultado = []
    for a in grafo.aristas:
        if a.toca(nombre_a) and a.toca(nombre_b):
            resultado.append(a)
    return resultado


def aristas_que_producen(grafo, valor):
    """
    Aristas cuyo valor (el resultado de la ecuación) es `valor`.
    Distinto de aristas_de() que filtra por nombre.
    """
    v = Fraction(valor)
    return [a for a in grafo.aristas if a.valor == v]


def resumen_canon(grafo):
    """
    Devuelve un dict con el resumen de TODOS los átomos canónicos
    conocidos por el grafo.

    Fuente de los valores:
        - Constantes del Código Fuente (φ₉, ψ₉, δ₉, π₉, T₉, e₉, ...)
        - Trigonométricos de la tabla de "Valores Notables"
          (Tratado de Trigonometría Helicoidal Base 9 v2.0, p.7)
    """
    atomos = [
        # Álgebra
        "φ₉", "ψ₉", "δ₉", "π₉", "T₉", "e₉", "N₀₉",
        # Geométricos
        "Θ₉", "u₉",
        # Físicos
        "f₀", "c_s,9", "c₉", "ℏ₉", "H₉", "T_CMB,₉", "H₀,₉",
        # Lógica
        "V₉",
        # Trigonométricos (sin₉)
        "sin₉(0)", "sin₉(36)", "sin₉(72)", "sin₉(108)",
        "sin₉(144)", "sin₉(162)", "sin₉(180)", "sin₉(216)",
        "sin₉(243)", "sin₉(288)", "sin₉(324)",
        # Trigonométricos (cos₉)
        "cos₉(0)", "cos₉(36)", "cos₉(72)", "cos₉(108)",
        "cos₉(144)", "cos₉(162)", "cos₉(180)", "cos₉(216)",
        "cos₉(243)", "cos₉(288)", "cos₉(324)",
        # Trigonométricos (tan₉) — solamente los 3 del Tratado
        "tan₉(0)", "tan₉(36)", "tan₉(72)",
        # Compuestos
        "sin₉²+cos₉²",
    ]
    resumen = {}
    for nombre in atomos:
        nodo = grafo.obtener(nombre)
        if nodo is not None:
            resumen[nombre] = {
                "valor": str(nodo.valor) if nodo.valor is not None else None,
                "frecuencia": nodo.frecuencia,
                "grado": nodo.grado,
            }
    return resumen


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Nodos
    "nodos_por_categoria", "nodos_enteros", "nodos_potencia_de_9",
    "nodos_trigonometricos", "nodos_por_frecuencia",
    "top_nodos_por_frecuencia",
    # Equivalencias
    "equivalencias", "equivalencias_multiples", "clases_de_equivalencia",
    # Caminos
    "camino_entre_nodos", "vecinos_de", "subgrafo_alrededor",
    # Contradicciones
    "contradicciones",
    # Búsqueda
    "buscar_por_prefijo", "buscar_por_contiene", "buscar_por_expresion",
    "aristas_con_valor",
    # Grupos
    "aristas_por_operacion", "operaciones_disponibles", "categorias_disponibles",
    # Semánticas del canon
    "relaciones_entre", "aristas_que_producen", "resumen_canon",
]