"""
App Base 9 - Interfaz web con Streamlit.
Ejecutar con: streamlit run app.py

Versión 2.7.0 - Matemática Egipcia integrada.
Incluye Geofísica (Fase 15) + Visualización 3D binaural + Matemática Egipcia.
"""

import streamlit as st
import sys
import os
import importlib
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modulos.utils import (
    aplicar_css,
    contar_modulos,
    escanear_modulos,
)
from modulos.sidebar import render_sidebar


# ============================================================
# CONFIGURACIÓN
# ============================================================
st.set_page_config(
    page_title="Motor Base 9",
    page_icon="🔢",
    layout="wide",
    initial_sidebar_state="expanded",
)

import subprocess
import streamlit as st
import sys
import os
import importlib
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modulos.utils import (
    aplicar_css,
    contar_modulos,
    escanear_modulos,
)
from modulos.sidebar import render_sidebar


# ============================================================
# CONFIGURACIÓN
# ============================================================
st.set_page_config(
    page_title="Motor Base 9",
    page_icon="🔢",
    layout="wide",
    initial_sidebar_state="expanded",
)



# ============================================================
# ESTADO DE SESIÓN
# ============================================================
if "historial" not in st.session_state:
    st.session_state.historial = []

if "favoritos" not in st.session_state:
    st.session_state.favoritos = []

if "recientes" not in st.session_state:
    st.session_state.recientes = []

# ============================================================
# MAPA DE MÓDULOS (nombre visible → archivo Python)
# ============================================================
MODULOS_MAP = {
    "🧠 Motor IA": "mod_motor_ia", 
    "🎓 Tutor Matemático IA": "mod_tutor",
    "📖 Documentación": "mod_documentacion",
}

# ============================================================
# ENCABEZADO
# ============================================================
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.title("🔢 Motor Matemático Base 9")
    st.markdown("""
    <div style='text-align: center; font-size: 1.2em; color: #ffd700;'>
    <b>Sistema Helicoidal — Canon NSils</b>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# ESCANEO DE MÓDULOS (una sola vez por sesión)
# ============================================================
if "estado_modulos" not in st.session_state:
    with st.spinner("🔍 Escaneando módulos..."):
        st.session_state.estado_modulos = escanear_modulos(MODULOS_MAP)

estado_modulos = st.session_state.estado_modulos

# ============================================================
# SIDEBAR + MENÚ
# ============================================================
tema_actual, menu = render_sidebar(estado_modulos, MODULOS_MAP)

# ============================================================
# ROUTER ROBUSTO
# ============================================================
if menu not in MODULOS_MAP:
    st.info(f"Módulo '{menu}' no encontrado en el mapa.")
else:
    nombre_modulo = MODULOS_MAP[menu]
    estado = estado_modulos.get(menu, {})

    # Registrar como reciente (sin duplicar)
    if menu in st.session_state.recientes:
        st.session_state.recientes.remove(menu)
    st.session_state.recientes.insert(0, menu)
    st.session_state.recientes = st.session_state.recientes[:5]

    if estado.get("estado") == "no_existe":
        st.warning(f"⚠️ El módulo **{menu}** aún no está implementado.")
        st.info(f"📁 Falta el archivo: `modulos/{nombre_modulo}.py`")
        st.caption("Este módulo aparecerá automáticamente cuando crees el archivo.")

    elif estado.get("estado") == "sin_render":
        st.warning(f"⚠️ El módulo **{menu}** existe pero no tiene función `render()`.")
        st.info(f"📁 Archivo: `modulos/{nombre_modulo}.py`")
        st.caption("Agrega una función `def render(tema_actual): ...` para que funcione.")

    elif estado.get("estado") == "error_import":
        st.error(f"❌ El módulo **{menu}** tiene un error de importación.")
        st.info(f"📁 Archivo: `modulos/{nombre_modulo}.py`")
        st.caption(f"**Tipo:** `{estado.get('tipo_error', 'Error')}`")
        with st.expander("🔍 Ver error completo"):
            st.code(estado.get("error", "Sin detalles"), language="python")

    elif estado.get("estado") == "ok":
        try:
            modulo = importlib.import_module(f"modulos.{nombre_modulo}")
            if hasattr(modulo, "render"):
                # 🔒 La UI NO interfiere: llama a render() tal como está.
                modulo.render(tema_actual)
            else:
                st.warning(f"El módulo '{menu}' no tiene función render()")
        except Exception:
            st.error(f"❌ Error al ejecutar **{menu}**:")
            with st.expander("🔍 Ver traceback completo"):
                st.code(traceback.format_exc(), language="python")

    else:
        st.info(f"Estado desconocido para el módulo '{menu}'.")

# ============================================================
# PIE (COPYRIGHT Y CONTACTO)
# ============================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #aaa; padding: 20px; font-size: 0.9em; line-height: 1.6;'>
    <b style='font-size: 1.1em; color: #ddd;'>Juan Inostroza P.</b><br>
    <b>Motor Matemático Base 9 ©</b> — Todos los derechos reservados.<br>
    <span style='font-size: 0.85em; color: #ff6b6b;'>Prohibida su comercialización y modificación.</span><br><br>
    📧 Contacto: <a href='mailto:contacto@base9.cl' style='color: #4da6ff; text-decoration: none;'>contacto@base9.cl</a><br>
    🌐 Sitio Web: <a href='https://www.base9.cl' target='_blank' style='color: #4da6ff; text-decoration: none;'>www.base9.cl</a><br>
    <i style='font-size: 0.85em; color: #777;'>Canon NSils — Sistema Helicoidal</i>
</div>
""", unsafe_allow_html=True)