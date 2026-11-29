# -*- coding: utf-8 -*-
"""
Tests del evaluador del motor IA.
"""
import pytest
from fractions import Fraction

from motor_base9_ia.lenguaje.evaluador import (
    evaluar, evaluar_texto, evaluar_igualdad,
    Evaluador, ErrorEvaluacion,
)
from motor_base9_ia.lenguaje.parser import parsear
from base9.constantes import PHI9, PSI9, PI9, T9, E9, N09


# ============================================================
# 1. EVALUACIÓN DE NÚMEROS
# ============================================================

def test_evaluar_numero():
    assert evaluar_texto("42") == Fraction(42)


def test_evaluar_fraccion():
    assert evaluar_texto("16/9") == Fraction(16, 9)


# ============================================================
# 2. EVALUACIÓN DE AXIOMAS
# ============================================================

def test_evaluar_phi9():
    assert evaluar_texto("φ₉") == PHI9


def test_evaluar_psi9():
    assert evaluar_texto("ψ₉") == PSI9


def test_evaluar_pi9():
    assert evaluar_texto("π₉") == PI9


def test_evaluar_t9():
    assert evaluar_texto("T₉") == T9


def test_evaluar_e9():
    assert evaluar_texto("e₉") == E9


def test_evaluar_n09():
    assert evaluar_texto("N₀₉") == N09


# ============================================================
# 3. EVALUACIÓN DE OPERACIONES
# ============================================================

def test_evaluar_suma():
    assert evaluar_texto("φ₉ + ψ₉") == PHI9 + PSI9


def test_evaluar_resta():
    assert evaluar_texto("φ₉ - ψ₉") == PHI9 - PSI9


def test_evaluar_multiplicacion():
    assert evaluar_texto("φ₉ * ψ₉") == PHI9 * PSI9


def test_evaluar_division():
    assert evaluar_texto("φ₉ / ψ₉") == PHI9 / PSI9


def test_evaluar_potencia():
    assert evaluar_texto("φ₉ ** 2") == PHI9 ** 2


# ============================================================
# 4. EVALUACIÓN DE EXPRESIONES COMPLEJAS
# ============================================================

def test_evaluar_expresion_mixta():
    resultado = evaluar_texto("φ₉ * ψ₉ + T₉")
    esperado = PHI9 * PSI9 + T9
    assert resultado == esperado


def test_evaluar_anidada():
    resultado = evaluar_texto("(φ₉ + ψ₉) * T₉")
    esperado = (PHI9 + PSI9) * T9
    assert resultado == esperado


# ============================================================
# 5. EVALUACIÓN DE FUNCIONES
# ============================================================

def test_evaluar_sin9():
    from base9.trigonometria import sin9
    resultado = evaluar_texto("sin9(36)")
    assert resultado == sin9(36)


def test_evaluar_cos9():
    from base9.trigonometria import cos9
    resultado = evaluar_texto("cos9(0)")
    assert resultado == cos9(0)


def test_evaluar_log9():
    from base9.termodinamica import log9_exacto
    resultado = evaluar_texto("log9(9)")
    assert resultado == log9_exacto(Fraction(9))


# ============================================================
# 6. EVALUACIÓN DE IGUALDADES
# ============================================================

def test_evaluar_igualdad_verdadera():
    r = evaluar_igualdad("π₉ = φ₉ ** 2")
    assert r["resultado"] is True
    assert r["izq"] == r["der"]


def test_evaluar_igualdad_falsa():
    r = evaluar_igualdad("π₉ = 3")
    assert r["resultado"] is False


def test_evaluar_igualdad_simple():
    r = evaluar_igualdad("φ₉ = 16/9")
    assert r["resultado"] is True


# ============================================================
# 7. ERRORES
# ============================================================

def test_error_division_por_cero():
    with pytest.raises(ErrorEvaluacion):
        evaluar_texto("φ₉ / 0")


def test_error_simbolo_desconocido():
    with pytest.raises(Exception):
        evaluar_texto("XYZ9")


# ============================================================
# 8. PUREZA
# ============================================================

def test_resultado_es_fraction():
    """Todos los resultados son Fraction."""
    for expr in ["φ₉", "φ₉ + ψ₉", "φ₉ * ψ₉", "φ₉ ** 2"]:
        r = evaluar_texto(expr)
        assert isinstance(r, Fraction), f"{expr} no devuelve Fraction"


def test_evaluador_clase():
    ev = Evaluador()
    ast = parsear("φ₉ + ψ₉")
    resultado = ev.evaluar(ast)
    assert resultado == PHI9 + PSI9