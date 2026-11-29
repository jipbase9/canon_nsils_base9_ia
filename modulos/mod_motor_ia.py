# -*- coding: utf-8 -*-
"""
Módulo Streamlit del Motor IA Base 9.

Interfaz completa en modo bilingüe (Español / English) con:
- Verificador
- Demostrador
- Explorador (con carga de JSON rápida y optimizada)
- Descubridor
- Curador
- Promotor

====================================================================
DIFERENCIA DE SIMBOLOGÍA: OPERACIONES ALGEBRAICAS (AH9) VS. ARITMÉTICAS
====================================================================

[ESPAÑOL]
En el Canon NSILS, las operaciones algebraicas (Álgebra Helicoidal Base 9, AH9)
y las operaciones aritméticas tienen semántica distinta y NO se unifican ni
se intercambian:
- Símbolos algebraicos / helicoidales (H₉): ⊗ (multiplicación helicoidal sobre
  exponentes de números helicoidales), ⊕ (suma helicoidal), ⊖ (resta helicoidal),
  ⊘ / ÷ helicoidal (división helicoidal), log9 y rd9. En H₉ no existe cero
  absoluto, ni neutro/inverso aditivo en la suma helicoidal, y ⊗ no distribuye
  sobre ⊕.
- Símbolos aritméticos: +, -, *, /, ** (y aritmética posicional en Base 9 con
  dígitos 0..8, acarreos/préstamos y conversión polinómica).
- Regla en este módulo: se conservan tal como vienen en los enunciados,
  etiquetando su dominio y mostrando los valores en Fraction puro junto con su
  representación en Base 9 sin usar flotantes.

[ENGLISH]
In the NSILS Canon, algebraic operations (Helical Algebra Base 9, AH9) and
arithmetic operations have distinct semantics and are NOT unified or
interchanged:
- Algebraic / helical symbols (H₉): ⊗ (helical multiplication over helical
  number exponents), ⊕ (helical addition), ⊖ (helical subtraction),
  ⊘ / helical division, log9, and rd9. In H₉ there is no absolute zero, no
  additive identity or inverse under helical addition, and ⊗ does not distribute
  over ⊕.
- Arithmetic symbols: +, -, *, /, ** (plus Base 9 positional arithmetic with
  digits 0..8, carries/borrows, and polynomial conversion).
- Rule in this module: expressions are preserved as given, tagged by domain,
  and displayed using exact Fraction values alongside Base 9 notation with no
  floating-point approximations.
"""
import json
from fractions import Fraction
from pathlib import Path

import streamlit as st

# Importar motor IA
try:
    from motor_base9_ia import (
        verificar,
        demostrar,
        filtrar_interesantes,
        promover,
        INTERES_ALTO,
        INTERES_MEDIO,
        INTERES_BAJO,
        INTERES_TRIVIAL,
    )
    from motor_base9_ia.nucleo.descubridor import DescubridorCanonico
    from motor_base9_ia.nucleo.curador import CuradorCanonico
    from motor_base9_ia.nucleo.conjetura import Conjetura, LibroConjeturas
    MOTOR_DISPONIBLE = True
except ImportError as e:
    MOTOR_DISPONIBLE = False
    ERROR_MOTOR = str(e)


# ============================================================
# RUTAS DEL JSON Y SÍMBOLOS POR DOMINIO
# ============================================================

RUTAS_JSON = [
    Path("conjeturas_base9.json"),
    Path("base9/conjeturas_base9.json"),
    Path("data/conjeturas_base9.json"),
    Path("motor_base9_ia/conjeturas_base9.json"),
    Path("motor_base9_ia/conocimiento/conjeturas_base9.json"),
]

OPERADORES_HELICOIDALES = ("⊗", "⊕", "⊖", "⊘", "log9", "rd9")
OPERADORES_ARITMETICOS = ("+", "-", "*", "/", "**")


# ============================================================
# DICCIONARIO BILINGÜE (ES / EN)
# ============================================================

