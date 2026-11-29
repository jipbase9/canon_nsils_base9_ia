# -*- coding: utf-8 -*-
"""
Interfaz Streamlit del motor IA.

Módulo de la app que expone el motor IA como pestaña.

REGLA FUNDAMENTAL:
    - El núcleo del motor usa Fraction puro.
    - Solo la presentación usa float (para Plotly).

Fases integradas:
    - Fase 5: UI básica (verificar, demostrar, axiomas, teoremas)
    - Fase 6: Gráficos + Historial
    - Fase 7: Descubridor de patrones
    - Fase 8: Promoción a teoremas aprendidos
"""
import streamlit as st
from fractions import Fraction
from datetime import datetime


# ============================================================
# ESTADO DE SESIÓN
# ============================================================

def _init_estado():
    """Inicializa el estado de la sesión."""
    if "ia_historial" not in st.session_state:
        st.session_state.ia_historial = []
    if "ia_input_verificar" not in st.session_state:
        st.session_state.ia_input_verificar = ""
    if "ia_input_demostrar" not in st.session_state:
        st.session_state.ia_input_demostrar = ""
    if "ia_descubrimiento" not in st.session_state:
        st.session_state.ia_descubrimiento = None


# ============================================================
# RENDER PRINCIPAL
# ============================================================

def render(tema_actual="Oscuro"):
    """
    Renderiza la interfaz del motor IA.

    Args:
        tema_actual (str): "Oscuro" o "Claro"
    """
    _init_estado()

    # ============================================================
    # ENCABEZADO
    # ============================================================
    st.markdown("## 🧠 Motor IA — Canon Base 9")
    st.markdown("""
    **Sistema de razonamiento matemático** que piensa en Fraction puro
    y verifica proposiciones del canon usando los operadores
    helicoidales (⊕⊖⊗⊙).

    - ✅ Verificador multi-estrategia
    - ✅ Demostrador paso a paso
    - ✅ Descubridor de patrones
    - ✅ Promotor de teoremas aprendidos
    - ✅ Núcleo en Fraction puro (cero float)
    """)

    st.markdown("---")

    # ============================================================
    # TABS
    # ============================================================
    tabs = st.tabs([
        "🔍 Verificar",
        "📐 Demostrar",
        "🔎 Descubrir",
        "📚 Axiomas",
        "📖 Teoremas",
        "📊 Gráficos",
        "📜 Historial",
    ])

    with tabs[0]:
        _tab_verificar()

    with tabs[1]:
        _tab_demostrar()

    with tabs[2]:
        _tab_descubrir()

    with tabs[3]:
        _tab_axiomas()

    with tabs[4]:
        _tab_teoremas()

    with tabs[5]:
        _tab_graficos()

    with tabs[6]:
        _tab_historial()


# ============================================================
# TAB 1: VERIFICAR
# ============================================================

def _tab_verificar():
    """Tab de verificación."""
    st.markdown("### 🔍 Verificar Proposición")
    st.caption("Escribe una proposición del canon. Ejemplos: "
               "`π₉ = φ₉ ** 2`, `φ₉ * ψ₉ = T₉`, `f₀ = e₉ ** 2 / 2`")

    col1, col2 = st.columns([4, 1])

    with col1:
        proposicion = st.text_input(
            "Proposición",
            value=st.session_state.ia_input_verificar,
            placeholder="π₉ = φ₉ ** 2",
            key="input_verificar",
            label_visibility="collapsed",
        )

    with col2:
        verificar_btn = st.button(
            "🔍 Verificar",
            use_container_width=True,
            key="btn_verificar",
        )

    # Ejemplos rápidos
    st.markdown("**Ejemplos rápidos:**")
    ejemplos = [
        "π₉ = φ₉ ** 2",
        "φ₉ * ψ₉ = T₉",
        "f₀ = e₉ ** 2 / 2",
        "N₀₉ = e₉ / 10",
        "Θ₉ = 324",
        "π₉ = 3",
    ]
    cols = st.columns(len(ejemplos))
    for i, ej in enumerate(ejemplos):
        with cols[i]:
            if st.button(ej, key=f"ej_{i}", use_container_width=True):
                st.session_state.ia_input_verificar = ej
                st.rerun()

    # Ejecutar verificación
    if verificar_btn and proposicion:
        _ejecutar_verificacion(proposicion)


