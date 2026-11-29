"""
Módulo Documentación del Motor Base 9.
"""
import os
import streamlit as st
from base9.constantes import PHI9, PI9, THETA9, F0, CS9, C9, E9, T9, U9, N09


def render(tema_actual):
    st.markdown("## 📖 Documentación del Motor Base 9")

    seccion = st.selectbox(
        "Selecciona una sección",
        ["📚 Introducción", "🔢 Constantes", "❓ FAQ", "📄 Tratados (PDF)"],
        key="doc_seccion"
    )
    st.markdown("---")

    if seccion == "📚 Introducción":
        st.markdown("""
        ### 🌟 ¿Qué es el Sistema Base 9 Helicoidal?

        Canon matemático alternativo al sistema euclidiano. 
        Reformula las Matemáticas bajo nuevos axiomas y teoremas lógicos y coherentes.

        ### 📜 Fundamentos

        1. **Papiro Rhind** (1650 a.C.) — π₉ = 256/81
        2. **Matriz frecuencial** — 6 octavas cromáticas, Nota MI (E) = 40.5 Hz
        3. **Espiral logarítmica** — r(θ) = r₀ · φ₉^(θ/36)

        ### ⚠️ Regla fundamental

        > **Base 9 y Base 10 NO se mezclan.**

        ### 🎯 Diferencias clave

        | Aspecto | Base 10 | Base 9 |
        |---------|---------|--------|
        | φ | 1.618... | 16/9 |
        | π | 3.14159... | 256/81 |
        | e | 2.71828... | 9 |
        | Ángulo | 360° | 324° |
        """)

    elif seccion == "🔢 Constantes":
        st.markdown("### 🔢 Constantes Fundamentales")

        st.markdown(f"""
        | Constante | Valor | Descripción |
        |-----------|-------|-------------|
        | φ₉ | {PHI9} | Razón áurea |
        | π₉ | {PI9} | π = φ₉² |
        | e₉ | {E9} | Constante exponencial |
        | T₉ | {T9} | Constante temporal |
        | N₀₉ | {N09} | Normalización |
        | f₀ | 81/2 = {float(F0)} Hz | Frecuencia fundamental |
        | c_s,9 | 420₉ m/s = {CS9} m/s | Velocidad sonido |
        | c₉ | {C9} | Velocidad luz |
        | u₉ | {U9}° | Unidad angular |
        | Θ₉ | {THETA9}° | Círculo pleno |
        """)

    elif seccion == "❓ FAQ":
        st.markdown("### ❓ Preguntas Frecuentes")

        with st.expander("🔢 ¿Por qué Base 9?"):
            st.markdown("""
            Porque el canon se funda en la **matriz frecuencial** basado en raiz nonaria y en el
            **Papiro Rhind** (reducción 9 → 1/9). Sistema modular nonario
            """)

        with st.expander("🔀 ¿Se puede mezclar con Base 10?"):
            st.markdown("**No.** Los sistemas son independientes.")

        with st.expander("🌀 ¿Qué es φ₉?"):
            st.markdown("La razón áurea helicoidal: **φ₉ = 16/9 ≈ 1.7₉ =1.7778 Base 10**")

        with st.expander("📐 ¿Qué es π₉?"):
            st.markdown("El π helicoidal: **π₉ = 256/81 ≈ 3.14₉ = 3.1605 Base 10**")

        with st.expander("🎵 ¿Por qué f₀ = 40.5 Hz?"):
            st.markdown("Porque es la nota **MI**, (81/2) el eje de la matriz.")

        with st.expander("⭕ ¿Qué es el círculo pleno?"):
            st.markdown("**Θ₉ = 324°** (9 × 36°), no 360°. Sistema reticular de paso discreto")

    # ============================================================
    # NUEVA SECCIÓN: TRATADOS (PDF)
    # ============================================================
    elif seccion == "📄 Tratados (PDF)":
        st.markdown("### 📄 Biblioteca de Tratados del Canon NSils")
        st.caption("Selecciona una colección y un tratado para leer su documentación oficial en PDF.")

        # Ruta base del proyecto (subiendo un nivel desde modulos/)
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        colecciones = {
            "🇪🇸 Español (docs/tratados)": os.path.join(base_dir, "docs", "tratados"),
            "🇬🇧 English (docs/TREATISE ENGLISH)": os.path.join(base_dir, "docs", "TREATISE ENGLISH"),
        }

        coleccion_sel = st.selectbox(
            "Selecciona una colección / idioma:",
            options=list(colecciones.keys()),
            key="doc_coleccion_pdf",
        )
        docs_dir = colecciones[coleccion_sel]

        if not os.path.exists(docs_dir):
            st.warning("⚠️ No se encontró la carpeta de tratados seleccionada.")
            st.info(f"📁 Ruta esperada: `{docs_dir}`")
            return

        # Buscar todos los archivos PDF (incluyendo subcarpetas)
        pdfs_relativos = []
        try:
            for raiz, _, archivos in os.walk(docs_dir):
                for nombre in archivos:
                    if nombre.lower().endswith(".pdf"):
                        ruta_completa = os.path.join(raiz, nombre)
                        ruta_rel = os.path.relpath(ruta_completa, docs_dir)
                        pdfs_relativos.append(ruta_rel)
        except Exception as e:
            st.error(f"Error al leer la carpeta: {e}")
            return

        if not pdfs_relativos:
            st.warning(f"⚠️ No hay archivos PDF en `{docs_dir}`.")
            return

        pdfs_relativos.sort(key=lambda s: s.lower())

        def formatear_pdf(rel_path: str) -> str:
            sin_ext = rel_path[:-4] if rel_path.lower().endswith(".pdf") else rel_path
            partes = sin_ext.replace("\\", "/").split("/")
            if len(partes) > 1:
                sub = partes[0].replace("_", " ")
                titulo = partes[-1].replace("_", " ")
                return f"[{sub}] {titulo}"
            return partes[-1].replace("_", " ").title()

        seleccion = st.selectbox(
            "Selecciona un tratado:",
            options=pdfs_relativos,
            format_func=formatear_pdf,
            key="doc_tratado_pdf",
        )

        # Ruta completa del archivo seleccionado
        archivo_seleccionado = os.path.join(docs_dir, seleccion)

        st.markdown(f"#### 📖 Leyendo: {formatear_pdf(seleccion)}")
        st.markdown("---")

        # Mostrar el PDF con el visor nativo de Streamlit
        try:
            st.pdf(archivo_seleccionado, height=800)
        except Exception as e:
            st.error(f"❌ Error al cargar el PDF: {e}")
            st.info("Asegúrate de tener instalado `streamlit[pdf]` en tu entorno.")

    st.markdown("---")
    st.caption("📖 Documentación — v2.7.0 — Canon NSils")
