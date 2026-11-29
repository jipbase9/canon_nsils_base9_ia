# -*- coding: utf-8 -*-
"""
verificar_grafo.py — Auditoría del grafo canónico Base 9.

El canon Base 9 es un SISTEMA DE PASO DISCRETO:
    - Retícula angular finita: R_θ = {0, 36, 72, 108, 144, 180, 216, 252, 288, 324}
    - Sin interpolación entre ángulos.
    - Sin floats, sin math, sin numpy en los valores trigonométricos.
    - Identidad pitagórica DEPENDE DEL ÁNGULO (Aritmética),
      no es constante (Álgebra).

Verifica:
  1. Que la retícula angular sea EXACTAMENTE R_θ (ni más ni menos).
  2. Que no haya ángulos fuera de R_θ (ej. 162°, 243°).
  3. Que los valores coincidan con base9.trigonometria (fuente de verdad).
  4. Que el átomo estructural "sin₉²+cos₉²" valga 80/81 (sección Álgebra).
  5. Que todos los valores trigonométricos sean Fraction (no float).
  6. Que no haya contradicciones reales en el grafo.

Uso:
    python verificar_grafo.py [ruta_json]

Exit code:
    0 si todas las comprobaciones pasan.
    1 si hay algún fallo.
"""
import sys
from fractions import Fraction

from base9.grafo import GrafoCanon
from base9.grafo.consultas import contradicciones
from base9.trigonometria import (
    _TABLA_SIN9, _TABLA_COS9, _TABLA_TAN9,
    sin9, cos9, tan9,
)


# Retícula angular canónica del sistema de paso discreto
RETICULA_ANGULAR = frozenset({0, 36, 72, 108, 144, 180, 216, 252, 288, 324})


def _angulo_de(nombre):
    """Extrae el ángulo de 'sin₉(36)' → 36. Devuelve None si no aplica."""
    if "(" not in nombre or ")" not in nombre:
        return None
    try:
        return int(nombre.split("(")[1].split(")")[0])
    except (ValueError, IndexError):
        return None


def verificar(g):
    fallos = []

    # ------------------------------------------------------------
    # 1. Retícula angular EXACTA (paso discreto)
    # ------------------------------------------------------------
    angulos_en_grafo = set()
    for nombre in g.nodos:
        if nombre.startswith(("sin₉", "cos₉", "tan₉")):
            ang = _angulo_de(nombre)
            if ang is not None:
                angulos_en_grafo.add(ang)

    # 1a. Ángulos fuera de la retícula
    for ang in angulos_en_grafo - RETICULA_ANGULAR:
        fallos.append(
            f"[PASO DISCRETO] ángulo {ang}° fuera de la retícula "
            f"R_θ = {sorted(RETICULA_ANGULAR)}"
        )

    # 1b. Ángulos de la retícula que faltan (solo si hay trigonométricos)
    faltantes = RETICULA_ANGULAR - angulos_en_grafo
    if angulos_en_grafo and faltantes:
        fallos.append(
            f"[PASO DISCRETO] faltan ángulos de la retícula: {sorted(faltantes)}"
        )

    # ------------------------------------------------------------
    # 2. Valores contra la tabla del motor (sección Aritmética)
    # ------------------------------------------------------------
    for ang in RETICULA_ANGULAR:
        for prefijo, tabla, fn in (
            ("sin₉", _TABLA_SIN9, sin9),
            ("cos₉", _TABLA_COS9, cos9),
            ("tan₉", _TABLA_TAN9, tan9),
        ):
            nombre = f"{prefijo}({ang})"
            esperado_motor = fn(ang)
            esperado_tabla = tabla[ang]
            if esperado_motor != esperado_tabla:
                fallos.append(
                    f"[MOTOR-INCONSISTENTE] {nombre}: "
                    f"función={esperado_motor}, tabla={esperado_tabla}"
                )
            real = g.valor_de(nombre)
            if real != esperado_motor:
                fallos.append(
                    f"[VALOR] {nombre}: esperado {esperado_motor}, hallado {real}"
                )

    # ------------------------------------------------------------
    # 3. Identidad Álgebra (átomo estructural)
    # ------------------------------------------------------------
    s2c2 = g.valor_de("sin₉²+cos₉²")
    if s2c2 != Fraction(80, 81):
        fallos.append(
            f"[ÁLGEBRA] sin₉²+cos₉² = {s2c2} ≠ 80/81"
        )

    # ------------------------------------------------------------
    # 4. Todos los valores trigonométricos son Fraction (no float)
    # ------------------------------------------------------------
    for nombre in g.nodos:
        if nombre.startswith(("sin₉", "cos₉", "tan₉")):
            v = g.valor_de(nombre)
            if v is not None and not isinstance(v, Fraction):
                fallos.append(
                    f"[PASO DISCRETO] {nombre} = {v} no es Fraction "
                    f"(tipo: {type(v).__name__})"
                )

    # ------------------------------------------------------------
    # 5. Contradicciones reales
    #    (claves: 'valor_canonico', 'valor_arista', 'enunciado'
    #     para valores_inconsistentes; 'expresion', 'expresion_previa',
    #     'valor_previo', 'valor_nuevo' para aristas_inconsistentes)
    # ------------------------------------------------------------
    probs = contradicciones(g)
    for p in probs["valores_inconsistentes"]:
        fallos.append(
            f"[CONTRADICCIÓN] {p['nombre']}: "
            f"canónico={p['valor_canonico']}, arista={p['valor_arista']} "
            f"({p['enunciado']})"
        )
    for p in probs["aristas_inconsistentes"]:
        fallos.append(
            f"[CONTRADICCIÓN-ARISTA] {p['expresion']}: "
            f"{p['valor_previo']} ≠ {p['valor_nuevo']} "
            f"(previa: {p['expresion_previa']})"
        )

    return fallos


def main(ruta_json="conjeturas_base9.json"):
    g = GrafoCanon()
    g.cargar_json(ruta_json)
    g.reporte()

    print("\n" + "=" * 64)
    print(" AUDITORÍA DEL GRAFO — SISTEMA DE PASO DISCRETO")
    print("=" * 64)
    print(f" Retícula angular: {sorted(RETICULA_ANGULAR)}")
    print()

    fallos = verificar(g)
    if not fallos:
        print("  ✅ Todos los chequeos pasan.")
        print("     Grafo coherente con el sistema de paso discreto.")
        return 0
    print(f"  ❌ {len(fallos)} fallo(s):")
    for f in fallos:
        print(f"    - {f}")
    return 1


if __name__ == "__main__":
    ruta = sys.argv[1] if len(sys.argv) > 1 else "conjeturas_base9.json"
    sys.exit(main(ruta))