def _ejecutar_verificacion(proposicion):
    """Ejecuta la verificación y muestra el resultado."""
    try:
        from ..nucleo import verificar

        with st.spinner("Verificando..."):
            resultado = verificar(proposicion)

        # Mostrar resultado
        st.markdown("---")
        if resultado.resultado:
            st.success(f"✅ **VERDADERO**")
        else:
            st.error(f"❌ **FALSO**")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Estrategia", resultado.estrategia)
        with col2:
            if resultado.valor_izq is not None:
                st.metric("Valor izq", str(resultado.valor_izq))
        with col3:
            if resultado.valor_der is not None:
                st.metric("Valor der", str(resultado.valor_der))

        # Detalles
        with st.expander("🔍 Detalles"):
            st.json({
                "proposicion": proposicion,
                "resultado": resultado.resultado,
                "estrategia": resultado.estrategia,
                "valor_izq": str(resultado.valor_izq) if resultado.valor_izq else None,
                "valor_der": str(resultado.valor_der) if resultado.valor_der else None,
                "error": resultado.error,
            })

        # Guardar en historial
        _agregar_historial("verificar", proposicion, resultado.resultado)

    except Exception as e:
        st.error(f"❌ Error: {e}")


# ============================================================
# TAB 2: DEMOSTRAR
# ============================================================

def _tab_demostrar():
    """Tab de demostración."""
    st.markdown("### 📐 Demostrar Proposición")
    st.caption("El motor genera una demostración paso a paso "
               "con justificación de cada paso.")

    col1, col2 = st.columns([4, 1])

    with col1:
        proposicion = st.text_input(
            "Proposición a demostrar",
            value=st.session_state.ia_input_demostrar,
            placeholder="π₉ = φ₉ ** 2",
            key="input_demostrar",
            label_visibility="collapsed",
        )

    with col2:
        demostrar_btn = st.button(
            "📐 Demostrar",
            use_container_width=True,
            key="btn_demostrar",
        )

    if demostrar_btn and proposicion:
        _ejecutar_demostracion(proposicion)


def _ejecutar_demostracion(proposicion):
    """Ejecuta la demostración y la muestra."""
    try:
        from ..nucleo import demostrar

        with st.spinner("Generando demostración..."):
            dem = demostrar(proposicion)

        st.markdown("---")
        st.markdown(f"#### Demostración: `{proposicion}`")

        # Pasos en cards
        for paso in dem.pasos:
            with st.container():
                col1, col2 = st.columns([0.5, 9.5])
                with col1:
                    st.markdown(f"**{paso.numero}.**")
                with col2:
                    st.markdown(f"{paso.enunciado}")
                    st.caption(f"_{paso.justificacion}_")

        # Resultado final
        st.markdown("---")
        if dem.resultado:
            st.success(f"✅ **Q.E.D.** — Demostrado por: **{dem.metodo}**")
        else:
            st.error(f"❌ **NO DEMOSTRADO**")

        # Guardar en historial
        _agregar_historial("demostrar", proposicion, dem.resultado)

    except Exception as e:
        st.error(f"❌ Error: {e}")


# ============================================================
# TAB 3: DESCUBRIR
# ============================================================

def _tab_descubrir():
    """Tab del descubridor de patrones."""
    st.markdown("### 🔎 Descubridor de Patrones")
    st.markdown("""
    El motor explora **automáticamente** todas las combinaciones
    de constantes del canon y descubre nuevas relaciones:

    - **Exploración binaria**: `a op b` para todos los pares
    - **Búsqueda de igualdades**: expresiones que dan el mismo resultado
    - **Búsqueda de constantes**: combinaciones que dan otra constante
    - **Búsqueda de potencias**: `a ** n = b`
    """)

    st.markdown("---")

    # Botones de acción
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("🔎 Descubrir patrones", use_container_width=True,
                      key="btn_descubrir"):
            _ejecutar_descubrimiento()

    with col2:
        if st.button("📚 Promover a teoremas", use_container_width=True,
                      key="btn_promover"):
            _ejecutar_promocion()

    with col3:
        if st.button("🗑️ Limpiar resultados", use_container_width=True,
                      key="btn_limpiar_desc"):
            st.session_state.ia_descubrimiento = None
            st.rerun()

    # Estado
    if st.session_state.ia_descubrimiento:
        st.success("✅ Hay resultados de descubrimiento")
    else:
        st.info("ℹ️ Sin resultados todavía")

    # Mostrar resultados
    if st.session_state.ia_descubrimiento is not None:
        _mostrar_descubrimiento()

    # Mostrar teoremas aprendidos
    _mostrar_teoremas_aprendidos()


