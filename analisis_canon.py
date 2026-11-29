# -*- coding: utf-8 -*-
"""
Análisis del Grafo de Conocimiento del Canon Base 9 (Versión Final).
Traduce símbolos (φ₉, π₉, etc.) a sus valores numéricos antes de extraer.
"""
import json
import sys
import os
import re
from fractions import Fraction
from collections import Counter, deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from base9.grafos import GrafoHelicoidal
except ImportError as e:
    print(f"❌ Error de importación: {e}")
    sys.exit(1)

RUTA_JSON = "conjeturas_base9.json"

# Diccionario de símbolos del canon
SIMBOLOS = {
    "φ₉": "16/9",
    "π₉": "256/81",
    "T₉": "1/3",
    "e₉": "9",
    "Θ₉": "324",
    "u₉": "36",
    "ψ₉": "3/16",
    "δ₉": "229/144",
    "N₀₉": "9/10",
    "f₀": "81/2",
    "c₉": "9",
    "V₉": "9",
    "H₀,₉": "1/9",
    "T_CMB,₉": "9/4",
    "ℏ₉": "81/16",
    "c_s,9": "342",
    "¬₉(0)": "8",
}

def cargar_conjeturas(ruta):
    if not os.path.exists(ruta):
        print(f"❌ No se encontró: {ruta}")
        sys.exit(1)
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)

def limpiar_texto(texto):
    """Elimina los argumentos de las funciones trigonométricas."""
    patron_trig = r'(sin₉|cos₉|tan₉)\([^)]*\)'
    return re.sub(patron_trig, r'\1()', texto)

def traducir_simbolos(texto):
    """Reemplaza los símbolos del canon por sus valores numéricos."""
    for simbolo, valor in SIMBOLOS.items():
        texto = texto.replace(simbolo, f" {valor} ")
    return texto

def extraer_valores_de_texto(texto):
    """Extrae fracciones o enteros del texto del enunciado."""
    # 1. Limpiar trigonometría
    texto_limpio = limpiar_texto(texto)
    # 2. Traducir símbolos a números
    texto_traducido = traducir_simbolos(texto_limpio)
    
    # 3. Buscar números
    patron = r'\b(\d+/\d+|\d+)\b'
    coincidencias = re.findall(patron, texto_traducido)
    
    valores = set()
    for match in coincidencias:
        try:
            valores.add(str(Fraction(match)))
        except:
            pass
    return valores

def analizar_red(conjeturas):
    print("=" * 70)
    print(" ANÁLISIS DE RED DEL CANON BASE 9 (Traducción de Símbolos)")
    print("=" * 70)
    
    print(f"\n📊 Total de conjeturas: {len(conjeturas)}")

    # 1. Extraer valores únicos
    valores_unicos = set()
    for c in conjeturas:
        enunciado = c.get('Enunciado', '')
        valores_unicos.update(extraer_valores_de_texto(enunciado))

    print(f"🔢 Valores únicos extraídos: {len(valores_unicos)}")

    # 2. Construir grafo
    g = GrafoHelicoidal()
    for val in valores_unicos:
        g.agregar_nodo(val)

    conexiones = 0
    for c in conjeturas:
        enunciado = c.get('Enunciado', '')
        vals = list(extraer_valores_de_texto(enunciado))
        
        if len(vals) >= 2:
            for i in range(len(vals)):
                for j in range(i + 1, len(vals)):
                    if vals[i] != vals[j] and vals[i] in g.nodos and vals[j] in g.nodos:
                        g.agregar_arista(vals[i], vals[j], peso=1)
                        conexiones += 1

    print(f"🕸️  Grafo construido con {len(g.nodos)} nodos y {conexiones} aristas.")

    # 3. Componentes Conexas
    print("\n--- Componentes Conexas ---")
    visitados = set()
    componentes = []
    
    for nodo in g.nodos:
        if nodo not in visitados:
            comp = []
            cola = deque([nodo])
            visitados.add(nodo)
            
            while cola:
                actual = cola.popleft()
                comp.append(actual)
                for vecino in g.vecinos(actual):
                    if vecino not in visitados:
                        visitados.add(vecino)
                        cola.append(vecino)
            componentes.append(comp)

    componentes_reales = [c for c in componentes if len(c) > 1]
    componentes_reales.sort(key=len, reverse=True)

    print(f"🧩 Componentes conexas: {len(componentes_reales)}")
    if componentes_reales:
        print(f"🔗 Bloque más grande: {len(componentes_reales[0])} valores.")
        for i, comp in enumerate(componentes_reales[:3], 1):
            print(f"  - Bloque {i}: {len(comp)} valores.")
            ejemplos = sorted(comp, key=lambda x: -g.grado(x))[:5]
            print(f"    Nodos centrales: {', '.join(ejemplos)}")

    # 4. Caminos Más Cortos
    print("\n--- Caminos Más Cortos ---")
    
    def encontrar_camino(origen, destino):
        if origen not in g.nodos or destino not in g.nodos:
            return f"⚠️ Alguno de los valores ({origen}, {destino}) no está en el grafo."
            
        predecesor = {origen: None}
        cola = deque([origen])
        
        while cola:
            actual = cola.popleft()
            if actual == destino:
                camino = []
                while actual is not None:
                    camino.append(actual)
                    actual = predecesor[actual]
                return " -> ".join(reversed(camino))
                
            for vecino in g.vecinos(actual):
                if vecino not in predecesor:
                    predecesor[vecino] = actual
                    cola.append(vecino)
        return "❌ No se encontró camino."

    phi = "16/9"
    pi = "256/81"
    t9 = "1/3"
    uno = "1"

    print(f"\n  φ₉ ({phi}) -> π₉ ({pi}):")
    print(f"  {encontrar_camino(phi, pi)}")
    
    print(f"\n  T₉ ({t9}) -> 1:")
    print(f"  {encontrar_camino(t9, uno)}")

    # 5. Top Grados
    print("\n--- Top 10 Nodos Centrales ---")
    grados = {nodo: g.grado(nodo) for nodo in g.nodos if g.grado(nodo) > 0}
    top_nodos = sorted(grados.items(), key=lambda x: x[1], reverse=True)[:10]
    for i, (nodo, grado) in enumerate(top_nodos, 1):
        print(f"  {i:2}. Valor: {nodo:15} | Conexiones: {grado}")

    # 6. Consistencia
    print("\n--- Verificación de Consistencia ---")
    fallos = [c for c in conjeturas if c.get('Error') != '0' or c.get('Estado') != 'verificada']
    if fallos:
        print(f"⚠️  {len(fallos)} conjeturas con errores.")
    else:
        print("✅ ¡Todas las conjeturas están verificadas con error = 0!")

    print("\n" + "=" * 70)

if __name__ == "__main__":
    conjeturas = cargar_conjeturas(RUTA_JSON)
    analizar_red(conjeturas)