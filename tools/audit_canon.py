"""
Auditoría del canon Base 9 — v7.2 (delegada).

Este script ya NO tiene lógica propia de auditoría.
Reutiliza _clasificar() y _auditar() de test_coherencia_canon.py
para que exista UNA SOLA fuente de verdad.

Cambios respecto a versiones anteriores:
    - Eliminados los 36 falsos positivos (interfaz con np.pi, 360 de
      conversión, "420₉" en strings, PermissionError contado como violación).
    - El patrón de 420 hardcodeado se audita SOLO en módulos NUMÉRICOS
      (en canónicos ya no aplica porque constantes.py está excluido, y en
      interfaz no tiene sentido).
    - Los errores de lectura (PermissionError, UnicodeDecodeError) se
      reportan aparte como ERRORES, no como violaciones del canon.
    - Si un archivo no se puede leer, el script falla con exit code 1
      (antes pasaba en silencio).

Uso:
    python audit_canon.py            # reporte legible
    python audit_canon.py --strict   # exit code 1 si hay violaciones o errores
"""

import sys
from pathlib import Path

# Reutilizamos la lógica del test oficial.
sys.path.insert(0, str(Path(__file__).parent.parent / "tests"))

from test_coherencia_canon import (  # noqa: E402
    _auditar,
    _clasificar,
    _leer_codigo_sin_strings,
    _obtener_archivos_base9,
    _obtener_archivos_motor_ia,
    PATRONES_CONSTANTES,
)

import re  # noqa: E402


# ============================================================
# PATRÓN EXTRA: 420 hardcodeado (solo en NUMÉRICOS)
# ============================================================

# 420₉ = 342₁₀ = CS9. Si aparece hardcodeado en un módulo numérico
# (que NO es constante.py y NO es interfaz), es violación.
PATRON_420 = re.compile(r"(?<![\w₉.])420(?![\w₉])")


def _auditar_420_hardcodeado(path, politica):
    """
    Audita el patrón 420 SOLO en módulos NUMÉRICOS.
    Devuelve lista de violaciones (strings ya eliminados por
    _leer_codigo_sin_strings, así que "420₉" en literales no matchea).
    """
    if politica != "numerico":
        return []

    codigo = _leer_codigo_sin_strings(path)
    if not codigo:
        return []

    violaciones = []
    for i, linea in enumerate(codigo.split("\n"), 1):
        if not linea.strip():
            continue
        if PATRON_420.search(linea):
            violaciones.append(
                f"  L{i}: [420 hardcodeado (debe ser a_base9(CS9))] → {linea.strip()}"
            )
    return violaciones


# ============================================================
# RECOLECCIÓN DE RESULTADOS
# ============================================================

def _recolectar():
    """
    Devuelve (violaciones_por_archivo, errores_io, resumen).

    - violaciones_por_archivo: list[(ruta, politica, [violaciones])]
    - errores_io:              list[(ruta, mensaje)]
    - resumen:                 dict con conteos por política
    """
    violaciones_por_archivo = []
    errores_io = []
    resumen = {
        "canonico": 0,
        "numerico": 0,
        "interfaz": 0,
        "no_clasificado": 0,
    }

    todos = _obtener_archivos_base9() + _obtener_archivos_motor_ia()

    for archivo in todos:
        politica = _clasificar(archivo)
        resumen[politica] = resumen.get(politica, 0) + 1

        # Detección de errores de lectura (antes pasaba en silencio).
        try:
            _ = archivo.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            try:
                _ = archivo.read_text(encoding="latin-1")
            except Exception as e:
                errores_io.append((archivo, f"UnicodeDecodeError + fallback: {e}"))
                continue
        except PermissionError as e:
            errores_io.append((archivo, f"PermissionError: {e}"))
            continue
        except Exception as e:
            errores_io.append((archivo, f"Error de lectura: {e}"))
            continue

        # Auditoría base (reutiliza la lógica del test oficial).
        violaciones, _ = _auditar(archivo)

        # Auditoría extra: 420 hardcodeado solo en numéricos.
        violaciones += _auditar_420_hardcodeado(archivo, politica)

        if violaciones:
            violaciones_por_archivo.append((archivo, politica, violaciones))

    return violaciones_por_archivo, errores_io, resumen


# ============================================================
# SALIDA
# ============================================================

def _imprimir_reporte(violaciones_por_archivo, errores_io, resumen):
    print("=" * 70)
    print("  AUDITORÍA DEL CANON BASE 9 — v7.2 (delegada)")
    print("  Fuente de verdad: test_coherencia_canon.py")
    print("=" * 70)

    print("\n📊 RESUMEN:")
    print(f"   Canónicos:      {resumen.get('canonico', 0)}")
    print(f"   Numéricos:      {resumen.get('numerico', 0)}")
    print(f"   Interfaz:       {resumen.get('interfaz', 0)}")
    print(f"   Sin clasificar: {resumen.get('no_clasificado', 0)}")

    # --- Errores de I/O ---
    if errores_io:
        print(f"\n🚫 {len(errores_io)} ERROR(ES) DE LECTURA (no son violaciones del canon):")
        for archivo, msg in errores_io:
            try:
                rel = archivo.relative_to(Path(__file__).parent.parent)
            except ValueError:
                rel = archivo
            print(f"   • {rel}: {msg}")

    # --- Violaciones del canon ---
    if violaciones_por_archivo:
        total = sum(len(v) for _, _, v in violaciones_por_archivo)
        print(f"\n❌ {len(violaciones_por_archivo)} archivo(s) con {total} violación(es):")
        for archivo, politica, viols in violaciones_por_archivo:
            try:
                rel = archivo.relative_to(Path(__file__).parent.parent)
            except ValueError:
                rel = archivo
            print(f"\n  📄 {rel} [{politica}]")
            for v in viols:
                print(f"  {v}")
    else:
        print("\n✅ No hay violaciones del canon.")

    # --- Sin clasificar ---
    sin_clas = [
        a for a, p, _ in violaciones_por_archivo if p == "no_clasificado"
    ] if violaciones_por_archivo else []
    if resumen.get("no_clasificado", 0) > 0:
        print(
            f"\n⚠️  {resumen['no_clasificado']} módulo(s) sin clasificar. "
            "Añádelos a MODULOS_CANONICOS / NUMERICOS / INTERFAZ."
        )

    print("\n" + "=" * 70)


# ============================================================
# MAIN
# ============================================================

def main():
    strict = "--strict" in sys.argv
    violaciones, errores, resumen = _recolectar()
    _imprimir_reporte(violaciones, errores, resumen)

    if strict and (violaciones or errores):
        sys.exit(1)


if __name__ == "__main__":
    main()