def _ejecutar_descubrimiento():
    """Ejecuta el descubrimiento."""
    try:
        from ..nucleo import DescubridorCanonico

        with st.spinner("🔍 Explorando el canon... (puede tardar unos segundos)"):
            d = DescubridorCanonico()
            d.descubrir()

        st.session_state.ia_descubrimiento = d
        st.success(f"✅ Descubrimiento completo")
        st.rerun()

    except Exception as e:
        st.error(f"❌ Error: {e}")
        import traceback
        with st.expander("🔍 Ver traceback"):
            st.code(traceback.format_exc())


def _ejecutar_promocion():
    """Ejecuta la promoción de conjeturas a teoremas."""
    if st.session_state.ia_descubrimiento is None:
        st.warning("⚠️ Primero debes ejecutar 'Descubrir patrones'")
        return

    try:
        from ..nucleo import promover, INTERES_MEDIO
        from ..conocimiento.teoremas_aprendidos import obtener_base

        with st.spinner("📚 Promoviendo conjeturas a teoremas..."):
            conjeturas = st.session_state.ia_descubrimiento.libro.obtener_verificadas()
            nuevos = promover(conjeturas, min_interes=INTERES_MEDIO)

        st.success(f"✅ {len(nuevos)} teoremas promovidos")
        st.rerun()

    except Exception as e:
        st.error(f"❌ Error: {e}")
        import traceback
        with st.expander("🔍 Ver traceback"):
            st.code(traceback.format_exc())


def _mostrar_descubrimiento():
    """Muestra los resultados del descubrimiento."""
    d = st.session_state.ia_descubrimiento

    st.markdown("---")
    st.markdown("#### 📊 Resultados del descubrimiento")

    # Métricas
    conteo = d.libro.contar()
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total", conteo["total"])
    with col2:
        st.metric("Verificadas", conteo["verificadas"])
    with col3:
        st.metric("Refutadas", conteo["refutadas"])
    with col4:
        st.metric("Patrones", len([p for p, l in d.patrones.items() if l]))

    # Patrones
    st.markdown("---")
    st.markdown("#### 🎯 Patrones detectados")

    patrones_data = []
    for patron, lista in d.patrones.items():
        if lista:
            patrones_data.append({
                "Patrón": patron,
                "Conjeturas": len(lista),
            })

    if patrones_data:
        st.dataframe(patrones_data, use_container_width=True, hide_index=True)

    # Conjeturas verificadas
    st.markdown("---")
    st.markdown("#### ✅ Conjeturas verificadas")

    verificadas = d.libro.obtener_verificadas()
    st.markdown(f"**Total:** {len(verificadas)} conjeturas")

    with st.expander(f"Ver todas ({len(verificadas)})", expanded=False):
        for i, c in enumerate(verificadas[:100], 1):
            st.markdown(f"`{i:3}. {c.enunciado}`")

        if len(verificadas) > 100:
            st.caption(f"... y {len(verificadas) - 100} más")

    # Refutadas
    if d.libro.obtener_refutadas():
        st.markdown("---")
        st.markdown("#### ❌ Conjeturas refutadas")
        refutadas = d.libro.obtener_refutadas()
        st.markdown(f"**Total:** {len(refutadas)} conjeturas")

        with st.expander(f"Ver todas ({len(refutadas)})", expanded=False):
            for i, c in enumerate(refutadas[:50], 1):
                st.markdown(f"`{i:3}. {c.enunciado}`")


