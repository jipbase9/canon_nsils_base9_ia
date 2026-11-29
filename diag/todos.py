"""
Diagnostico completo de modulos de la app.
Ejecutar con: python -m diag.todos
"""
import os
import sys
import importlib

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)

MODULOS_DIR = os.path.join(BASE, "modulos")


def main():
    archivos = sorted(
        f for f in os.listdir(MODULOS_DIR)
        if f.startswith("mod_") and f.endswith(".py")
    )

    ok_count = 0
    errores = []

    print("=" * 60)
    print("DIAGNOSTICO DE MODULOS")
    print("=" * 60)
    print()

    for a in archivos:
        nombre = a[:-3]
        try:
            importlib.import_module("modulos." + nombre)
            print("OK     " + nombre)
            ok_count += 1
        except Exception as e:
            print("ERROR  " + nombre)
            print("       " + type(e).__name__ + ": " + str(e)[:150])
            errores.append((nombre, type(e).__name__, str(e)))

    print()
    print("=" * 60)
    print("RESUMEN: " + str(ok_count) + " OK, " + str(len(errores)) + " ERRORES")
    print("=" * 60)

    if errores:
        print()
        print("MODULOS CON ERROR:")
        for nombre, tipo, msg in errores:
            print("  > " + nombre + " [" + tipo + "]")
            print("    " + msg[:200])
            print()


if __name__ == "__main__":
    main()