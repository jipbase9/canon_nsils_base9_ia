# -*- coding: utf-8 -*-
"""
Tests del parser del motor IA.
"""
import pytest
from fractions import Fraction

from motor_base9_ia.lenguaje.parser import (
    parsear, parsear_igualdad, parsear_expresion,
    Parser, ErrorParser,
)
from motor_base9_ia.lenguaje.ast import (
    NodoNumero, NodoSimbolo, NodoOperacion, NodoPotencia,
    NodoFuncion, NodoIgualdad,
)


# ============================================================
# 1. PARSEO DE NÚMEROS
# ============================================================

def test_parsear_numero():
    ast = parsear("42")
    assert isinstance(ast, NodoNumero)
    assert ast.valor == Fraction(42)


def test_parsear_fraccion():
    """El parser interpreta 16/9 como división (NodoOperacion)."""
    ast = parsear("16/9")
    assert isinstance(ast, NodoOperacion)
    assert ast.operador == "/"
    assert isinstance(ast.izquierda, NodoNumero)
    assert ast.izquierda.valor == Fraction(16)
    assert isinstance(ast.derecha, NodoNumero)
    assert ast.derecha.valor == Fraction(9)


# ============================================================
# 2. PARSEO DE SÍMBOLOS
# ============================================================

def test_parsear_simbolo():
    ast = parsear("φ₉")
    assert isinstance(ast, NodoSimbolo)
    assert ast.nombre == "φ₉"


def test_parsear_simbolo_ascii():
    ast = parsear("PHI9")
    assert isinstance(ast, NodoSimbolo)
    assert ast.nombre == "PHI9"


# ============================================================
# 3. PARSEO DE OPERACIONES
# ============================================================

def test_parsear_suma():
    ast = parsear("φ₉ + ψ₉")
    assert isinstance(ast, NodoOperacion)
    assert ast.operador == "+"


def test_parsear_multiplicacion():
    ast = parsear("φ₉ * ψ₉")
    assert isinstance(ast, NodoOperacion)
    assert ast.operador == "*"


def test_parsear_resta():
    ast = parsear("φ₉ - ψ₉")
    assert isinstance(ast, NodoOperacion)
    assert ast.operador == "-"


def test_parsear_division():
    ast = parsear("φ₉ / ψ₉")
    assert isinstance(ast, NodoOperacion)
    assert ast.operador == "/"


# ============================================================
# 4. PARSEO DE POTENCIAS
# ============================================================

def test_parsear_potencia():
    ast = parsear("φ₉ ** 2")
    assert isinstance(ast, NodoPotencia)
    assert isinstance(ast.base, NodoSimbolo)
    assert isinstance(ast.exponente, NodoNumero)


def test_parsear_potencia_con_simbolo():
    """Potencia donde base es símbolo y exponente es número."""
    ast = parsear("PHI9 ** 2")
    assert isinstance(ast, NodoPotencia)


# ============================================================
# 5. PARSEO DE IGUALDADES
# ============================================================

def test_parsear_igualdad():
    ast = parsear("π₉ = φ₉ ** 2")
    assert isinstance(ast, NodoIgualdad)


def test_parsear_igualdad_simple():
    """Usa '16' en lugar de '16/9' porque 16/9 es división."""
    ast = parsear("φ₉ = 16")
    assert isinstance(ast, NodoIgualdad)
    assert isinstance(ast.izquierda, NodoSimbolo)
    assert isinstance(ast.derecha, NodoNumero)


def test_parsear_igualdad_con_fraccion():
    """Verifica que 16/9 se parsea como NodoOperacion."""
    ast = parsear("φ₉ = 16/9")
    assert isinstance(ast, NodoIgualdad)
    assert isinstance(ast.izquierda, NodoSimbolo)
    # 16/9 es una división, no un número
    assert isinstance(ast.derecha, NodoOperacion)


def test_parsear_igualdad_devuelve_tupla():
    izq, der = parsear_igualdad("π₉ = φ₉ ** 2")
    assert isinstance(izq, NodoSimbolo)
    assert isinstance(der, NodoPotencia)


# ============================================================
# 6. PARSEO DE PARÉNTESIS
# ============================================================

def test_parsear_parentesis():
    ast = parsear("(φ₉ + ψ₉) * T₉")
    assert isinstance(ast, NodoOperacion)
    assert ast.operador == "*"
    assert isinstance(ast.izquierda, NodoOperacion)


# ============================================================
# 7. PRECEDENCIA
# ============================================================

def test_precedencia_multiplicacion_sobre_suma():
    """φ₉ + ψ₉ * T₉ debe parsearse como φ₉ + (ψ₉ * T₉)."""
    ast = parsear("φ₉ + ψ₉ * T₉")
    assert isinstance(ast, NodoOperacion)
    assert ast.operador == "+"
    assert isinstance(ast.derecha, NodoOperacion)
    assert ast.derecha.operador == "*"


def test_precedencia_potencia_sobre_multiplicacion():
    """φ₉ * ψ₉ ** 2 debe parsearse como φ₉ * (ψ₉ ** 2)."""
    ast = parsear("φ₉ * ψ₉ ** 2")
    assert isinstance(ast, NodoOperacion)
    assert ast.operador == "*"
    assert isinstance(ast.derecha, NodoPotencia)


# ============================================================
# 8. FUNCIONES
# ============================================================

def test_parsear_funcion_sin9():
    ast = parsear("sin9(36)")
    assert isinstance(ast, NodoFuncion)
    assert ast.nombre == "sin9"
    assert len(ast.argumentos) == 1


def test_parsear_funcion_cos9():
    ast = parsear("cos9(0)")
    assert isinstance(ast, NodoFuncion)
    assert ast.nombre == "cos9"


def test_parsear_funcion_log9():
    ast = parsear("log9(9)")
    assert isinstance(ast, NodoFuncion)
    assert ast.nombre == "log9"


# ============================================================
# 9. ERRORES
# ============================================================

def test_error_expresion_vacia():
    with pytest.raises(ErrorParser):
        parsear("")


def test_error_parentesis_no_cerrado():
    with pytest.raises(ErrorParser):
        parsear("(φ₉ + ψ₉")


def test_error_operador_sin_operando():
    with pytest.raises(ErrorParser):
        parsear("φ₉ +")


# ============================================================
# 10. AST
# ============================================================

def test_nodo_numero_repr():
    n = NodoNumero(42)
    assert "42" in repr(n)


def test_nodo_simbolo_repr():
    n = NodoSimbolo("φ₉")
    assert "φ₉" in repr(n)


def test_nodo_operacion_repr():
    izq = NodoNumero(1)
    der = NodoNumero(2)
    op = NodoOperacion("+", izq, der)
    assert "+" in repr(op)