"""
Módulo Tutor Matemático IA - Interfaz Streamlit.

Expone el Tutor del motor IA (explicador + razonador + deductor)
en una interfaz web.

Diseño dual:
    - Modo niño/principiante (por defecto): lenguaje simple.
    - Modo científico (expander): notación formal.

Ejecuta el Tutor sin exponer su complejidad. Toda la lógica
de razonamiento está en motor_base9_ia.nucleo.tutor.
"""
import streamlit as st
from fractions import Fraction

# Importar el Tutor (puede fallar si el motor IA no está disponible)
try:
    from motor_base9_ia.nucleo.tutor import Tutor
    from motor_base9_ia.nucleo.explicador import (
        NIVEL_MINIMO, NIVEL_BREVE, NIVEL_FORMAL,
        NIVEL_TUTORIAL, NIVEL_NINO, NIVELES,
    )
    MOTOR_IA_DISPONIBLE = True
except ImportError as e:
    MOTOR_IA_DISPONIBLE = False
    ERROR_IMPORT = str(e)


# ============================================================
# EJEMPLOS RÁPIDOS
# ============================================================

EJEMPLOS = [
    ("Axioma fundacional", "PI9 = PHI9 ** 2"),
    ("Relación de conjugación", "PHI9 * PSI9 = T9"),
    ("Discriminante", "DELTA9 = PHI9 - PSI9"),
    ("Suma de conjugados", "PHI9 + PSI9 = 283/144"),
    ("Identidad pitagórica", "sin9(36) ** 2 + cos9(36) ** 2 = 80/81"),
    ("Proposición falsa", "PHI9 * PSI9 = 1"),
]


# ============================================================
# INICIALIZACIÓN
# ============================================================

@st.cache_resource
def _obtener_tutor():
    """Instancia única del Tutor (cache_resource)."""
    return Tutor(verbose=False)


# ============================================================
# RENDER
# ============================================================

