"""
Sidebar de la app.

Caracteristicas:
- Categorias colapsables (agrupacion por disciplina).
- Buscador con filtro en vivo.
- Favoritos y recientes al tope.
- Icono de estado por modulo.
- Constantes, historial y diagnostico en expanders.

IMPORTANTE: Este modulo solo presenta informacion.
No calcula, no transforma y no interfiere con el canon.
"""

import streamlit as st
from .utils import aplicar_css, contar_modulos, toggle_favorito
from base9.constantes import PHI9, PI9, THETA9, F0, CS9


# ============================================================
# CATEGORIZACION DE MODULOS
# ============================================================
CATEGORIAS = {

    "🧠 Motor IA": [
        "🧠 Motor IA",
        "🎓 Tutor Matemático IA",
        "📖 Documentación",
    ],

}


# Lista plana de modulos (para busqueda)
MODULOS_DISPONIBLES = []
for _mods in CATEGORIAS.values():
    MODULOS_DISPONIBLES.extend(_mods)


# ============================================================
# ICONOS DE ESTADO
# ============================================================
_ICONOS_ESTADO = {
    "ok": "✅",
    "no_existe": "⭕",
    "sin_render": "⚠️",
    "error_import": "❌",
    "error_runtime": "🔥",
}


def _formatear_modulo(nombre, estado_modulos):
    """Devuelve '✅ Nombre' segun el estado del modulo."""
    info = estado_modulos.get(nombre, {})
    icono = _ICONOS_ESTADO.get(info.get("estado", ""), "•")
    return f"{icono} {nombre}"


def _contar_estados(estado_modulos):
    """Cuenta modulos por estado."""
    conteo = {"ok": 0, "no_existe": 0, "sin_render": 0,
              "error_import": 0, "error_runtime": 0}
    for info in estado_modulos.values():
        e = info.get("estado", "")
        if e in conteo:
            conteo[e] += 1
    return conteo


def _todos_los_modulos():
    """Lista plana de todos los modulos definidos en las categorias."""
    todos = []
    for mods in CATEGORIAS.values():
        todos.extend(mods)
    return todos


def _categoria_de(menu):
    """Devuelve la categoria a la que pertenece un modulo."""
    for cat, mods in CATEGORIAS.items():
        if menu in mods:
            return cat
    return None


# ============================================================
# RENDER PRINCIPAL
# ============================================================
def render_sidebar(estado_modulos=None, modulos_map=None):
    """
    Renderiza el sidebar.

    Args:
        estado_modulos (dict): {nombre: {estado, error, ...}}
        modulos_map (dict): {nombre: archivo_python}

    Returns:
        tuple: (tema_actual, menu_seleccionado)
    """
    if estado_modulos is None:
        estado_modulos = {}

    if "categoria_actual" not in st.session_state:
        st.session_state.categoria_actual = "🏠 Inicio"

    with st.sidebar:
        # ---------------- Encabezado ----------------
        st.markdown("## 🔢 Motor Base 9")
        st.markdown(f"**v2.6.0** · {contar_modulos()} módulos en `base9/`")
        st.markdown("---")

        # ---------------- Tema ----------------
        tema = st.radio(
            "🎨 Tema",
            ["🌙 Oscuro", "☀️ Claro"],
            horizontal=True,
            label_visibility="collapsed",
        )
        tema_actual = "Claro" if tema == "☀️ Claro" else "Oscuro"
        aplicar_css(tema_actual)

        st.markdown("---")

        # ---------------- Buscador ----------------
        busqueda = st.text_input(
            "🔍 Buscar módulo",
            "",
            placeholder="Ej: trigonometría",
        )

        # ---------------- Modo de navegacion ----------------
        if busqueda:
            # Modo busqueda: lista plana filtrada
            todos = _todos_los_modulos()
            filtrados = [m for m in todos if busqueda.lower() in m.lower()]
            if not filtrados:
                st.warning("Sin resultados.")
                filtrados = todos

            menu = st.selectbox(
                "📄 Resultados",
                filtrados,
                format_func=lambda m: _formatear_modulo(m, estado_modulos),
                key="sb_busqueda",
            )
        else:
            # Modo categoria + modulo
            cats = list(CATEGORIAS.keys())
            idx = cats.index(st.session_state.categoria_actual) \
                if st.session_state.categoria_actual in cats else 0

            categoria = st.selectbox(
                "📂 Categoría",
                cats,
                index=idx,
                key="sb_categoria",
            )
            st.session_state.categoria_actual = categoria

            modulos_cat = CATEGORIAS.get(categoria, [])
            if not modulos_cat:
                st.info("Sin módulos en esta categoría.")
                menu = None
            else:
                menu = st.selectbox(
                    "📄 Módulo",
                    modulos_cat,
                    format_func=lambda m: _formatear_modulo(m, estado_modulos),
                    key=f"sb_modulo_{categoria}",
                )

        # ---------------- Acciones rapidas ----------------
        if menu:
            col_a, col_b = st.columns(2)
            with col_a:
                if st.button("⭐ Favorito", use_container_width=True):
                    toggle_favorito(menu)
                    st.rerun()
            with col_b:
                if st.button("🔄 Reescanear", use_container_width=True):
                    if "estado_modulos" in st.session_state:
                        del st.session_state.estado_modulos
                    st.rerun()

        # ---------------- Favoritos ----------------
        if st.session_state.favoritos:
            with st.expander(
                f"⭐ Favoritos ({len(st.session_state.favoritos)})",
                expanded=False,
            ):
                for fav in st.session_state.favoritos:
                    st.markdown(f"- {fav}")

        # ---------------- Recientes ----------------
        if st.session_state.get("recientes"):
            with st.expander(
                f"🕐 Recientes ({len(st.session_state.recientes)})",
                expanded=False,
            ):
                for r in st.session_state.recientes:
                    st.markdown(f"- {r}")

        # ---------------- Constantes ----------------
        with st.expander("📐 Constantes clave", expanded=False):
            st.markdown(f"""
            - φ₉ = {PHI9}
            - π₉ = {PI9}
            - f₀ = 81/2 {float(F0)} Hz
            - c_s,9 = 420₉m/s {CS9} m/s
            - Θ₉ = {THETA9}°
            """)


        # ---------------- Historial ----------------
        if st.session_state.historial:
            with st.expander(
                f"📜 Historial ({len(st.session_state.historial)})",
                expanded=False,
            ):
                for entry in st.session_state.historial[:10]:
                    st.markdown(
                        f"`{entry['timestamp']}` — {entry['modulo']}"
                    )

        # ---------------- Diagnostico ----------------
        with st.expander("📊 Estado de módulos", expanded=False):
            conteo = _contar_estados(estado_modulos)
            c1, c2 = st.columns(2)
            with c1:
                st.metric("✅ OK", conteo["ok"])
                st.metric("⭕ No existen", conteo["no_existe"])
                st.metric("⚠️ Sin render", conteo["sin_render"])
            with c2:
                st.metric("❌ Error import", conteo["error_import"])
                st.metric("🔥 Error runtime", conteo["error_runtime"])

        # ---------------- Pie ----------------
        st.markdown("---")
        st.caption("Motor Base 9 · Canon NSils")

    return tema_actual, menu