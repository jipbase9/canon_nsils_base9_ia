# -*- coding: utf-8 -*-
"""Verificación de sincronización axiomas ↔ grafo."""
from motor_base9_ia.conocimiento.axiomas import AXIOMAS, listar_por_categoria
from base9.grafo import GrafoCanon

# --- Contar axiomas por categoría ---
print("=== CONTEO POR CATEGORÍA ===")
print(f"Total:     {len(AXIOMAS)}")
for cat in ["algebraica", "fisica", "geometrica", "trigonometrica",
            "logica", "cosmologica", "cuantica"]:
    n = len(listar_por_categoria(cat))
    if n > 0:
        print(f"{cat:15s}: {n}")

# --- Comparar con el grafo ---
print()
print("=== COHERENCIA CON EL GRAFO ===")
g = GrafoCanon()
g.cargar_json("conjeturas_base9.json")

a_motor = set(AXIOMAS.keys())
a_grafo = set(g.nodos.keys())

print(f"Motor: {len(a_motor)}, Grafo: {len(a_grafo)}")
print()
print(f"Solo en motor: {sorted(a_motor - a_grafo)}")
print(f"Solo en grafo: {sorted(a_grafo - a_motor)}")
print()

# --- Verificar valores coincidentes ---
discrepancias = []
for nombre in a_motor & a_grafo:
    v_motor = AXIOMAS[nombre]["valor"]
    v_grafo = g.valor_de(nombre)
    if v_motor != v_grafo:
        discrepancias.append((nombre, v_motor, v_grafo))

if discrepancias:
    print(f"⚠️  Discrepancias de VALOR: {len(discrepancias)}")
    for nombre, vm, vg in discrepancias:
        print(f"  {nombre:20s} motor={vm} grafo={vg}")
else:
    print("✅ Todos los valores coinciden.")