TEXTOS = {
    "es": {
        "titulo": "🧠 Motor IA Base 9",
        "subtitulo": "Sistema de razonamiento simbólico · Fraction puro · Canon NSils",
        "idioma_label": "Idioma / Language",
        "motor_error": "❌ No se pudo importar el motor IA.",
        "ver_error": "🔍 Ver error",
        "auto_cargadas": "📂 Cargadas automáticamente {n} conjeturas desde `{ruta}`.",
        "auto_error": "No se pudo auto-cargar JSON: {e}",
        "tabs": [
            "✅ Verificar",
            "📖 Demostrar",
            "🔍 Explorar",
            "🌟 Descubrir",
            "📊 Curar",
            "📚 Promover",
        ],
        "simbologia_titulo": "📘 Diferencia de simbología: Operaciones Algebraicas (AH9) vs. Aritméticas",
        "simbologia_es": (
            "**Español — Semántica separada (sin unificar símbolos):**  \n"
            "* **Algebraicos / Helicoidales (H₉):** `⊗`, `⊕`, `⊖`, `⊘`, `log9`, `rd9` "
            "(en H₉ no hay cero absoluto ni inverso aditivo, y `⊗` no distribuye sobre `⊕`).  \n"
            "* **Aritméticos:** `+`, `-`, `*`, `/`, `**` (y cálculo posicional en Base 9 con dígitos `0..8`)."
        ),
        "simbologia_en": (
            "**English — Distinct semantics (symbols are never merged):**  \n"
            "* **Algebraic / Helical (H₉):** `⊗`, `⊕`, `⊖`, `⊘`, `log9`, `rd9` "
            "(in H₉ there is no absolute zero or additive inverse, and `⊗` does not distribute over `⊕`).  \n"
            "* **Arithmetic:** `+`, `-`, `*`, `/`, `**` (and Base 9 positional arithmetic with digits `0..8`)."
        ),
        "nat_mixto": "Mixto (AH9 + Aritmética)",
        "nat_hel": "Helicoidal / Álgebra (AH9)",
        "nat_ari": "Aritmético / Racional",
        "nat_id": "Identidad / Constante",
        "todos": "Todos",
        "verif_sub": "✅ Verificador de proposiciones",
        "verif_cap": "Comprueba si una proposición del canon es verdadera.",
        "verif_inp": "Proposición:",
        "verif_btn": "🔍 Verificar",
        "verdadero": "✅ VERDADERO",
        "falso": "❌ FALSO",
        "no_verif": "⚠️ No se pudo verificar",
        "estrategia": "**Estrategia:** {est}",
        "dominio": "**Dominio:** {dom}",
        "valores_dual": "### 📐 Valores (Fraction exacto + Base 9)",
        "frac_izq": "Fraction izq",
        "frac_der": "Fraction der",
        "b9_izq": "Base 9 izq: `{val}`",
        "b9_der": "Base 9 der: `{val}`",
        "dif_exacta": "Diferencia exacta |izq - der|",
        "iguales_frac": "Iguales en Fraction",
        "si": "Sí",
        "no": "No",
        "exp_comp": "📄 Explicación completa",
        "dem_sub": "📖 Demostrador paso a paso",
        "dem_cap": "Genera una demostración formal con justificación.",
        "dem_inp": "Proposición a demostrar:",
        "dem_btn": "📖 Demostrar",
        "qed": "✅ Q.E.D. — Método: {metodo} · Dominio: {dom}",
        "no_dem": "❌ No demostrado · Dominio: {dom}",
        "pasos": "### 📋 Pasos",
        "texto_comp": "📄 Texto completo",
        "exp_sub": "🔍 Explorador combinatorio",
        "exp_cap": "Carga conjeturas desde JSON (rápido) o re-explora el canon desde cero (lento).",
        "btn_json": "📂 Cargar desde JSON (rápido)",
        "btn_reexp": "🔍 Re-explorar canon (lento)",
        "spinner_json": "Cargando conjeturas_base9.json...",
        "no_json": "❌ No encontré `conjeturas_base9.json`. Ejecuta 'Re-explorar canon' al menos una vez para generarlo.",
        "cargadas_m": "Cargadas",
        "verif_m": "Verificadas",
        "refut_m": "Refutadas",
        "total_m": "Total",
        "json_ok": "✅ {n} conjeturas cargadas desde `{ruta}`.",
        "ver_tb": "🔍 Ver traceback",
        "spinner_reexp": "Explorando combinaciones (~30s)...",
        "exp_ok": "✅ Exploración completada",
        "btn_guardar_json": "💾 Guardar conjeturas_base9.json",
        "desglose_nat": "### 🧭 Desglose por naturaleza de operación",
        "desc_sub": "🌟 Patrones descubiertos",
        "desc_cap": "Clasificación por estructura matemática.",
        "sin_libro": "Primero carga el JSON o ejecuta 'Re-explorar canon'.",
        "filtro_dom": "Filtrar por dominio/operación:",
        "vuelo_cap": "Mostrando {n} verificadas (patrones calculados al vuelo sin mezclar operadores).",
        "izq_lbl": "Izq",
        "der_lbl": "Der",
        "cur_sub": "📊 Curador de interés",
        "cur_cap": "Filtra conjeturas por nivel de interés matemático.",
        "m_alto": "🔴 Alto",
        "m_medio": "🟡 Medio",
        "m_bajo": "🟢 Bajo",
        "m_trivial": "⚪ Trivial",
        "sel_nivel": "Ver conjeturas de nivel:",
        "mostrando_hasta": "Mostrando hasta 30 de {n}",
        "est_item": "Estrategia: *{est}*",
        "exp_cur_sub": "📥 Exportar resultados de Curaduría",
        "btn_exp_cur": "📥 Descargar {n} conjeturas de interés {nivel}",
        "prom_sub": "📚 Promotor de teoremas",
        "prom_cap": "Convierte conjeturas interesantes en teoremas persistentes.",
        "min_interes": "Interés mínimo:",
        "btn_prom": "📚 Promover a teoremas",
        "spinner_prom": "Promoviendo...",
        "prom_ok": "✅ {n} teoremas promovidos",
        "exp_prom_sub": "📥 Exportar teoremas promovidos",
        "btn_exp_prom": "📥 Descargar {n} teoremas promovidos",
    },
    "en": {
        "titulo": "🧠 Base 9 AI Engine",
        "subtitulo": "Symbolic reasoning system · Pure Fraction · NSils Canon",
        "idioma_label": "Idioma / Language",
        "motor_error": "❌ Could not import the AI engine.",
        "ver_error": "🔍 View error",
        "auto_cargadas": "📂 Automatically loaded {n} conjectures from `{ruta}`.",
        "auto_error": "Could not auto-load JSON: {e}",
        "tabs": [
            "✅ Verify",
            "📖 Prove",
            "🔍 Explore",
            "🌟 Discover",
            "📊 Curate",
            "📚 Promote",
        ],
        "simbologia_titulo": "📘 Symbolism Difference: Algebraic Operations (AH9) vs. Arithmetic",
        "simbologia_es": (
            "**Español — Semántica separada (sin unificar símbolos):**  \n"
            "* **Algebraicos / Helicoidales (H₉):** `⊗`, `⊕`, `⊖`, `⊘`, `log9`, `rd9` "
            "(en H₉ no hay cero absoluto ni inverso aditivo, y `⊗` no distribuye sobre `⊕`).  \n"
            "* **Aritméticos:** `+`, `-`, `*`, `/`, `**` (y cálculo posicional en Base 9 con dígitos `0..8`)."
        ),
        "simbologia_en": (
            "**English — Distinct semantics (symbols are never merged):**  \n"
            "* **Algebraic / Helical (H₉):** `⊗`, `⊕`, `⊖`, `⊘`, `log9`, `rd9` "
            "(in H₉ there is no absolute zero or additive inverse, and `⊗` does not distribute over `⊕`).  \n"
            "* **Arithmetic:** `+`, `-`, `*`, `/`, `**` (and Base 9 positional arithmetic with digits `0..8`)."
        ),
        "nat_mixto": "Mixed (AH9 + Arithmetic)",
        "nat_hel": "Helical / Algebra (AH9)",
        "nat_ari": "Arithmetic / Rational",
        "nat_id": "Identity / Constant",
        "todos": "All",
        "verif_sub": "✅ Proposition Verifier",
        "verif_cap": "Checks whether a proposition in the canon holds.",
        "verif_inp": "Proposition:",
        "verif_btn": "🔍 Verify",
        "verdadero": "✅ TRUE",
        "falso": "❌ FALSE",
        "no_verif": "⚠️ Could not verify",
        "estrategia": "**Strategy:** {est}",
        "dominio": "**Domain:** {dom}",
        "valores_dual": "### 📐 Values (Exact Fraction + Base 9)",
        "frac_izq": "Left Fraction",
        "frac_der": "Right Fraction",
        "b9_izq": "Base 9 left: `{val}`",
        "b9_der": "Base 9 right: `{val}`",
        "dif_exacta": "Exact difference |left - right|",
        "iguales_frac": "Equal as Fraction",
        "si": "Yes",
        "no": "No",
        "exp_comp": "📄 Full explanation",
        "dem_sub": "📖 Step-by-step Prover",
        "dem_cap": "Generates a formal proof with justifications.",
        "dem_inp": "Proposition to prove:",
        "dem_btn": "📖 Prove",
        "qed": "✅ Q.E.D. — Method: {metodo} · Domain: {dom}",
        "no_dem": "❌ Not proved · Domain: {dom}",
        "pasos": "### 📋 Steps",
        "texto_comp": "📄 Full text",
        "exp_sub": "🔍 Combinatorial Explorer",
        "exp_cap": "Loads conjectures from JSON (fast) or re-explores the canon from scratch (slow).",
        "btn_json": "📂 Load from JSON (fast)",
        "btn_reexp": "🔍 Re-explore canon (slow)",
        "spinner_json": "Loading conjeturas_base9.json...",
        "no_json": "❌ Could not find `conjeturas_base9.json`. Run 'Re-explore canon' at least once to generate it.",
        "cargadas_m": "Loaded",
        "verif_m": "Verified",
        "refut_m": "Refuted",
        "total_m": "Total",
        "json_ok": "✅ {n} conjectures loaded from `{ruta}`.",
        "ver_tb": "🔍 View traceback",
        "spinner_reexp": "Exploring combinations (~30s)...",
        "exp_ok": "✅ Exploration completed",
        "btn_guardar_json": "💾 Save conjeturas_base9.json",
        "desglose_nat": "### 🧭 Breakdown by operation nature",
        "desc_sub": "🌟 Discovered Patterns",
        "desc_cap": "Classification by mathematical structure.",
        "sin_libro": "Load the JSON first or run 'Re-explore canon'.",
        "filtro_dom": "Filter by domain/operation:",
        "vuelo_cap": "Showing {n} verified items (patterns computed on the fly without mixing operators).",
        "izq_lbl": "Left",
        "der_lbl": "Right",
        "cur_sub": "📊 Interest Curator",
        "cur_cap": "Filters conjectures by mathematical interest level.",
        "m_alto": "🔴 High",
        "m_medio": "🟡 Medium",
        "m_bajo": "🟢 Low",
        "m_trivial": "⚪ Trivial",
        "sel_nivel": "Show conjectures at level:",
        "mostrando_hasta": "Showing up to 30 of {n}",
        "est_item": "Strategy: *{est}*",
        "exp_cur_sub": "📥 Export Curation Results",
        "btn_exp_cur": "📥 Download {n} {nivel} interest conjectures",
        "prom_sub": "📚 Theorem Promoter",
        "prom_cap": "Promotes interesting conjectures into persistent theorems.",
        "min_interes": "Minimum interest:",
        "btn_prom": "📚 Promote to theorems",
        "spinner_prom": "Promoting...",
        "prom_ok": "✅ {n} theorems promoted",
        "exp_prom_sub": "📥 Export Promoted Theorems",
        "btn_exp_prom": "📥 Download {n} promoted theorems",
    },
}


