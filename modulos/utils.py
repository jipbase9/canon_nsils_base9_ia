"""Funciones auxiliares de la app."""
import streamlit as st
import numpy as np
import json
import io
import wave
from datetime import datetime
from fractions import Fraction
from decimal import Decimal
from pathlib import Path


# ============================================================
# SERIALIZADOR UNIVERSAL (Fraction, Decimal, numpy → str/float)
# ============================================================

def _serializar(obj):
    """
    Convierte tipos no serializables a JSON-safe.

    - Fraction → str (mantiene exactitud)
    - Decimal → str
    - numpy scalars → item() (int/float)
    - numpy arrays → list
    - tuplas → list
    - dict → dict recursivo
    - otros → str(obj)
    """
    if isinstance(obj, Fraction):
        return str(obj)
    if isinstance(obj, Decimal):
        return str(obj)
    if isinstance(obj, (list, tuple)):
        return [_serializar(x) for x in obj]
    if isinstance(obj, dict):
        return {str(k): _serializar(v) for k, v in obj.items()}
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, np.generic):
        return obj.item()
    if hasattr(obj, "item"):  # otros scalars numpy
        try:
            return obj.item()
        except Exception:
            return str(obj)
    return obj


# ============================================================
# CONTADORES (info del canon)
# ============================================================

@st.cache_data(ttl=3600)
def contar_modulos():
    try:
        path = Path("base9")
        return len([f for f in path.glob("*.py") if f.name != "__init__.py"])
    except Exception:
        return 42


@st.cache_data(ttl=3600)
def contar_funciones():
    try:
        path = Path("base9")
        total = 0
        for archivo in path.glob("*.py"):
            with open(archivo, 'r', encoding='utf-8', errors='ignore') as f:
                total += f.read().count("def ")
        return total
    except Exception:
        return 700


# ============================================================
# FORMATEO CANÓNICO (3 representaciones: fracción, base 9, base 10)
# ============================================================

def formatear_resultado_canon(valor, unidad=""):
    """
    Formatea un resultado matemático mostrando las TRES representaciones:
    1. Fracción exacta (la verdad del canon).
    2. Representación exacta en Base 9.
    3. Resultado en Base 10 (SOLO como referencia visual).

    REGLA FUNDAMENTAL:
        - El cálculo interno es siempre Fraction/H9.
        - Este formateo es la ÚNICA frontera donde se usa float()
          para mostrar el equivalente en base 10.
    """
    from base9.conversion import fraction_a_base9_str
    from base9.numero import H9

    # 1. Normalizar a Fraction y obtener la representación simbólica (si es H9)
    simbolo_h9 = None
    if isinstance(valor, H9):
        simbolo_h9 = str(valor)          # Ej: "φ9^2 · π9^1"
        frac = valor.a_fraccion()        # Ej: Fraction(256, 81)
    elif isinstance(valor, Fraction):
        frac = valor
    elif isinstance(valor, int):
        frac = Fraction(valor, 1)
    elif isinstance(valor, float):
        # Caso borde: módulos numéricos (física, etc.) que sí usan float
        frac = Fraction(valor).limit_denominator(1000000)
    else:
        return str(valor)

    # 2. Las tres representaciones exactas
    fraccion_str = (
        f"{frac.numerator}/{frac.denominator}"
        if frac.denominator != 1
        else str(frac.numerator)
    )
    base9_str = fraction_a_base9_str(frac)

    # 3. Representación en Base 10 (solo visualización)
    base10_float = float(frac)
    if base10_float.is_integer():
        base10_str = f"{int(base10_float)}"
    else:
        base10_str = f"{base10_float:.4f}".rstrip('0').rstrip('.')

    sufijo = f" {unidad}" if unidad else ""

    # Construir el string final
    if simbolo_h9:
        # Para H9: mostramos notación simbólica, fracción, base 9 y base 10
        return (
            f"`{simbolo_h9}` = `{fraccion_str}` = `{base9_str}` (canon) "
            f"→ `{base10_str}`{sufijo} (base 10)"
        )
    else:
        # Para Fraction/int/float: fracción, base 9 y base 10
        return (
            f"`{fraccion_str}` = `{base9_str}` (canon) "
            f"→ `{base10_str}`{sufijo} (base 10)"
        )


# ============================================================
# HISTORIAL Y FAVORITOS
# ============================================================

def agregar_al_historial(menu, descripcion, resultado):
    """
    Agrega una entrada al historial.

    Serializa automáticamente Fraction, Decimal, numpy, etc.
    """
    if "historial" not in st.session_state:
        st.session_state.historial = []

    # Serializar resultado (y todo lo que contenga)
    try:
        resultado_serializado = _serializar(resultado)
        resultado_str = json.dumps(
            resultado_serializado,
            ensure_ascii=False,
            default=str,
        )[:100]
    except Exception:
        resultado_str = str(resultado)[:100]

    st.session_state.historial.insert(0, {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "modulo": menu,
        "descripcion": descripcion,
        "resultado": resultado_str,
    })
    st.session_state.historial = st.session_state.historial[:50]


def toggle_favorito(menu):
    if "favoritos" not in st.session_state:
        st.session_state.favoritos = []
    if menu in st.session_state.favoritos:
        st.session_state.favoritos.remove(menu)
    else:
        st.session_state.favoritos.append(menu)


# ============================================================
# EXPORTAR RESULTADOS (JSON)
# ============================================================

