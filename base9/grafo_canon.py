# -*- coding: utf-8 -*-
"""
CLI del grafo canónico Base 9.

Carga `conjeturas_base9.json` y ofrece un menú interactivo
para explorar el grafo de conocimiento.

Uso:
    python grafo_canon.py                    # menú interactivo
    python grafo_canon.py --reporte          # solo reporte
    python grafo_canon.py --valor 9          # ¿qué vale 9?
    python grafo_canon.py --enteros          # nodos enteros
    python grafo_canon.py --equivalencias    # clases de equivalencia
    python grafo_canon.py --contradicciones  # chequeo de consistencia
    python grafo_canon.py --top 20           # top 20 nodos más frecuentes
    python grafo_canon.py --buscar φ          # buscar por prefijo
    python grafo_canon.py --camino e₉ φ₉      # camino entre dos nodos
"""
import argparse
import sys
from pathlib import Path

from base9.grafo import GrafoCanon
from base9.grafo import consultas


RUTA_JSON_DEFECTO = "conjeturas_base9.json"


# ============================================================
# CARGA
# ============================================================

def cargar_grafo(ruta_json):
    """Carga el grafo y avisa si hay errores."""
    ruta = Path(ruta_json)
    if not ruta.exists():
        print(f"❌ No existe: {ruta}")
        print(f"   Asegúrate de que el archivo esté en la raíz del proyecto.")
        sys.exit(1)

    print(f"📂 Cargando {ruta} ...")
    g = GrafoCanon()
    g.cargar_json(ruta)
    print(f"✅ Grafo cargado.\n")
    return g


# ============================================================
# COMANDOS
# ============================================================

def cmd_reporte(g, args):
    """Reporte general del grafo."""
    g.reporte(verbose=True)


def cmd_valor(g, args):
    """¿Qué vale X?"""
    from fractions import Fraction

    try:
        valor = Fraction(args.valor)
    except (ValueError, ZeroDivisionError):
        print(f"❌ Valor inválido: {args.valor}")
        return

    nombres = g.que_vale(valor)
    if not nombres:
        print(f"ℹ️  Ningún nodo tiene valor {valor}")
        return

    print(f"💡 Nodos con valor {valor}: {len(nombres)}")
    print()
    for nombre in sorted(nombres):
        nodo = g.nodos[nombre]
        print(f"  • {nombre:20} (frecuencia={nodo.frecuencia}, "
              f"categoría={nodo.categoria})")


def cmd_enteros(g, args):
    """Nodos con valor entero."""
    nodos = consultas.nodos_enteros(g)
    print(f"🔢 {len(nodos)} nodos enteros:")
    print()
    # Ordenar por valor
    for nodo in sorted(nodos, key=lambda n: (n.valor, n.nombre)):
        print(f"  {str(nodo.valor):10} ← {nodo.nombre}")


def cmd_equivalencias(g, args):
    """Clases de equivalencia."""
    clases = consultas.equivalencias_multiples(g, min_repeticiones=2)
    print(f"🔗 {len(clases)} clases de equivalencia:\n")

    # Ordenar por cantidad de nombres
    ordenadas = sorted(clases.items(), key=lambda x: -len(x[1]))
    for valor, nombres in ordenadas[:args.limite]:
        print(f"  {str(valor):15} ({len(nombres)} nombres):")
        for nombre in nombres:
            print(f"      - {nombre}")
        print()


def cmd_contradicciones(g, args):
    """Chequeo de consistencia."""
    probs = consultas.contradicciones(g)

    n_inc_val = len(probs["valores_inconsistentes"])
    n_inc_ari = len(probs["aristas_inconsistentes"])

    if n_inc_val == 0 and n_inc_ari == 0:
        print("✅ No hay contradicciones detectadas.")
        return

    print(f"⚠️  {n_inc_val + n_inc_ari} contradicciones detectadas:\n")

    if n_inc_val > 0:
        print(f"  Nombres con valores inconsistentes ({n_inc_val}):")
        for item in probs["valores_inconsistentes"][:10]:
            print(f"    • {item['nombre']}: {item['valores']}")
        print()

    if n_inc_ari > 0:
        print(f"  Expresiones con valores inconsistentes ({n_inc_ari}):")
        for item in probs["aristas_inconsistentes"][:10]:
            print(f"    • {item['expresion']}")
            print(f"        previo: {item['valor_previo']}, nuevo: {item['valor_nuevo']}")
        print()


def cmd_top(g, args):
    """Top N nodos más frecuentes."""
    nodos = consultas.top_nodos_por_frecuencia(g, top=args.top)
    print(f"🏆 Top {len(nodos)} nodos por frecuencia:\n")
    for i, nodo in enumerate(nodos, 1):
        valor = str(nodo.valor) if nodo.valor else "∅"
        print(f"  {i:3}. {nodo.nombre:25} valor={valor:15} "
              f"freq={nodo.frecuencia:5} grado={nodo.grado}")


def cmd_buscar(g, args):
    """Buscar nodos por prefijo."""
    nodos = consultas.buscar_por_prefijo(g, args.buscar)
    if not nodos:
        print(f"ℹ️  Ningún nodo empieza por {args.buscar!r}")
        return

    print(f"🔍 {len(nodos)} nodos que empiezan por {args.buscar!r}:\n")
    for nodo in sorted(nodos, key=lambda n: n.nombre)[:50]:
        valor = str(nodo.valor) if nodo.valor else "∅"
        print(f"  {nodo.nombre:30} = {valor}")


