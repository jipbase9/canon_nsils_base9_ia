"""
Tests de coherencia del canon Base 9 (v7.1).

Auditan el motor completo con política diferenciada por módulo.

FILOSOFÍA DE AUDITORÍA v7.1:
    El canon oficial son 6 tratados fundacionales:
        1. Código Fuente
        2. Aritmética
        3. Álgebra
        4. Cálculo
        5. Trigonometría
        6. Geometría

    Todo lo demás son APLICACIONES del canon (física, química,
    biología, robótica, ML, telecom, etc.) o HERRAMIENTAS CLI.

    Clasificación:
        - CANÓNICO: deriva directamente de los 6 tratados.
                    Solo Fraction. Cero math/numpy/float/constantes euclidianas.
        - NUMÉRICO: aplicación que necesita math/numpy/scipy.
                    Permitido math./np./float(), PERO NO constantes euclidianas
                    (np.pi, math.pi, 360, etc.).
        - INTERFAZ: visualización, UI, renderizado, CLI.
                    Permitido TODO, incluyendo np.pi.
                    El render es la única frontera con ℝ.

    REGLA DE PRIORIDAD:
        1. Si ruta contiene 'interfaz' → INTERFAZ
        2. Si ruta contiene 'motor_base9_ia' (sin /interfaz/) → CANÓNICO
        3. Listas explícitas por nombre

CAMBIO v7.1:
    - Las constantes euclidianas (np.pi, math.pi, 360, ...) ya no se
      auditan en módulos INTERFAZ.
    - Motivo: el canon es puro por dentro (Fraction), pero el render
      dibuja en ℝ y necesita np.pi real para verse correctamente.
      Refactorizar geometria_primitivas.py para usar PI9 distorsionaría
      los gráficos.
"""

import re
from pathlib import Path

import pytest


RAIZ = Path(__file__).parent.parent
BASE9 = RAIZ / "base9"
MOTOR_IA = RAIZ / "motor_base9_ia"
TESTS = RAIZ / "tests"


# ============================================================
# CANON OFICIAL = 6 TRATADOS FUNDACIONALES
# ============================================================

MODULOS_CANONICOS = {
    # --- Código Fuente ---
    "constantes.py",

    # --- Aritmética ---
    "numero.py",
    "operaciones.py",
    "conversion.py",
    "logica.py",

    # --- Álgebra ---
    "algebra_abstracta.py",

    # --- Cálculo ---
    "calculo.py",
    "series.py",
    "raices_canonicas.py",
    "oscilador_helicoidal.py",

    # --- Trigonometría ---
    "trigonometria.py",

    # --- Geometría ---
    "geometria.py",
    "curvas_helicoidales.py",
    "solidos_extra.py",
    "topologia.py",
    "grafos.py",
    "geometria_diferencial.py",
    "geometria_algebraica.py",

    # --- Álgebra Lineal (extensión de Álgebra) ---
    "algebra_lineal.py",
    "vectores.py",

    # --- Derivados directos ---
    "colores.py",
    "teoria_numeros.py",
    "graficador.py",
    "solidos_planos.py",

    # --- Graficador 3D y sólidos del grafo ---
    # Ambos usan Fraction puro, Vector3_9, sin9/cos9 y GrafoCanon.
    # Son núcleo del canon: construyen geometría exacta antes del render.
    "graficador_3d.py",
    "grafo_solidos.py",

    # --- Tiempo helicoidal ---
    # Solo usa Fraction. Cero math/numpy/float.
    # Genera tablas y cálculos de tiempo canónicos.
    "tiempo_helicoidal.py",
}