def _serializar_json(obj):
    """Serializa objetos para json.dumps."""
    if isinstance(obj, Fraction):
        return str(obj)
    if isinstance(obj, Decimal):
        return str(obj)
    if isinstance(obj, (tuple, list)):
        return [_serializar_json(x) for x in obj]
    if isinstance(obj, dict):
        return {str(k): _serializar_json(v) for k, v in obj.items()}
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if hasattr(obj, "item"):
        try:
            return obj.item()
        except Exception:
            return str(obj)
    return obj


def exportar_resultado(datos, nombre_modulo):
    """Exporta un resultado a JSON descargable."""
    from base9.constantes import PHI9, PI9, THETA9, F0, CS9

    resultado = {
        "modulo": nombre_modulo,
        "datos": _serializar_json(datos),
        "timestamp": datetime.now().isoformat(),
        "constantes": {
            "phi9": str(PHI9),
            "pi9": str(PI9),
            "theta9": str(THETA9),
            "f0": str(F0),
            "c_s9": str(CS9),
        },
    }

    st.download_button(
        label="📥 Exportar resultado (JSON)",
        data=json.dumps(resultado, indent=2, ensure_ascii=False),
        file_name=(
            f"resultado_{nombre_modulo[:20]}_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        ),
        mime="application/json",
        key=f"export_{nombre_modulo}_{datetime.now().timestamp()}"
    )


# ============================================================
# EXPORTAR AUDIO (WAV)
# ============================================================

def exportar_audio_wav(muestras, sample_rate=44100):
    """Exporta muestras de audio a WAV estándar (Base 10)."""
    muestras = np.asarray(muestras, dtype=np.float64)

    if muestras.ndim == 2 and muestras.shape[1] == 2:
        canales = 2
        datos_float = muestras
    else:
        canales = 1
        datos_float = muestras.reshape(-1)

    datos_int = np.int16(np.clip(datos_float, -1.0, 1.0) * 32767)

    buffer = io.BytesIO()
    with wave.open(buffer, 'wb') as wf:
        wf.setnchannels(canales)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(datos_int.tobytes())
    buffer.seek(0)
    return buffer


# ============================================================
# CSS / TEMA
# ============================================================

def aplicar_css(tema="Oscuro"):
    if tema == "Claro":
        st.markdown("""
        <style>
            .stApp { background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); }
            h1, h2, h3, h4, h5, h6, p, div, span, label { color: #1a1a2e !important; }
            h1 {
                background: linear-gradient(90deg, #667eea, #764ba2, #4ecdc4);
                -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                font-weight: 800 !important; font-size: 2.5em !important;
            }
            section[data-testid="stSidebar"] {
                background: linear-gradient(180deg, #ffffff 0%, #f0f2f6 100%);
            }
            div[data-testid="stMetric"] {
                background: linear-gradient(135deg, #ffffff 0%, #f0f2f6 100%);
                padding: 15px; border-radius: 12px;
                border-left: 4px solid #4ecdc4;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .stButton > button {
                background: linear-gradient(90deg, #4ecdc4, #44a08d);
                color: white; border: none; border-radius: 8px;
                padding: 10px 20px; font-weight: bold;
            }
            code { background-color: #f0f0f0 !important; color: #d63384 !important; }
        </style>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <style>
            .stApp { background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%); }
            h1, h2, h3, h4, h5, h6, p, div, span, label { color: #e0e0e0 !important; }
            h1 {
                background: linear-gradient(90deg, #ffd700, #ff6b6b, #4ecdc4);
                -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                font-weight: 800 !important; font-size: 2.5em !important;
            }
            section[data-testid="stSidebar"] {
                background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
            }
            div[data-testid="stMetric"] {
                background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
                padding: 15px; border-radius: 12px;
                border-left: 4px solid #ffd700;
                box-shadow: 0 4px 6px rgba(0,0,0,0.3);
            }
            .stButton > button {
                background: linear-gradient(90deg, #4ecdc4, #44a08d);
                color: white; border: none; border-radius: 8px;
                padding: 10px 20px; font-weight: bold;
            }
            code { background-color: #1e1e2e !important; color: #ffd700 !important; }
            hr { border: 1px solid #4ecdc4; opacity: 0.3; }
        </style>
        """, unsafe_allow_html=True)


# ============================================================
# ESCANEO DE MÓDULOS
# ============================================================

def escanear_modulos(modulos_map):
    """Escanea los módulos indicados y devuelve su estado."""
    import importlib
    import traceback
    from pathlib import Path

    resultados = {}

    for nombre_visible, nombre_modulo in modulos_map.items():
        info = {
            "archivo": nombre_modulo,
            "error": None,
            "tipo_error": None,
        }

        ruta = Path("modulos") / f"{nombre_modulo}.py"
        if not ruta.exists():
            info["estado"] = "no_existe"
            resultados[nombre_visible] = info
            continue

        try:
            modulo = importlib.import_module(f"modulos.{nombre_modulo}")
        except ImportError as e:
            info["estado"] = "error_import"
            info["error"] = f"{type(e).__name__}: {e}\n\n{traceback.format_exc()}"
            info["tipo_error"] = type(e).__name__
            resultados[nombre_visible] = info
            continue
        except Exception as e:
            info["estado"] = "error_import"
            info["error"] = f"{type(e).__name__}: {e}\n\n{traceback.format_exc()}"
            info["tipo_error"] = type(e).__name__
            resultados[nombre_visible] = info
            continue

        if not hasattr(modulo, "render") or not callable(modulo.render):
            info["estado"] = "sin_render"
            resultados[nombre_visible] = info
            continue

        info["estado"] = "ok"
        resultados[nombre_visible] = info

    return resultados