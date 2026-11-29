# -*- coding: utf-8 -*-
"""
Tests del explorador del canon.

NOTA DE RENDIMIENTO:
    La exploración exhaustiva explora TODOS los pares de átomos
    del canon (43 átomos × 5 operadores). Con 43 átomos cada test
    que llama a explorar_todo() tarda ~1-2 minutos.

    Por eso los tests pesados están marcados con @pytest.mark.slow.
    Para correrlos:

        python -m pytest -q -m slow motor_base9_ia/tests/test_explorador.py

    Para correr solo los rápidos:

        python -m pytest -q -m "not slow"

    Para correr TODO:

        python -m pytest -q
"""
import pytest
from fractions import Fraction

from motor_base9_ia.nucleo.explorador import (
    ExploradorCanonico,
    explorar_canon,
    OPERADORES,
)


# ============================================================
# FIXTURE COMPARTIDO
# ============================================================
# Ejecuta explorar_todo() UNA SOLA VEZ por módulo.
# Todos los tests lentos reutilizan el mismo resultado.

@pytest.fixture(scope="module")
def exploracion_completa():
    """
    Ejecuta explorar_todo() una vez por módulo.

    Devuelve:
        (explorador, resumen) con el libro ya cargado.
    """
    e = ExploradorCanonico()
    resumen = e.explorar_todo(verbose=False)
    return e, resumen


@pytest.fixture(scope="module")
def libro_explorado():
    """
    Ejecuta explorar_canon() una vez por módulo.

    Devuelve el LibroConjeturas resultante.
    """
    return explorar_canon(verbose=False)


# ============================================================
# 1. INSTANCIACIÓN (rápidos)
# ============================================================

def test_explorador_crear():
    e = ExploradorCanonico()
    assert e.axiomas is not None
    assert len(e.simbolos) > 0


def test_explorador_tiene_libro():
    e = ExploradorCanonico()
    assert e.libro is not None


# ============================================================
# 2. OPERADORES (rápidos, no exploran)
# ============================================================

def test_operadores_disponibles():
    assert "+" in OPERADORES
    assert "-" in OPERADORES
    assert "*" in OPERADORES
    assert "/" in OPERADORES
    assert "**" in OPERADORES


def test_operador_suma():
    assert OPERADORES["+"](Fraction(1), Fraction(2)) == Fraction(3)


def test_operador_resta():
    assert OPERADORES["-"](Fraction(5), Fraction(3)) == Fraction(2)


def test_operador_multiplicacion():
    assert OPERADORES["*"](Fraction(2), Fraction(3)) == Fraction(6)


def test_operador_division():
    assert OPERADORES["/"](Fraction(6), Fraction(3)) == Fraction(2)


def test_operador_division_por_cero():
    assert OPERADORES["/"](Fraction(1), Fraction(0)) is None


# ============================================================
# 3. EXPLORACIÓN BINARIA (lentos)
# ============================================================

@pytest.mark.slow
def test_exploracion_binaria_no_vacia():
    e = ExploradorCanonico()
    conjeturas = e.explorar_binarias(max_resultado=100)
    assert len(conjeturas) > 0


@pytest.mark.slow
def test_exploracion_binaria_todas_verificadas():
    e = ExploradorCanonico()
    conjeturas = e.explorar_binarias(max_resultado=100)
    for c in conjeturas:
        assert c.es_verdadera is True


@pytest.mark.slow
def test_exploracion_binaria_respeta_max():
    e = ExploradorCanonico()
    max_res = 50
    conjeturas = e.explorar_binarias(max_resultado=max_res)
    for c in conjeturas:
        assert abs(c.valor_izq) <= max_res


# ============================================================
# 4. BÚSQUEDA (lentos)
# ============================================================

@pytest.mark.slow
def test_buscar_igualdades():
    e = ExploradorCanonico()
    conjeturas = e.buscar_igualdades(max_resultado=1000)
    assert isinstance(conjeturas, list)


@pytest.mark.slow
def test_buscar_constantes_directas():
    e = ExploradorCanonico()
    conjeturas = e.buscar_constantes_directas()
    encontrado = any("T₉" in c.enunciado for c in conjeturas)
    assert encontrado is True


@pytest.mark.slow
def test_buscar_potencias():
    e = ExploradorCanonico()
    conjeturas = e.buscar_potencias(max_exponente=5)
    encontrado = any("φ₉ ** 2" in c.enunciado and "π₉" in c.enunciado
                     for c in conjeturas)
    assert encontrado is True


# ============================================================
# 5. EXPLORACIÓN COMPLETA (lentos, comparten fixture)
# ============================================================

@pytest.mark.slow
def test_explorar_todo(exploracion_completa):
    _, resumen = exploracion_completa

    assert "binarias" in resumen
    assert "igualdades" in resumen
    assert "constantes" in resumen
    assert "potencias" in resumen
    assert "total" in resumen
    assert "resumen" in resumen


@pytest.mark.slow
def test_explorar_todo_agrega_al_libro(exploracion_completa):
    e, _ = exploracion_completa
    assert e.libro.contar()["total"] > 0


# ============================================================
# 6. API PÚBLICA (lentos, comparten fixture)
# ============================================================

@pytest.mark.slow
def test_explorar_canon(libro_explorado):
    assert libro_explorado is not None
    assert libro_explorado.contar()["total"] > 0


@pytest.mark.slow
def test_explorar_canon_verificadas(libro_explorado):
    verificadas = libro_explorado.obtener_verificadas()
    assert len(verificadas) > 0