def _t(lang: str, key: str, **kwargs) -> str:
    """Obtiene un texto traducido según el idioma activo."""
    plantilla = TEXTOS.get(lang, TEXTOS["es"]).get(key, TEXTOS["es"].get(key, key))
    if isinstance(plantilla, str) and kwargs:
        return plantilla.format(**kwargs)
    return plantilla


def _encontrar_json():
    """Devuelve la primera ruta existente del JSON de conjeturas."""
    for r in RUTAS_JSON:
        if r.exists():
            return r
    return None


def _clasificar_naturaleza(enunciado: str, lang: str = "es") -> str:
    """Clasifica visualmente si el enunciado usa operadores helicoidales, aritméticos o mixtos."""
    texto = str(enunciado or "")
    tiene_hel = any(op in texto for op in OPERADORES_HELICOIDALES)
    tiene_ari = any(op in texto for op in OPERADORES_ARITMETICOS)
    if tiene_hel and tiene_ari:
        return _t(lang, "nat_mixto")
    if tiene_hel:
        return _t(lang, "nat_hel")
    if tiene_ari:
        return _t(lang, "nat_ari")
    return _t(lang, "nat_id")


def _formatear_base9_entero(n: int) -> str:
    """Convierte un entero exacto a su escritura posicional en base 9."""
    if n == 0:
        return "0₉"
    signo = "-" if n < 0 else ""
    abs_n = abs(n)
    digitos = []
    while abs_n > 0:
        abs_n, rem = divmod(abs_n, 9)
        digitos.append(str(rem))
    return f"{signo}{''.join(reversed(digitos))}₉"


