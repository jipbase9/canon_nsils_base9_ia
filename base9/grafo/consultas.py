# -*- coding: utf-8 -*-
"""
Consultas de alto nivel al grafo canónico.
"""
from fractions import Fraction
from collections import deque


# ============================================================
# CONSULTAS SOBRE NODOS
# ============================================================

def nodos_por_categoria(grafo, categoria):
    return [n for n in grafo.nodos.values() if n.categoria == categoria]


def nodos_enteros(grafo):
    return [n for n in grafo.nodos.values() if n.es_entero]


def nodos_potencia_de_9(grafo):
    return [n for n in grafo.nodos.values() if n.es_potencia_de_9]


def nodos_trigonometricos(grafo):
    return [
        n for n in grafo.nodos.values()
        if n.nombre.startswith(("sin₉", "cos₉", "tan₉"))
    ]


def nodos_por_frecuencia(grafo, minimo=1):
    return [n for n in grafo.nodos.values() if n.frecuencia >= minimo]


def top_nodos_por_frecuencia(grafo, top=20):
    ordenados = sorted(
        grafo.nodos.values(),
        key=lambda n: -n.frecuencia,
    )
    return ordenados[:top]


# ============================================================
# EQUIVALENCIAS
# ============================================================

def equivalencias(grafo, valor, excluir=None):
    nombres = grafo.que_vale(valor)
    if excluir:
        return nombres - set(excluir)
    return nombres


def equivalencias_multiples(grafo, min_repeticiones=2):
    resultado = {}
    for valor, nombres in grafo._por_valor.items():
        if len(nombres) >= min_repeticiones:
            resultado[valor] = sorted(nombres)
    return resultado


def clases_de_equivalencia(grafo):
    clases = []
    for valor, nombres in grafo._por_valor.items():
        if len(nombres) >= 2:
            clases.append(frozenset(nombres))
    return clases


# ============================================================
# CAMINOS ENTRE NODOS
# ============================================================

def camino_entre_nodos(grafo, origen, destino, max_profundidad=4):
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
    nodo = grafo.nodos.get(nombre)
    if nodo is None:
        return set()
    return set(nodo.aristas)