def cmd_camino(g, args):
    """Camino entre dos nodos."""
    origen, destino = args.camino
    camino = consultas.camino_entre_nodos(g, origen, destino)

    if camino is None:
        print(f"❌ No hay camino entre {origen} y {destino}")
        return

    print(f"🛤️  Camino ({len(camino)} pasos):")
    for i, nombre in enumerate(camino):
        valor = g.valor_de(nombre)
        valor_str = str(valor) if valor else "∅"
        flecha = "→" if i < len(camino) - 1 else " "
        print(f"  {nombre:25} = {valor_str:15} {flecha}")


def cmd_vecinos(g, args):
    """Vecinos de un nodo."""
    nombre = args.vecinos
    vecinos = consultas.vecinos_de(g, nombre)
    if not vecinos:
        print(f"ℹ️  {nombre} no tiene vecinos (o no existe)")
        return

    print(f"🔗 {len(vecinos)} vecinos de {nombre}:\n")
    for v in sorted(vecinos):
        valor = g.valor_de(v)
        valor_str = str(valor) if valor else "∅"
        print(f"  {v:25} = {valor_str}")


# ============================================================
# MENÚ INTERACTIVO
# ============================================================

def menu_interactivo(g):
    """Menú simple para explorar."""
    print("=" * 64)
    print(" GRAFO CANON BASE 9 — MENÚ INTERACTIVO")
    print("=" * 64)
    print()
    print("Comandos disponibles:")
    print("  valor <fracción>     → ¿qué nodos valen eso?")
    print("  enteros              → nodos con valor entero")
    print("  equivalencias        → clases de equivalencia")
    print("  top [N]              → top N nodos más frecuentes")
    print("  buscar <prefijo>     → nodos que empiezan por...")
    print("  vecinos <nombre>     → vecinos de un nodo")
    print("  camino <a> <b>       → camino entre dos nodos")
    print("  contradicciones      → chequeo")
    print("  reporte              → reporte general")
    print("  q                    → salir")
    print()

    while True:
        try:
            linea = input("grafo> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not linea:
            continue

        partes = linea.split()
        cmd = partes[0].lower()

        try:
            if cmd in ("q", "quit", "exit", "salir"):
                break
            elif cmd == "valor" and len(partes) >= 2:
                args = argparse.Namespace(valor=partes[1])
                cmd_valor(g, args)
            elif cmd == "enteros":
                cmd_enteros(g, None)
            elif cmd == "equivalencias":
                args = argparse.Namespace(limite=30)
                cmd_equivalencias(g, args)
            elif cmd == "top":
                n = int(partes[1]) if len(partes) >= 2 else 20
                args = argparse.Namespace(top=n)
                cmd_top(g, args)
            elif cmd == "buscar" and len(partes) >= 2:
                args = argparse.Namespace(buscar=partes[1])
                cmd_buscar(g, args)
            elif cmd == "vecinos" and len(partes) >= 2:
                args = argparse.Namespace(vecinos=partes[1])
                cmd_vecinos(g, args)
            elif cmd == "camino" and len(partes) >= 3:
                args = argparse.Namespace(camino=(partes[1], partes[2]))
                cmd_camino(g, args)
            elif cmd == "contradicciones":
                cmd_contradicciones(g, None)
            elif cmd == "reporte":
                cmd_reporte(g, None)
            else:
                print("❓ Comando no reconocido")
        except Exception as e:
            print(f"❌ Error: {type(e).__name__}: {e}")

        print()


# ============================================================
# CLI
# ============================================================

def construir_parser():
    """Construye el parser de argumentos."""
    parser = argparse.ArgumentParser(
        description="Grafo de conocimiento del canon Base 9",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--json", default=RUTA_JSON_DEFECTO,
        help=f"Ruta al JSON de conjeturas (default: {RUTA_JSON_DEFECTO})",
    )

    # Comandos exclusivos
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument("--reporte", action="store_true",
                       help="Reporte general del grafo")
    grupo.add_argument("--valor", metavar="FRAC",
                       help="Nodos con ese valor (ej: 9, 16/9)")
    grupo.add_argument("--enteros", action="store_true",
                       help="Nodos con valor entero")
    grupo.add_argument("--equivalencias", action="store_true",
                       help="Clases de equivalencia")
    grupo.add_argument("--contradicciones", action="store_true",
                       help="Detectar contradicciones")
    grupo.add_argument("--top", type=int, metavar="N",
                       help="Top N nodos más frecuentes")
    grupo.add_argument("--buscar", metavar="PREFIJO",
                       help="Buscar nodos por prefijo")
    grupo.add_argument("--vecinos", metavar="NOMBRE",
                       help="Vecinos de un nodo")
    grupo.add_argument("--camino", nargs=2, metavar=("A", "B"),
                       help="Camino entre dos nodos")
    grupo.add_argument("--limite", type=int, default=30,
                       help="Límite de resultados (default: 30)")

    return parser


def main():
    parser = construir_parser()
    args = parser.parse_args()

    # Cargar grafo
    g = cargar_grafo(args.json)

    # Despachar
    if args.reporte:
        cmd_reporte(g, args)
    elif args.valor:
        cmd_valor(g, args)
    elif args.enteros:
        cmd_enteros(g, args)
    elif args.equivalencias:
        cmd_equivalencias(g, args)
    elif args.contradicciones:
        cmd_contradicciones(g, args)
    elif args.top:
        cmd_top(g, args)
    elif args.buscar:
        cmd_buscar(g, args)
    elif args.vecinos:
        cmd_vecinos(g, args)
    elif args.camino:
        cmd_camino(g, args)
    else:
        # Sin argumentos: menú interactivo
        menu_interactivo(g)


if __name__ == "__main__":
    main()