def _formatear_fraccion_base9(frac: Fraction) -> str:
    """Representa una Fraction exacta en base 9 (entera o cociente exacto en base 9)."""
    if not isinstance(frac, Fraction):
        frac = Fraction(frac)
    if frac.denominator == 1:
        return _formatear_base9_entero(frac.numerator)
    num_b9 = _formatear_base9_entero(frac.numerator)
    den_b9 = _formatear_base9_entero(frac.denominator)
    return f"{num_b9}/{den_b9}"


def _formatear_dual_exacto(valor) -> str:
    """Muestra Fraction exacto y su equivalente posicional en base 9 sin flotantes."""
    if valor is None:
        return "N/A"
    if isinstance(valor, Fraction):
        frac = valor
    else:
        frac = Fraction(str(valor))
    return f"`{frac}` · Base 9: `{_formatear_fraccion_base9(frac)}`"


def _cargar_conjeturas_desde_json():
    """
    Carga conjeturas_base9.json en un LibroConjeturas.
    OPTIMIZADO: Usa set() para búsqueda de duplicados O(1) y evita llamar a .verificar().
    """
    ruta = _encontrar_json()
    if ruta is None:
        return None, None, 0

    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except Exception as e:
        raise ValueError(f"Error al leer JSON: {e}")

    libro = LibroConjeturas()
    n_cargadas = 0
    vistos = set()  # <--- Búsqueda instantánea de duplicados

    if not isinstance(datos, list):
        raise ValueError(
            f"Formato inesperado en {ruta}: se esperaba lista, "
            f"llegó {type(datos).__name__}"
        )

    for item in datos:
        try:
            # Soportar tanto "Enunciado" como "enunciado"
            enunciado = item.get("Enunciado") or item.get("enunciado", "")
            if not enunciado or enunciado in vistos:
                continue

            val_izq_str = item.get("Fracción izq") or item.get("valor_izq", "0")
            val_der_str = item.get("Fracción der") or item.get("valor_der", "0")

            c = Conjetura(
                enunciado=enunciado,
                valor_izq=Fraction(val_izq_str),
                valor_der=Fraction(val_der_str),
                estrategia=item.get("Estrategia") or item.get("estrategia", "cargada"),
                categoria=item.get("Categoría") or item.get("categoria"),
            )

            # Verificación rápida sin usar el método pesado .agregar()
            if c.valor_izq == c.valor_der:
                c.estado = "verificada"
                libro.verificadas.append(c)
            else:
                c.estado = "refutada"
                libro.refutadas.append(c)

            libro.conjeturas.append(c)
            vistos.add(enunciado)
            n_cargadas += 1

        except Exception:
            continue

    return libro, ruta, n_cargadas