def _mostrar_teoremas_aprendidos():
    """Muestra los teoremas aprendidos."""
    try:
        from ..conocimiento.teoremas_aprendidos import obtener_base

        base = obtener_base()
        total = base.contar()

        if total == 0:
            st.markdown("---")
            st.markdown("#### 📚 Teoremas Aprendidos")
            st.info("No hay teoremas aprendidos todavía. "
                    "Usa el botón **Promover a teoremas**.")
            return

        st.markdown("---")
        st.markdown("#### 📚 Teoremas Aprendidos")
        st.markdown(f"**Total:** {total} teoremas persistidos")

        # Filtros
        col1, col2 = st.columns([2, 1])
        with col1:
            busqueda = st.text_input(
                "🔍 Buscar teorema aprendido",
                "",
                placeholder="Ej: φ₉, π₉...",
                key="buscar_teorema_aprendido",
            )
        with col2:
            categorias = ["Todas"] + base.categorias()
            cat_sel = st.selectbox(
                "Categoría",
                categorias,
                key="cat_teorema_aprendido",
            )

        # Listar
        nombres = base.listar()
        filtrados = []
        for nombre in nombres:
            t = base.obtener(nombre)
            if cat_sel != "Todas" and t.categoria != cat_sel:
                continue
            if busqueda and busqueda.lower() not in t.enunciado.lower():
                continue
            filtrados.append(t)

        st.markdown(f"**{len(filtrados)} teoremas encontrados**")

        # Mostrar
        with st.expander(f"Ver todos ({len(filtrados)})", expanded=False):
            for i, t in enumerate(filtrados[:100], 1):
                st.markdown(f"`{i:3}. {t.enunciado}`")
            if len(filtrados) > 100:
                st.caption(f"... y {len(filtrados) - 100} más")

        # Botón de limpiar
        if st.button("🗑️ Limpiar teoremas aprendidos", key="limpiar_aprendidos"):
            base.limpiar()
            base.guardar()
            st.success("✅ Teoremas aprendidos eliminados")
            st.rerun()

    except Exception as e:
        st.error(f"❌ Error: {e}")


# ============================================================
# TAB 4: AXIOMAS
# ============================================================

def _tab_axiomas():
    """Tab de axiomas."""
    st.markdown("### 📚 Axiomas del Canon")
    st.caption("Constantes fundamentales del sistema Base 9. "
               "TODOS los valores son Fraction puro.")

    try:
        from ..conocimiento.axiomas import AXIOMAS, categorias

        # Filtros
        col1, col2 = st.columns([2, 1])
        with col1:
            busqueda = st.text_input(
                "🔍 Buscar axioma",
                "",
                placeholder="Ej: PHI9, φ₉, pi...",
                key="buscar_axioma",
            )
        with col2:
            cat_seleccionada = st.selectbox(
                "Categoría",
                ["Todas"] + list(categorias()),
                key="cat_axioma",
            )

        # Filtrar
        axiomas_filtrados = {}
        for simbolo, info in AXIOMAS.items():
            if cat_seleccionada != "Todas" and info["categoria"] != cat_seleccionada:
                continue
            if busqueda:
                busqueda_lower = busqueda.lower()
                if (busqueda_lower not in simbolo.lower() and
                    busqueda_lower not in info["simbolo"].lower() and
                    not any(busqueda_lower in a.lower() for a in info["alias"])):
                    continue
            axiomas_filtrados[simbolo] = info

        st.markdown(f"**{len(axiomas_filtrados)} axiomas encontrados**")

        # Tabla
        tabla = []
        for simbolo, info in axiomas_filtrados.items():
            tabla.append({
                "Símbolo": info["simbolo"],
                "Alias": ", ".join(info["alias"][:2]),
                "Valor": str(info["valor"]),
                "Decimal": f"{float(info['valor']):.6f}",
                "Categoría": info["categoria"],
                "Descripción": info["descripcion"],
            })

        st.dataframe(tabla, use_container_width=True, hide_index=True)

    except Exception as e:
        st.error(f"❌ Error: {e}")


# ============================================================
# TAB 5: TEOREMAS
# ============================================================

