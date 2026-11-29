# tests/test_indice.py
# -*- coding: utf-8 -*-
"""
Tests de coherencia del índice unificado.

Verifican que:
    - El índice carga los tres niveles
    - Detecta sinónimos (e₉ = c₉ = V₉)
    - Normaliza conmutatividad (φ₉ * ψ₉ = ψ₉ * φ₉)
    - Busca teoremas en los tres niveles
    - Respeta la pureza Fraction
"""
from fractions import Fraction
import pytest

from motor_base9_ia.conocimiento.indice import (
    IndiceCanonico,
    obtener_indice,
    OPERADORES_CONMUTATIVOS,
)


# ============================================================
# 1. CARGA
# ============================================================

def test_indice_carga_axiomas():
    idx = IndiceCanonico()
    # AHORA SON 48 (incluye i₉, ALPHA9, BETA9, GAMMA9 y TAN9_162)
    assert len(idx.axiomas) == 48


def test_indice_carga_tres_niveles():
    idx = IndiceCanonico()
    assert len(idx.teoremas_base) > 0
    assert len(idx.teoremas_avanzados) > 0
    # Aprendidos puede ser 0 si el JSON no está disponible
    assert isinstance(idx.teoremas_aprendidos, dict)


def test_singleton_reutiliza_instancia():
    idx1 = obtener_indice()
    idx2 = obtener_indice()
    assert idx1 is idx2


# ============================================================
# 2. SINONIMIA
# ============================================================

def test_sinonimos_9():
    """e₉, c₉, V₉ todos valen 9."""
    idx = IndiceCanonico()
    assert idx.es_sinonimo("e₉", "c₉")
    assert idx.es_sinonimo("e₉", "V₉")
    assert idx.es_sinonimo("c₉", "V₉")


def test_sinonimos_no_aplican_a_mismo():
    """Un axioma no es sinónimo de sí mismo."""
    idx = IndiceCanonico()
    assert not idx.es_sinonimo("e₉", "e₉")


def test_son_sinonimos_de():
    idx = IndiceCanonico()
    sinonimos = idx.son_sinonimos_de("e₉")
    assert "c₉" in sinonimos
    assert "V₉" in sinonimos
    assert "e₉" not in sinonimos


def test_contar_sinonimos_detecta_redundancia():
    """φ₉ + e₉ + c₉ tiene una redundancia (e₉ = c₉)."""
    idx = IndiceCanonico()
    assert idx.contar_sinonimos("φ₉ + e₉ + c₉ = 0") == 1


def test_contar_sinonimos_sin_redundancia():
    """φ₉ + ψ₉ no tiene redundancia (distintos valores)."""
    idx = IndiceCanonico()
    assert idx.contar_sinonimos("φ₉ + ψ₉ = 0") == 0


def test_sinonimos_trigonometricos():
    """
    sin₉(0) y sin₉(324) comparten valor 0; sin₉(162) vale -4/9.
    El índice los agrupa por valor; el curador decide qué hacer.
    """
    idx = IndiceCanonico()
    reporte = idx.reporte_sinonimos()
    grupo_0 = reporte.get("0", [])
    assert "sin₉(0)" in grupo_0
    assert "sin₉(324)" in grupo_0
    grupo_neg_4_9 = reporte.get("-4/9", [])
    assert "sin₉(162)" in grupo_neg_4_9


# ============================================================
# 3. CONMUTATIVIDAD
# ============================================================

def test_normalizar_multiplicacion():
    idx = IndiceCanonico()
    norm1 = idx.normalizar_enunciado("φ₉ * ψ₉ = 1/3")
    norm2 = idx.normalizar_enunciado("ψ₉ * φ₉ = 1/3")
    assert norm1 == norm2


def test_normalizar_suma():
    idx = IndiceCanonico()
    norm1 = idx.normalizar_enunciado("φ₉ + ψ₉ = 283/144")
    norm2 = idx.normalizar_enunciado("ψ₉ + φ₉ = 283/144")
    assert norm1 == norm2


def test_no_normalizar_resta():
    """La resta no es conmutativa."""
    idx = IndiceCanonico()
    norm1 = idx.normalizar_enunciado("φ₉ - ψ₉ = 229/144")
    norm2 = idx.normalizar_enunciado("ψ₉ - φ₉ = -229/144")
    assert norm1 != norm2


def test_no_normalizar_division():
    """La división no es conmutativa."""
    idx = IndiceCanonico()
    norm1 = idx.normalizar_enunciado("φ₉ / ψ₉ = 256/27")
    norm2 = idx.normalizar_enunciado("ψ₉ / φ₉ = 27/256")
    assert norm1 != norm2


def test_son_conmutativos():
    idx = IndiceCanonico()
    assert idx.son_conmutativos(
        "φ₉ * ψ₉ = 1/3",
        "ψ₉ * φ₉ = 1/3"
    )


# ============================================================
# 4. BÚSQUEDA UNIFICADA
# ============================================================

def test_buscar_teorema_base():
    idx = IndiceCanonico()
    resultado = idx.buscar_teorema("pi9_phi9_cuadrado")
    assert resultado is not None
    nivel, info = resultado
    assert nivel == "base"


def test_buscar_teorema_inexistente():
    idx = IndiceCanonico()
    resultado = idx.buscar_teorema("teorema_que_no_existe_xyz")
    assert resultado is None


def test_buscar_por_enunciado_normalizado():
    """Buscar φ₉ · ψ₉ = T₉ debe encontrar el teorema (usando el símbolo del canon)."""
    idx = IndiceCanonico()
    # CORREGIDO: usar el símbolo del canon (·) en lugar de (*)
    resultado = idx.buscar_teorema("φ₉ · ψ₉ = T₉")
    assert resultado is not None


def test_teoremas_con_constante():
    idx = IndiceCanonico()
    teoremas = idx.teoremas_con("φ₉")
    assert len(teoremas) > 0


# ============================================================
# 5. PUREZA
# ============================================================

def test_axiomas_son_fraction():
    """Todos los axiomas deben ser Fraction o int."""
    idx = IndiceCanonico()
    for nombre, info in idx.axiomas.items():
        v = info["valor"]
        assert isinstance(v, (Fraction, int)), \
            f"{nombre} no es Fraction/int: {type(v)}"
        assert not isinstance(v, float), \
            f"{nombre} es float (PROHIBIDO)"


# ============================================================
# 6. RESUMEN
# ============================================================

def test_resumen_tiene_campos():
    idx = IndiceCanonico()
    resumen = idx.resumen()
    assert "axiomas" in resumen
    assert "teoremas_base" in resumen
    assert "teoremas_avanzados" in resumen
    assert "teoremas_aprendidos" in resumen
    assert "grupos_sinonimos" in resumen
    # AHORA SON 48 (incluye i₉, ALPHA9, BETA9, GAMMA9 y TAN9_162)
    assert resumen["axiomas"] == 48


def test_resumen_sinonimos_totales():
    """Debe haber al menos 2 sinónimos (e₉/c₉/V₉ y sin₉(0)/sin₉(324))."""
    idx = IndiceCanonico()
    resumen = idx.resumen()
    assert resumen["sinonimos_totales"] >= 2