def subgrafo_alrededor(grafo, nombre, radio=1):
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
    Detecta inconsistencias REALES en el grafo.

    Casos legítimos:
        1. Un nodo tiene un valor canónico fijado, y alguna arista lo
           contradice de forma UNÍVOCA (p.ej. "φ₉ = 5" cuando φ₉ = 16/9).
           Se exige operacion == "=" para asegurarse de que la arista
           es una asignación directa y no una ecuación con operandos.

        2. Dos aristas con la MISMA operación, mismo LHS y mismo RHS,
           pero distinto valor.

    NO son contradicciones:
        - Que un nodo aparezca en muchas aristas con valores distintos
          (cada arista tiene su propio valor de ecuación).
        - Que "a + b" y "a - b" tengan valores distintos
          (son operaciones diferentes).
        - Que "a / b" y "a + b" tengan valores distintos
          (el / de la fracción ya no se confunde con operación).
    """
    problemas = {
        "valores_inconsistentes": [],
        "aristas_inconsistentes": [],
    }

    # ------------------------------------------------------------
    # 1. Nodos con valor canónico contradicho por aristas unívocas
    #    de la forma "nodo = constante".
    # ------------------------------------------------------------
    for arista in grafo.aristas:
        # ← CORREGIDO: exigir operacion == "=" para no confundir
        # "φ₉ = 5" con "φ₉ + algo = 5".
        if (len(arista.lhs_nombres) == 1
                and not arista.rhs_nombres
                and arista.operacion == "="):
            nombre = arista.lhs_nombres[0]
            nodo = grafo.nodos.get(nombre)
            if nodo is not None and nodo.valor is not None:
                if nodo.valor != arista.valor:
                    problemas["valores_inconsistentes"].append({
                        "nombre": nombre,
                        "valor_canonico": str(nodo.valor),
                        "valor_arista": str(arista.valor),
                        "enunciado": arista.enunciado,
                    })

    # ------------------------------------------------------------
    # 2. Aristas con MISMA operación, mismo LHS y mismo RHS,
    #    pero distinto valor.
    # ------------------------------------------------------------
    expresiones = {}
    for arista in grafo.aristas:
        clave = (
            arista.operacion,
            tuple(arista.lhs_nombres),
            tuple(arista.rhs_nombres),
        )
        if clave in expresiones:
            previa = expresiones[clave]
            if previa.valor != arista.valor:
                problemas["aristas_inconsistentes"].append({
                    "expresion": arista.enunciado,
                    "expresion_previa": previa.enunciado,
                    "valor_previo": str(previa.valor),
                    "valor_nuevo": str(arista.valor),
                })
        else:
            expresiones[clave] = arista

    return problemas


# ============================================================
# BÚSQUEDA
# ============================================================

def buscar_por_prefijo(grafo, prefijo):
    return [n for n in grafo.nodos.values() if n.nombre.startswith(prefijo)]


def buscar_por_contiene(grafo, subcadena):
    return [n for n in grafo.nodos.values() if subcadena in n.nombre]


def buscar_por_expresion(grafo, subcadena_enunciado):
    return [a for a in grafo.aristas if subcadena_enunciado in a.enunciado]


def aristas_con_valor(grafo, valor):
    v = Fraction(valor)
    return [a for a in grafo.aristas if a.valor == v]


# ============================================================
# GRUPOS POR OPERACIÓN
# ============================================================

def aristas_por_operacion(grafo, operacion):
    return [a for a in grafo.aristas if a.operacion == operacion]


def operaciones_disponibles(grafo):
    return set(a.operacion for a in grafo.aristas)


def categorias_disponibles(grafo):
    return set(a.categoria for a in grafo.aristas)


# ============================================================
# CONSULTAS SEMÁNTICAS DEL CANON
# ============================================================

def relaciones_entre(grafo, nombre_a, nombre_b):
    resultado = []
    for a in grafo.aristas:
        if a.toca(nombre_a) and a.toca(nombre_b):
            resultado.append(a)
    return resultado


def aristas_que_producen(grafo, valor):
    v = Fraction(valor)
    return [a for a in grafo.aristas if a.valor == v]


def resumen_canon(grafo):
    """
    Devuelve un dict con el resumen de TODOS los átomos canónicos
    conocidos por el grafo.

    Trigonométricos: retícula de 36° (sistema de paso discreto).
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
        # Trigonométricos (sin₉) — retícula de 36°
        "sin₉(0)", "sin₉(36)", "sin₉(72)", "sin₉(108)",
        "sin₉(144)", "sin₉(180)", "sin₉(216)", "sin₉(252)",
        "sin₉(288)", "sin₉(324)",
        # Trigonométricos (cos₉) — retícula de 36°
        "cos₉(0)", "cos₉(36)", "cos₉(72)", "cos₉(108)",
        "cos₉(144)", "cos₉(180)", "cos₉(216)", "cos₉(252)",
        "cos₉(288)", "cos₉(324)",
        # Trigonométricos (tan₉) — retícula de 36°
        "tan₉(0)", "tan₉(36)", "tan₉(72)", "tan₉(108)",
        "tan₉(144)", "tan₉(180)", "tan₉(216)", "tan₉(252)",
        "tan₉(288)", "tan₉(324)",
        # Compuestos (átomo estructural de la sección Álgebra)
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
    "nodos_por_categoria", "nodos_enteros", "nodos_potencia_de_9",
    "nodos_trigonometricos", "nodos_por_frecuencia",
    "top_nodos_por_frecuencia",
    "equivalencias", "equivalencias_multiples", "clases_de_equivalencia",
    "camino_entre_nodos", "vecinos_de", "subgrafo_alrededor",
    "contradicciones",
    "buscar_por_prefijo", "buscar_por_contiene", "buscar_por_expresion",
    "aristas_con_valor",
    "aristas_por_operacion", "operaciones_disponibles", "categorias_disponibles",
    "relaciones_entre", "aristas_que_producen", "resumen_canon",
]