def _tab_teoremas():
    """Tab de teoremas."""
    st.markdown("### 📖 Teoremas del Canon")
    st.caption("Teoremas verificados con los 2300+ tests del canon.")

    try:
        from ..conocimiento.teoremas import TEOREMAS, categorias

        # Filtros
        col1, col2 = st.columns([2, 1])
        with col1:
            busqueda = st.text_input(
                "🔍 Buscar teorema",
                "",
                placeholder="Ej: pitagórica, pi9, φ₉...",
                key="buscar_teorema",
            )
        with col2:
            cat_seleccionada = st.selectbox(
                "Categoría",
                ["Todas"] + list(categorias()),
                key="cat_teorema",
            )

        # Filtrar
        teoremas_filtrados = {}
        for nombre, info in TEOREMAS.items():
            if cat_seleccionada != "Todas" and info["categoria"] != cat_seleccionada:
                continue
            if busqueda and busqueda.lower() not in info["nombre"].lower():
                continue
            teoremas_filtrados[nombre] = info

        st.markdown(f"**{len(teoremas_filtrados)} teoremas encontrados**")

        # Mostrar teoremas
        for nombre, info in teoremas_filtrados.items():
            with st.expander(f"📐 {info['nombre']}"):
                st.markdown(f"**Categoría:** {info['categoria']}")

                col1, col2 = st.columns(2)
                with col1:
                    if st.button(f"📐 Ver demostración", key=f"dem_{nombre}",
                                  use_container_width=True):
                        st.session_state.ia_input_demostrar = info["nombre"]
                        st.success(f"Ve a la pestaña **Demostrar** y pulsa el botón")
                with col2:
                    if st.button(f"🔍 Verificar", key=f"ver_{nombre}",
                                  use_container_width=True):
                        st.session_state.ia_input_verificar = info["nombre"]
                        st.success(f"Ve a la pestaña **Verificar** y pulsa el botón")

                st.markdown("**Pasos:**")
                for i, paso in enumerate(info["pasos"], 1):
                    st.markdown(f"  {i}. {paso}")

    except Exception as e:
        st.error(f"❌ Error: {e}")


# ============================================================
# TAB 6: GRÁFICOS
# ============================================================

def _tab_graficos():
    """Tab de gráficos."""
    st.markdown("### 📊 Gráficos del Canon")
    st.caption("Visualizaciones interactivas. "
               "Los valores decimales son solo para presentación.")

    try:
        from . import graficos

        # Selector de gráfico
        tipo = st.selectbox(
            "Selecciona un gráfico",
            [
                "📊 Constantes del Canon",
                "🕸️ Relaciones entre Constantes",
                "🥧 Teoremas por Categoría",
                "📈 Histograma de Valores",
            ],
            key="grafico_sel",
        )

        if tipo == "📊 Constantes del Canon":
            fig = graficos.grafico_constantes_canon()
            st.plotly_chart(fig, use_container_width=True, key="graf_constantes")

        elif tipo == "🕸️ Relaciones entre Constantes":
            fig = graficos.grafico_relaciones()
            st.plotly_chart(fig, use_container_width=True, key="graf_relaciones")

        elif tipo == "🥧 Teoremas por Categoría":
            fig = graficos.grafico_teoremas_por_categoria()
            st.plotly_chart(fig, use_container_width=True, key="graf_teoremas")

        elif tipo == "📈 Histograma de Valores":
            fig = graficos.grafico_histograma_constantes()
            st.plotly_chart(fig, use_container_width=True, key="graf_hist")

    except Exception as e:
        st.error(f"❌ Error: {e}")


# ============================================================
# TAB 7: HISTORIAL
# ============================================================

def _tab_historial():
    """Tab de historial."""
    st.markdown("### 📜 Historial de Consultas")
    st.caption("Historial de verificaciones y demostraciones de esta sesión.")

    historial = st.session_state.ia_historial

    if not historial:
        st.info("No hay consultas todavía. Ve a **Verificar** o **Demostrar**.")
        return

    # Botón de limpiar
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("🗑️ Limpiar historial", use_container_width=True):
            st.session_state.ia_historial = []
            st.rerun()

    # Tabla
    tabla = []
    for item in reversed(historial):
        tabla.append({
            "Timestamp": item["timestamp"],
            "Acción": item["accion"],
            "Proposición": item["proposicion"],
            "Resultado": "✅" if item["resultado"] else "❌",
        })

    st.dataframe(tabla, use_container_width=True, hide_index=True)


# ============================================================
# HELPERS
# ============================================================

def _agregar_historial(accion, proposicion, resultado):
    """Agrega una consulta al historial."""
    st.session_state.ia_historial.append({
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "accion": accion,
        "proposicion": proposicion,
        "resultado": resultado,
    })


# ============================================================
# EXPORTS
# ============================================================

__all__ = ["render"]