def render(tema_actual):
    st.markdown("## 🎓 Tutor Matemático IA")
    st.markdown(
        "Pregunta al motor IA sobre el canon Base 9. "
        "El tutor **explica**, **razona** y **deduce** paso a paso."
    )

    # ---- Verificar disponibilidad del motor IA ----
    if not MOTOR_IA_DISPONIBLE:
        st.error("❌ El motor IA no está disponible.")
        with st.expander("Ver detalles del error"):
            st.code(ERROR_IMPORT, language="python")
        st.info(
            "Verifica que `motor_base9_ia/` esté en el path y que "
            "`motor_base9_ia/nucleo/tutor.py` exista."
        )
        return

    # ---- Instrucciones rápidas (modo niño) ----
    with st.expander("📖 ¿Cómo se usa?", expanded=False):
        st.markdown("""
        ### 🌱 Para principiantes

        Escribe una **pregunta** y presiona Enter. Puedes usar:

        - `¿es verdad que X?`  → El tutor verifica.
        - `explícame X`        → El tutor explica con detalle.
        - `razona X`           → El tutor muestra el razonamiento.
        - `demuestra X`        → El tutor construye una demostración.

        Si escribes solo `X` (sin verbo), el tutor usará el modo
        más completo (deducir).

        ### 🔬 Para científicos

        El tutor acepta tres notaciones:

        - **Unicode**: `φ₉`, `ψ₉`, `π₉`, `T₉`, ...
        - **ASCII mayúsculas**: `PHI9`, `PSI9`, `PI9`, `T9`, ...
        - **ASCII minúsculas**: `phi9`, `psi9`, `pi9`, `t9`, ...

        Todos los valores son `Fraction` exactos. Cero `float`, cero error.
        """)

    # ---- Input principal ----
    st.markdown("---")

    col_input, col_nivel = st.columns([3, 1])
    with col_input:
        pregunta = st.text_input(
            "🎤 Escribe tu pregunta",
            value="",
            placeholder="Ej: ¿es verdad que PHI9 * PSI9 = T9?",
            key="tutor_input",
        )
    with col_nivel:
        nivel_explicacion = st.selectbox(
            "📚 Nivel al explicar",
            options=NIVELES,
            index=NIVELES.index(NIVEL_TUTORIAL),
            key="tutor_nivel",
        )

    # ---- Botones de ejemplos ----
    st.markdown("**⚡ Ejemplos rápidos**")
    cols = st.columns(len(EJEMPLOS))
    ejemplo_seleccionado = None
    for i, (etiqueta, propuesta) in enumerate(EJEMPLOS):
        with cols[i]:
            if st.button(etiqueta, key=f"tutor_ej_{i}", use_container_width=True):
                ejemplo_seleccionado = propuesta

    if ejemplo_seleccionado:
        pregunta = ejemplo_seleccionado

    # ---- Procesar la pregunta ----
    st.markdown("---")

    if not pregunta.strip():
        st.info("💡 Escribe una pregunta arriba o haz clic en un ejemplo.")
        return

    # Obtener tutor (cacheado)
    try:
        tutor = _obtener_tutor()
    except Exception as e:
        st.error(f"❌ Error al crear el Tutor: {e}")
        return

    # Ejecutar la pregunta
    with st.spinner("🧠 Razonando..."):
        try:
            # ¿Pregunta con verbo específico?
            if _tiene_verbo_explicito(pregunta):
                resultado = tutor.preguntar(pregunta, mostrar=False)
                tipo_respuesta = "auto"
            else:
                # Sin verbo: usar explicador con el nivel elegido
                resultado = tutor.explicar(pregunta, nivel=nivel_explicacion)
                tipo_respuesta = "explicacion"

        except Exception as e:
            st.error(f"❌ Error al procesar la pregunta: {e}")
            with st.expander("🔍 Ver traceback"):
                import traceback as tb
                st.code(tb.format_exc(), language="python")
            return

    # ---- Mostrar resultado ----
    _mostrar_resultado(resultado, tipo_respuesta, tema_actual)


# ============================================================
# HELPERS DE INTERFAZ
# ============================================================

def _tiene_verbo_explicito(texto):
    """Detecta si el texto contiene un verbo explícito."""
    texto_lower = texto.lower()
    verbos = [
        "es verdad", "verifica", "verificar",
        "explica", "explícame", "explicame",
        "razona", "razonar", "por qué", "porque",
        "demuestra", "demostrar", "prueba", "deduce",
    ]
    return any(v in texto_lower for v in verbos)


def _mostrar_resultado(resultado, tipo, tema_actual):
    """Formatea el resultado del tutor para Streamlit."""

    texto = resultado.texto()
    resultado_bool = getattr(resultado, "resultado", None)

    # ---- Indicador visual de estado ----
    if resultado_bool is True:
        st.success("✅ **Verdadero / Demostrado**")
    elif resultado_bool is False:
        st.error("❌ **Falso / No demostrado**")
    else:
        st.info("ℹ️ **Resultado**")

    # ---- Texto completo formateado ----
    st.code(texto, language=None)

    # ---- Detalles específicos según tipo ----
    if hasattr(resultado, "axiomas_usados") and resultado.axiomas_usados:
        with st.expander("📖 Axiomas usados"):
            for sim in resultado.axiomas_usados:
                st.markdown(f"- **{sim}**")

    if hasattr(resultado, "lemas_intermedios") and resultado.lemas_intermedios:
        with st.expander("🔍 Lemas descubiertos"):
            for lema in resultado.lemas_intermedios:
                st.markdown(f"- {lema}")

    if hasattr(resultado, "errores_detectados") and resultado.errores_detectados:
        with st.expander("⚠️ Observaciones pedagógicas"):
            for err in resultado.errores_detectados:
                st.warning(err)


# ============================================================
# EXPORTS
# ============================================================

__all__ = ["render"]