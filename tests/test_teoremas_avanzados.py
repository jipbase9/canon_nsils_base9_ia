# -*- coding: utf-8 -*-
"""
Verifica que TODOS los teoremas avanzados son correctos.

Ejecutar:
    python -m pytest tests/test_teoremas_avanzados.py -v -s

REGLA FUNDAMENTAL:
    - Los teoremas NO deben contener constantes euclidianas
      en CÓDIGO EJECUTABLE.
    - Los strings explicativos SÍ pueden mencionar "360° (NO 360° )"
      porque son documentación, no contaminación.
"""
import re
from pathlib import Path

from motor_base9_ia.conocimiento.integrador import (
    verificar_todos, resumen, TEOREMAS_AVANZADOS,
)


# ============================================================
# UTILIDADES DE AUDITORÍA
# ============================================================

def _leer_codigo_sin_strings(path):
    """
    Lee un archivo .py y elimina docstrings, strings y comentarios.

    Esto evita falsos positivos cuando un comentario o descripción
    menciona "360° (NO 360° )" o "esto no usa π euclidiano".
    """
    try:
        contenido = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        contenido = path.read_text(encoding="latin-1")

    # 1. Eliminar docstrings triples (con o sin captura)
    contenido = re.sub(r'"""[\s\S]*?"""', "", contenido)
    contenido = re.sub(r"'''[\s\S]*?'''", "", contenido)

    # 2. Eliminar strings simples "..." y '...'
    contenido = re.sub(r'"[^"\n]*"', '""', contenido)
    contenido = re.sub(r"'[^'\n]*'", "''", contenido)

    # 3. Eliminar comentarios de línea
    lineas_limpias = []
    for linea in contenido.split("\n"):
        if "#" in linea:
            idx = linea.index("#")
            antes = linea[:idx]
            if antes.count('"') % 2 == 0 and antes.count("'") % 2 == 0:
                linea = antes
        lineas_limpias.append(linea)

    return "\n".join(lineas_limpias)


# ============================================================
# TESTS
# ============================================================

def test_resumen():
    """Verifica el resumen de la base de conocimiento."""
    r = resumen()
    print("\n📊 RESUMEN BASE DE CONOCIMIENTO:")
    print(f"   Axiomas: {r['axiomas']}")
    print(f"   Teoremas avanzados: {r['teoremas_avanzados']}")
    for cat, n in r["por_categoria"].items():
        print(f"   - {cat}: {n}")
    assert r["teoremas_avanzados"] >= 50


def test_todos_los_teoremas():
    """Verifica que TODOS los teoremas avanzados se cumplan."""
    resultados = verificar_todos()
    fallos = {n: r for n, r in resultados.items() if not r[0]}
    if fallos:
        print("\n❌ TEOREMAS QUE FALLAN:")
        for n, (ok, lhs, rhs) in fallos.items():
            print(f"   {n}: {lhs} != {rhs}")
    assert not fallos, f"{len(fallos)} teoremas fallan"


def test_sin_contaminacion_euclidiana():
    """
    Verifica que NINGÚN teorema usa constantes euclidianas
    (π, e, φ numéricos, math.pi, float(), np.) en CÓDIGO EJECUTABLE.

    Los strings explicativos como "Θ₉ = 324° (NO 360° )" NO se
    auditan porque son documentación del canon, no contaminación.
    """
    base = (
        Path(__file__).parent.parent
        / "motor_base9_ia" / "conocimiento" / "teoremas_avanzados"
    )

    # Patrones prohibidos SOLO en código ejecutable
    patrones_prohibidos = [
        (r"\bmath\.pi\b", "math.pi"),
        (r"\bmath\.e\b", "math.e"),
        (r"\bmath\.log\b", "math.log"),
        (r"\bmath\.sqrt\b", "math.sqrt"),
        (r"\b3\.14159", "3.14159"),
        (r"\b2\.71828", "2.71828"),
        (r"\b1\.6180", "1.6180"),
        (r"\bfloat\(", "float("),
        (r"\bnp\.", "np."),
        (r"\bimport math\b", "import math"),
        (r"\bimport numpy\b", "import numpy"),
        (r"\b360\b", "360"),
    ]

    archivos_auditados = 0
    for archivo in base.glob("*.py"):
        if archivo.name == "__init__.py":
            continue

        codigo_limpio = _leer_codigo_sin_strings(archivo)
        archivos_auditados += 1

        for patron, nombre in patrones_prohibidos:
            match = re.search(patron, codigo_limpio)
            if match:
                pos = match.start()
                linea_num = codigo_limpio[:pos].count("\n") + 1
                raise AssertionError(
                    f"{archivo.name}: patrón prohibido '{nombre}' "
                    f"encontrado en línea ~{linea_num}"
                )

    assert archivos_auditados > 0, \
        f"No se auditó ningún archivo en {base}"


def test_teoremas_tienen_estructura_correcta():
    """Verifica que cada teorema tiene los campos obligatorios."""
    campos_obligatorios = {"nombre", "categoria", "lhs", "rhs", "pasos"}

    for nombre, info in TEOREMAS_AVANZADOS.items():
        faltantes = campos_obligatorios - set(info.keys())
        assert not faltantes, \
            f"Teorema '{nombre}' le faltan campos: {faltantes}"
        assert callable(info["lhs"]), \
            f"Teorema '{nombre}': 'lhs' no es callable"
        assert callable(info["rhs"]), \
            f"Teorema '{nombre}': 'rhs' no es callable"
        assert isinstance(info["pasos"], list), \
            f"Teorema '{nombre}': 'pasos' debe ser lista"


def test_teoremas_tienen_categorias_validas():
    """Verifica que las categorías son coherentes."""
    categorias_validas = {
        "Álgebra",
        "Trigonometría",
        "Geometría",
        "Cálculo",
        "Física",
        "Lógica",
        "Áreas Aplicadas",
        "Criptografía",
        "Teoría de Números",
        "Análisis Funcional",
        "Topología",
        "Teoría de Categorías",
        "Teoría de Nudos",
        "Grafos",
        "Optimización",
        "Probabilidad",
        "Estadística",
        "Análisis Complejo",
        "Series",
        "Teoría de Representaciones",
        "Teoría de la Información",
        "Mecánica Cuántica",
        "Relatividad",
        "Cosmología",
        "Química",
        "Biología",
        "Audio",
        "Economía",
        "Teoría de la Medida",
        "Finanzas",
        "Geofísica",
        "Geometría Algebraica",
        "Resistencia de Materiales",
        "Electrónica",
        "Telecomunicaciones",
        "Energía",
        "Robótica",
        "Automatización",
        "Computación Cuántica",      # ← NUEVA (Fase 16 Sesión 1)
    }

    for nombre, info in TEOREMAS_AVANZADOS.items():
        assert info["categoria"] in categorias_validas, \
            f"Teorema '{nombre}': categoría inválida '{info['categoria']}'"


# ============================================================
# MAIN (ejecución directa)
# ============================================================

if __name__ == "__main__":
    test_resumen()
    test_todos_los_teoremas()
    test_sin_contaminacion_euclidiana()
    test_teoremas_tienen_estructura_correcta()
    test_teoremas_tienen_categorias_validas()
    print("\n✅ Fase 16 Sesión 1 verificada.")