MODULOS_NUMERICOS = {
    # --- Aplicaciones físicas ---
    "fisica.py",
    "quimica.py",
    "biologia.py",
    "geofisica.py",
    "cosmologia.py",
    "relatividad.py",
    "mecanica_cuantica.py",
    "termodinamica.py",
    "electromagnetismo.py",
    "dinamica_fluidos.py",
    "energia.py",
    "cuantica.py",

    # --- Física de la luz ---
    # Aplicación física: usa math/float para cálculos de relatividad.
    "velocidad_luz.py",

    # --- Ingeniería ---
    "telecomunicaciones.py",
    "electronica.py",
    "resistencia_materiales.py",
    "control_automatico.py",
    "robotica.py",
    "robotica_utils.py",
    "automatizacion.py",

    # --- Matemática aplicada ---
    "estadistica.py",
    "probabilidad.py",
    "machine_learning.py",
    "optimizacion.py",
    "ecuaciones_diferenciales.py",
    "ecuaciones_parciales.py",
    "procesamiento_senales.py",
    "analisis_funcional.py",
    "teoria_medida.py",
    "analisis_complejo.py",

    # --- Estructuras avanzadas (usan complejos/numpy) ---
    "computacion_cuantica.py",
    "criptografia.py",
    "teoria_informacion.py",
    "teoria_knots.py",
    "teoria_representaciones.py",
    "teoria_categorias.py",
    "teoria_pruebas.py",

    # --- Otras aplicaciones ---
    "algoritmos.py",
    "finanzas.py",
    "economia.py",
    "psicologia.py",
    "linguistica.py",
    "codec_audio.py",
}


MODULOS_INTERFAZ = {
    # --- Audio ---
    "audio.py",
    "mod_audio.py", 
    "frecuencia.py",

    # --- Exportación ---
    "exportacion.py",

    # --- Visualización ---
    "visualizacion.py",
    "visualizacion3d.py",
    "motor_grafico.py",
    "dualidad.py",
    "graficos.py",
    "streamlit_ui.py",

    # --- 3D / Render ---
    "proyeccion.py",
    "render_3d.py",
    "solidos_nsils.py",

    # --- Geometría primitivas (capa de render externa) ---
    "geometria_primitivas.py",

    # --- Geometría canónica (frontera Fraction → float) ---
    # geometria_canonica.py devuelve floats y usa np.radians.
    # Es la capa de conversión entre el canon (Fraction) y el
    # render (Plotly/NumPy). NO es núcleo: es interfaz.
    "geometria_canonica.py",

    # --- Visualizaciones del Chat IA (Plotly) ---
    "visualizaciones_chat.py",

    # --- Herramientas CLI ---
    "grafo_canon.py",
}


# ============================================================
# PATRONES PROHIBIDOS
# ============================================================

# Constantes euclidianas: prohibidas en canónicos y numéricos.
# Permitidas en INTERFAZ (render necesita np.pi para verse bien).
PATRONES_CONSTANTES = [
    (r"\bmath\.pi\b", "math.pi (debe ser PI9 = 256/81)"),
    (r"\bnp\.pi\b", "np.pi (debe ser PI9 = 256/81)"),
    (r"\bnumpy\.pi\b", "numpy.pi (debe ser PI9 = 256/81)"),
    (r"\b3\.14159", "3.14159... (debe ser PI9 = 256/81)"),
    (r"\bmath\.e\b(?!lse)", "math.e (debe ser E9 = 9)"),
    (r"\b2\.71828", "2.71828... (debe ser E9 = 9)"),
    (r"\b1\.6180", "1.6180... (debe ser PHI9 = 16/9)"),
    (r"(?<![\d.])\b360\b(?![\d.])", "360 (debe ser THETA9 = 324)"),
    (r"\b299792458\b", "299792458 (debe ser C9 = 9)"),
    (r"\b3e8\b", "3e8 (debe ser C9 = 9)"),
    (r"\bmath\.tau\b", "math.tau (debe ser T9)"),
    (r"\bnp\.tau\b", "np.tau (debe ser T9)"),
]

# Implementación: math./np./float() prohibidos solo en canónicos.
PATRONES_IMPLEMENTACION = [
    (r"^\s*import\s+math\b", "import math"),
    (r"^\s*import\s+numpy\b", "import numpy"),
    (r"^\s*import\s+np\b", "import np"),
    (r"^\s*from\s+math\s+import", "from math import"),
    (r"^\s*from\s+numpy\s+import", "from numpy import"),
    (r"\bnp\.", "np. (acceso a numpy)"),
    (r"\bmath\.", "math. (acceso a math)"),
    (r"\bfloat\s*\(", "float(...)"),
    (r"(?<![\w.])\d+\.\d+(?![\w])", "literal float"),
    (r"\d+\.\d+e[+-]?\d+", "float científico"),
]


# ============================================================
# UTILIDADES
# ============================================================