# ============================================================
# RENDER
# ============================================================

def render(tema_actual="Oscuro"):
    """Renderiza el módulo del Motor IA."""

    if "idioma_motor_ia" not in st.session_state:
        st.session_state["idioma_motor_ia"] = "es"

    col_tit, col_lang = st.columns([4, 1])
    with col_lang:
        seleccion = st.radio(
            _t(st.session_state["idioma_motor_ia"], "idioma_label"),
            options=["Español", "English"],
            index=0 if st.session_state["idioma_motor_ia"] == "es" else 1,
            horizontal=True,
            key="radio_idioma_motor_ia",
        )
        st.session_state["idioma_motor_ia"] = "es" if seleccion == "Español" else "en"

    lang = st.session_state["idioma_motor_ia"]

    with col_tit:
        st.header(_t(lang, "titulo"))
        st.caption(f"{_t(lang, 'subtitulo')} · {tema_actual}")

    with st.expander(_t(lang, "simbologia_titulo"), expanded=False):
        st.markdown(_t(lang, "simbologia_es"))
        st.markdown("---")
        st.markdown(_t(lang, "simbologia_en"))

    if not MOTOR_DISPONIBLE:
        st.error(_t(lang, "motor_error"))
        with st.expander(_t(lang, "ver_error")):
            st.code(ERROR_MOTOR, language="python")
        return

    # ------------------------------------------------------------
    # Auto-carga
    # ------------------------------------------------------------
    if "libro_conjeturas" not in st.session_state:
        ruta = _encontrar_json()
        if ruta is not None:
            try:
                libro, ruta_usada, n = _cargar_conjeturas_desde_json()
                if libro is not None and n > 0:
                    st.session_state["libro_conjeturas"] = libro
                    st.session_state["descubridor"] = None
                    st.session_state["_json_cargado_auto"] = True
                    st.session_state["_json_ruta"] = str(ruta_usada)
                    st.session_state["_json_n"] = n
            except Exception as e:
                st.warning(_t(lang, "auto_error", e=e))

    if st.session_state.get("_json_cargado_auto"):
        st.success(
            _t(
                lang,
                "auto_cargadas",
                n=st.session_state["_json_n"],
                ruta=st.session_state["_json_ruta"],
            )
        )

    # ------------------------------------------------------------
    # PESTAÑAS
    # ------------------------------------------------------------
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(_t(lang, "tabs"))

    # ----------------------------------------------------------
    # TAB 1: VERIFICAR
    # ----------------------------------------------------------
    with tab1:
        st.subheader(_t(lang, "verif_sub"))
        st.caption(_t(lang, "verif_cap"))

        proposicion = st.text_input(
            _t(lang, "verif_inp"),
            value="π₉ = φ₉ ** 2",
            key="verif_prop",
        )

        if st.button(_t(lang, "verif_btn"), key="btn_verificar"):
            try:
                resultado = verificar(proposicion)
                naturaleza = _clasificar_naturaleza(proposicion, lang)

                col1, col2, col3 = st.columns(3)

                with col1:
                    if resultado.resultado:
                        st.success(_t(lang, "verdadero"))
                    elif resultado.resultado is False:
                        st.error(_t(lang, "falso"))
                    else:
                        st.warning(_t(lang, "no_verif"))

                with col2:
                    st.info(_t(lang, "estrategia", est=resultado.estrategia))

                with col3:
                    st.info(_t(lang, "dominio", dom=naturaleza))

                if resultado.valor_izq is not None:
                    st.markdown(_t(lang, "valores_dual"))
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric(_t(lang, "frac_izq"), str(resultado.valor_izq))
                        st.caption(_t(lang, "b9_izq", val=_formatear_fraccion_base9(resultado.valor_izq)))
                        st.metric(_t(lang, "frac_der"), str(resultado.valor_der))
                        st.caption(_t(lang, "b9_der", val=_formatear_fraccion_base9(resultado.valor_der)))
                    with col2:
                        st.metric(
                            _t(lang, "dif_exacta"),
                            str(abs(resultado.valor_izq - resultado.valor_der)),
                        )
                        st.metric(
                            _t(lang, "iguales_frac"),
                            _t(lang, "si") if resultado.valor_izq == resultado.valor_der else _t(lang, "no"),
                        )

                with st.expander(_t(lang, "exp_comp")):
                    st.code(resultado.explicar(), language="text")

            except Exception as e:
                st.error(f"Error: {e}")

    # ----------------------------------------------------------
    # TAB 2: DEMOSTRAR
    # ----------------------------------------------------------
    with tab2:
        st.subheader(_t(lang, "dem_sub"))
        st.caption(_t(lang, "dem_cap"))

        proposicion = st.text_input(
            _t(lang, "dem_inp"),
            value="φ₉ * ψ₉ = T₉",
            key="dem_prop",
        )

        if st.button(_t(lang, "dem_btn"), key="btn_demostrar"):
            try:
                dem = demostrar(proposicion)
                naturaleza = _clasificar_naturaleza(proposicion, lang)

                if dem.resultado:
                    st.success(_t(lang, "qed", metodo=dem.metodo, dom=naturaleza))
                else:
                    st.error(_t(lang, "no_dem", dom=naturaleza))

                st.markdown(_t(lang, "pasos"))
                for paso in dem.pasos:
                    st.markdown(
                        f"**{paso.numero}.** {paso.enunciado}  \n"
                        f"&nbsp;&nbsp;&nbsp;&nbsp;*[{paso.justificacion}]*"
                    )

                with st.expander(_t(lang, "texto_comp")):
                    st.code(dem.imprimir(), language="text")

            except Exception as e:
                st.error(f"Error: {e}")

    # ----------------------------------------------------------
    # TAB 3: EXPLORAR
    # ----------------------------------------------------------
    with tab3:
        st.subheader(_t(lang, "exp_sub"))
        st.caption(_t(lang, "exp_cap"))

        col_b1, col_b2 = st.columns(2)

        with col_b1:
            cargar_json = st.button(
                _t(lang, "btn_json"),
                key="btn_cargar_json",
                use_container_width=True,
            )

        with col_b2:
            re_explorar = st.button(
                _t(lang, "btn_reexp"),
                key="btn_re_explorar",
                use_container_width=True,
            )

        if cargar_json:
            with st.spinner(_t(lang, "spinner_json")):
                try:
                    libro, ruta, n = _cargar_conjeturas_desde_json()

                    if libro is None:
                        st.error(_t(lang, "no_json"))
                    else:
                        st.session_state["libro_conjeturas"] = libro
                        st.session_state["descubridor"] = None
                        st.session_state["_json_cargado_auto"] = False
                        st.session_state["_json_ruta"] = str(ruta)
                        st.session_state["_json_n"] = n

                        conteo = libro.contar()
                        col1, col2, col3 = st.columns(3)
                        col1.metric(_t(lang, "cargadas_m"), n)
                        col2.metric(_t(lang, "verif_m"), conteo["verificadas"])
                        col3.metric(_t(lang, "refut_m"), conteo["refutadas"])

                        st.success(_t(lang, "json_ok", n=n, ruta=ruta))
                except Exception as e:
                    import traceback
                    st.error(f"Error: {e}")
                    with st.expander(_t(lang, "ver_tb")):
                        st.code(traceback.format_exc())

        if re_explorar:
            with st.spinner(_t(lang, "spinner_reexp")):
                try:
                    d = DescubridorCanonico()
                    libro = d.descubrir(verbose=False)

                    conteo = libro.contar()

                    col1, col2, col3 = st.columns(3)
                    col1.metric(_t(lang, "total_m"), conteo["total"])
                    col2.metric(_t(lang, "verif_m"), conteo["verificadas"])
                    col3.metric(_t(lang, "refut_m"), conteo["refutadas"])

                    st.session_state["libro_conjeturas"] = libro
                    st.session_state["descubridor"] = d
                    st.session_state["_json_cargado_auto"] = False

                    st.success(_t(lang, "exp_ok"))

                    tabla = libro.exportar_tabla()
                    st.download_button(
                        _t(lang, "btn_guardar_json"),
                        data=json.dumps(tabla, indent=2, ensure_ascii=False),
                        file_name="conjeturas_base9.json",
                        mime="application/json",
                        key="guardar_json_explorar",
                    )

                except Exception as e:
                    st.error(f"Error: {e}")

        libro_actual = st.session_state.get("libro_conjeturas")
        if libro_actual is not None and libro_actual.conjeturas:
            st.markdown("---")
            st.markdown(_t(lang, "desglose_nat"))
            conteo_nat = {}
            for c in libro_actual.conjeturas:
                nat = _clasificar_naturaleza(c.enunciado, lang)
                conteo_nat[nat] = conteo_nat.get(nat, 0) + 1
            cols_nat = st.columns(len(conteo_nat))
            for idx, (nat, cant) in enumerate(sorted(conteo_nat.items())):
                cols_nat[idx].metric(nat, cant)

    # ----------------------------------------------------------
    # TAB 4: DESCUBRIR
    # ----------------------------------------------------------
    with tab4:
        st.subheader(_t(lang, "desc_sub"))
        st.caption(_t(lang, "desc_cap"))

        libro = st.session_state.get("libro_conjeturas")

        if libro is None:
            st.info(_t(lang, "sin_libro"))
        else:
            opciones_filtro = [
                _t(lang, "todos"),
                _t(lang, "nat_ari"),
                _t(lang, "nat_hel"),
                _t(lang, "nat_mixto"),
                _t(lang, "nat_id"),
            ]
            filtro_nat = st.selectbox(
                _t(lang, "filtro_dom"),
                opciones_filtro,
                key="descubrir_filtro_nat",
            )

            es_todos = filtro_nat == _t(lang, "todos")
            verificadas_filtradas = [
                c for c in libro.obtener_verificadas()
                if es_todos or _clasificar_naturaleza(c.enunciado, lang) == filtro_nat
            ]

            d = st.session_state.get("descubridor")

            if d is None or not es_todos:
                st.caption(_t(lang, "vuelo_cap", n=len(verificadas_filtradas)))
                patrones = {
                    "potencia":      [],
                    "phi9 (φ₉)":     [],
                    "pi9 (π₉)":      [],
                    "T9 (T₉)":       [],
                    "múltiplo de 9": [],
                    "fracción de 9": [],
                    "inverso":       [],
                }
                for c in verificadas_filtradas:
                    e = c.enunciado
                    if "**" in e:
                        patrones["potencia"].append(c)
                    if "φ₉" in e or "PHI9" in e:
                        patrones["phi9 (φ₉)"].append(c)
                    if "π₉" in e or "PI9" in e:
                        patrones["pi9 (π₉)"].append(c)
                    if "T₉" in e or "T9" in e:
                        patrones["T9 (T₉)"].append(c)
                    if c.valor_izq.denominator == 1 and c.valor_izq.numerator % 9 == 0:
                        patrones["múltiplo de 9"].append(c)
                    if c.valor_izq.denominator > 1 and c.valor_izq.denominator % 9 == 0:
                        patrones["fracción de 9"].append(c)
                    if "/" in e:
                        patrones["inverso"].append(c)

                for patron, lista in patrones.items():
                    if lista:
                        with st.expander(f"▸ {patron.upper()} ({len(lista)})"):
                            for c in lista[:20]:
                                st.markdown(
                                    f"**{c.enunciado}** · *{_clasificar_naturaleza(c.enunciado, lang)}*  \n"
                                    f"&nbsp;&nbsp;{_t(lang, 'izq_lbl')}: {_formatear_dual_exacto(c.valor_izq)} == "
                                    f"{_t(lang, 'der_lbl')}: {_formatear_dual_exacto(c.valor_der)}"
                                )
            else:
                for patron, conjeturas in d.patrones.items():
                    if conjeturas:
                        with st.expander(f"▸ {patron.upper()} ({len(conjeturas)})"):
                            for c in conjeturas[:20]:
                                st.markdown(
                                    f"**{c.enunciado}** · *{_clasificar_naturaleza(c.enunciado, lang)}*  \n"
                                    f"&nbsp;&nbsp;{_t(lang, 'izq_lbl')}: {_formatear_dual_exacto(c.valor_izq)} == "
                                    f"{_t(lang, 'der_lbl')}: {_formatear_dual_exacto(c.valor_der)}"
                                )

    # ----------------------------------------------------------
    # TAB 5: CURAR
    # ----------------------------------------------------------
    with tab5:
        st.subheader(_t(lang, "cur_sub"))
        st.caption(_t(lang, "cur_cap"))

        libro = st.session_state.get("libro_conjeturas")
        if libro is None:
            st.info(_t(lang, "sin_libro"))
        else:
            curador = CuradorCanonico()
            resultado = curador.curar(libro.obtener_verificadas())

            col1, col2, col3, col4 = st.columns(4)
            col1.metric(_t(lang, "m_alto"), len(resultado[INTERES_ALTO]))
            col2.metric(_t(lang, "m_medio"), len(resultado[INTERES_MEDIO]))
            col3.metric(_t(lang, "m_bajo"), len(resultado[INTERES_BAJO]))
            col4.metric(_t(lang, "m_trivial"), len(resultado[INTERES_TRIVIAL]))

            nivel = st.selectbox(
                _t(lang, "sel_nivel"),
                [INTERES_ALTO, INTERES_MEDIO, INTERES_BAJO, INTERES_TRIVIAL],
                key="curador_nivel",
            )

            lista = resultado[nivel]
            st.caption(_t(lang, "mostrando_hasta", n=len(lista)))

            for c in lista[:30]:
                st.markdown(
                    f"**{c.enunciado}** · *{_clasificar_naturaleza(c.enunciado, lang)}*  \n"
                    f"&nbsp;&nbsp;{_t(lang, 'izq_lbl')}: {_formatear_dual_exacto(c.valor_izq)} == "
                    f"{_t(lang, 'der_lbl')}: {_formatear_dual_exacto(c.valor_der)}  \n"
                    f"&nbsp;&nbsp;{_t(lang, 'est_item', est=c.estrategia)}"
                )
                st.markdown("---")

            # ✅ BOTÓN DE DESCARGA ESPECÍFICO PARA CURAR
            st.markdown("---")
            st.subheader(_t(lang, "exp_cur_sub"))
            tabla_curada = [c.como_string() for c in lista]
            st.download_button(
                label=_t(lang, "btn_exp_cur", n=len(lista), nivel=nivel),
                data=json.dumps(tabla_curada, indent=2, ensure_ascii=False),
                file_name=f"curaduria_{nivel}.json",
                mime="application/json",
                key="export_curar",
            )

    # ----------------------------------------------------------
    # TAB 6: PROMOVER
    # ----------------------------------------------------------
    with tab6:
        st.subheader(_t(lang, "prom_sub"))
        st.caption(_t(lang, "prom_cap"))

        libro = st.session_state.get("libro_conjeturas")
        if libro is None:
            st.info(_t(lang, "sin_libro"))
        else:
            min_interes = st.selectbox(
                _t(lang, "min_interes"),
                [INTERES_ALTO, INTERES_MEDIO, INTERES_BAJO],
                index=1,
                key="promotor_nivel",
            )

            if st.button(_t(lang, "btn_prom"), key="btn_promover"):
                with st.spinner(_t(lang, "spinner_prom")):
                    try:
                        interesantes = filtrar_interesantes(
                            libro.obtener_verificadas(),
                            min_nivel=min_interes,
                        )
                        nuevos = promover(interesantes, min_interes=min_interes)

                        st.success(_t(lang, "prom_ok", n=len(nuevos)))

                        for t in nuevos[:30]:
                            st.markdown(
                                f"**{t.nombre}** · *{_clasificar_naturaleza(t.enunciado, lang)}*  \n"
                                f"&nbsp;&nbsp;{t.enunciado}"
                            )

                        # ✅ BOTÓN DE DESCARGA ESPECÍFICO PARA PROMOVER
                        st.markdown("---")
                        st.subheader(_t(lang, "exp_prom_sub"))
                        tabla_promovidos = [t.como_dict() for t in nuevos]
                        st.download_button(
                            label=_t(lang, "btn_exp_prom", n=len(nuevos)),
                            data=json.dumps(tabla_promovidos, indent=2, ensure_ascii=False),
                            file_name=f"teoremas_promovidos_{min_interes}.json",
                            mime="application/json",
                            key="export_promover",
                        )

                    except Exception as e:
                        st.error(f"Error: {e}")


__all__ = ["render"]