def _leer_codigo_sin_strings(path):
    """
    Lee el archivo y elimina:
    - Docstrings (triple comillas)
    - Strings de una línea
    - Comentarios #
    """
    try:
        contenido = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        try:
            contenido = path.read_text(encoding="latin-1")
        except Exception:
            return ""
    except Exception:
        return ""

    contenido = re.sub(r'"""[\s\S]*?"""', "", contenido)
    contenido = re.sub(r"'''[\s\S]*?'''", "", contenido)
    contenido = re.sub(r'"[^"\n]*"', '""', contenido)
    contenido = re.sub(r"'[^'\n]*'", "''", contenido)

    lineas = []
    for linea in contenido.split("\n"):
        if "#" in linea:
            idx = linea.index("#")
            antes = linea[:idx]
            if antes.count('"') % 2 == 0 and antes.count("'") % 2 == 0:
                linea = antes
        lineas.append(linea)

    return "\n".join(lineas)


def _clasificar(path):
    """
    Devuelve la política de auditoría para un archivo:
    'canonico' | 'numerico' | 'interfaz' | 'no_clasificado'

    Prioridad:
        1. 'interfaz' en la ruta → INTERFAZ
        2. 'motor_base9_ia' en la ruta → CANÓNICO
        3. Listas explícitas por nombre
    """
    nombre = path.name
    parts = path.parts

    if "interfaz" in parts:
        return "interfaz"

    if "motor_base9_ia" in parts:
        return "canonico"

    if nombre in MODULOS_CANONICOS:
        return "canonico"
    if nombre in MODULOS_NUMERICOS:
        return "numerico"
    if nombre in MODULOS_INTERFAZ:
        return "interfaz"

    return "no_clasificado"


def _auditar(path):
    """
    Audita un archivo según su política.
    Devuelve (lista_violaciones, politica).
    """
    codigo = _leer_codigo_sin_strings(path)
    violaciones = []
    politica = _clasificar(path)

    # 1. Constantes euclidianas: solo en CANÓNICOS y NUMÉRICOS.
    #    Los módulos INTERFAZ pueden usar cualquier constante
    #    (matplotlib/numpy/plotly necesitan np.pi para dibujar en ℝ).
    #    El canon es puro por dentro; el render es la única frontera.
    if politica in ("canonico", "numerico"):
        for i, linea in enumerate(codigo.split("\n"), 1):
            if not linea.strip():
                continue
            for patron, desc in PATRONES_CONSTANTES:
                if re.search(patron, linea):
                    violaciones.append(
                        f"  L{i}: [{desc}] (constante euclidiana) → {linea.strip()}"
                    )
                    break

    # 2. Implementación (math/numpy/float): solo en CANÓNICOS.
    if politica == "canonico":
        for i, linea in enumerate(codigo.split("\n"), 1):
            if not linea.strip():
                continue
            for patron, desc in PATRONES_IMPLEMENTACION:
                if re.search(patron, linea):
                    violaciones.append(
                        f"  L{i}: [{desc}] → {linea.strip()}"
                    )
                    break

    return violaciones, politica


def _obtener_archivos_base9():
    archivos = []
    for f in sorted(BASE9.glob("*.py")):
        if f.name in {"constantes.py", "__init__.py"}:
            continue
        archivos.append(f)
    return archivos


def _obtener_archivos_motor_ia():
    archivos = []
    for f in sorted(MOTOR_IA.rglob("*.py")):
        if f.name in {"constantes.py", "__init__.py"}:
            continue
        archivos.append(f)
    return archivos


# ============================================================
# TESTS
# ============================================================

@pytest.mark.parametrize("archivo", _obtener_archivos_base9())
def test_base9_sin_contaminacion(archivo):
    violaciones, politica = _auditar(archivo)
    if violaciones:
        msg = f"\n❌ {archivo.name} [{politica}] contiene violaciones:\n"
        msg += "\n".join(violaciones)
        pytest.fail(msg)


@pytest.mark.parametrize("archivo", _obtener_archivos_motor_ia())
def test_motor_ia_sin_contaminacion(archivo):
    violaciones, politica = _auditar(archivo)
    if violaciones:
        ruta_rel = archivo.relative_to(RAIZ)
        msg = f"\n❌ {ruta_rel} [{politica}] contiene violaciones:\n"
        msg += "\n".join(violaciones)
        pytest.fail(msg)


def test_no_hay_modulos_sin_clasificar():
    """
    Todo archivo en base9/ debe estar clasificado en una de las 3 listas.
    """
    sin_clasificar = []
    for f in _obtener_archivos_base9():
        if _clasificar(f) == "no_clasificado":
            sin_clasificar.append(f.name)

    if sin_clasificar:
        msg = "\n⚠️ Módulos sin clasificar en la política del auditor:\n"
        for nombre in sin_clasificar:
            msg += f"    {nombre}\n"
        msg += "\nAñádelos a MODULOS_CANONICOS, MODULOS_NUMERICOS o MODULOS_INTERFAZ.\n"
        pytest.fail(msg)


# ============================================================
# TESTS DE CONSTANTES CANÓNICAS
# ============================================================

def test_constantes_canon_correctas():
    from base9.constantes import PHI9, PI9, THETA9, E9, C9, CS9
    assert float(PHI9) == pytest.approx(16 / 9)
    assert float(PI9) == pytest.approx(256 / 81)
    assert float(THETA9) == 324
    assert float(E9) == 9
    assert float(C9) == 9
    assert CS9 == 342


def test_pi9_es_phi9_cuadrado():
    from base9.constantes import PHI9, PI9
    assert float(PI9) == pytest.approx(float(PHI9) ** 2)


def test_theta9_es_324():
    from base9.constantes import THETA9
    assert float(THETA9) == 324
    assert float(THETA9) != 360


def test_u9_es_36():
    from base9.constantes import U9, THETA9
    assert float(U9) == pytest.approx(float(THETA9) / 9)


def test_cs9_equivalencia_base9():
    from base9.constantes import CS9
    from base9.conversion import a_base10, a_base9
    assert a_base10("420") == 342
    assert a_base9(342) == "420"
    assert CS9 == 342


# ============================================================
# RESUMEN
# ============================================================

def test_resumen_auditoria():
    archivos_base9 = _obtener_archivos_base9()
    archivos_ia = _obtener_archivos_motor_ia()

    canon = 0
    numer = 0
    inter = 0
    sin_clas = 0

    for archivo in archivos_base9:
        p = _clasificar(archivo)
        if p == "canonico":
            canon += 1
        elif p == "numerico":
            numer += 1
        elif p == "interfaz":
            inter += 1
        else:
            sin_clas += 1

    print(f"\n📊 RESUMEN AUDITORÍA v7.1:")
    print(f"   Canon oficial: 6 tratados")
    print(f"   base9/ archivos: {len(archivos_base9)}")
    print(f"   motor_base9_ia/ archivos: {len(archivos_ia)}")
    print()
    print(f"   Canónicos:      {canon}")
    print(f"   Numéricos:      {numer}")
    print(f"   Interfaz:       {inter}")
    print(f"   Sin clasificar: {sin_clas}")
    print()

    assert len(archivos_base9) > 0


# ============================================================
# MODO FIX: reporta acciones sugeridas
# ============================================================

if __name__ == "__main__":
    print("=" * 64)
    print(" AUDITORÍA DEL CANON BASE 9 (v7.1) — MODO REPORTE")
    print("=" * 64)
    print()
    print(" Canon oficial: 6 tratados fundacionales")
    print("   Código Fuente · Aritmética · Álgebra · Cálculo")
    print("   Trigonometría · Geometría")
    print("=" * 64)
    print()

    sin_clasificar = []
    con_violaciones = []

    todos = _obtener_archivos_base9() + _obtener_archivos_motor_ia()
    for archivo in todos:
        politica = _clasificar(archivo)
        violaciones, _ = _auditar(archivo)

        if politica == "no_clasificado":
            sin_clasificar.append(archivo.name)
        elif violaciones:
            con_violaciones.append((archivo.name, politica, violaciones))

    # Reporte de sin clasificar
    if sin_clasificar:
        print(f"⚠️  {len(sin_clasificar)} módulos sin clasificar:")
        for n in sin_clasificar:
            print(f"     {n}")
        print()
    else:
        print("✅ Todos los módulos están clasificados.")
        print()

    # Reporte de violaciones
    if con_violaciones:
        print(f"❌ {len(con_violaciones)} archivos con violaciones:")
        for nombre, politica, viol in con_violaciones:
            print(f"\n  {nombre} [{politica}]:")
            for v in viol:
                print(f"  {v}")
    else:
        print("✅ No hay violaciones del canon.")

    print()
    print("=" * 64)