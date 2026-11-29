# -*- coding: utf-8 -*-
"""
Tests del lexer del motor IA.
"""
import pytest

from motor_base9_ia.lenguaje.lexer import (
    tokenizar, Lexer, Token,
    TOKEN_NUMERO, TOKEN_SIMBOLO, TOKEN_OPERADOR,
    TOKEN_PAREN_IZQ, TOKEN_PAREN_DER, TOKEN_IGUAL, TOKEN_FIN,
)


# ============================================================
# 1. TOKENIZACIÓN BÁSICA
# ============================================================

def test_tokenizar_vacio():
    tokens = tokenizar("")
    assert len(tokens) == 1
    assert tokens[0].tipo == TOKEN_FIN


def test_tokenizar_numero():
    tokens = tokenizar("42")
    assert tokens[0].tipo == TOKEN_NUMERO
    assert tokens[0].valor == "42"
    assert tokens[1].tipo == TOKEN_FIN


def test_tokenizar_fraccion():
    """El lexer separa 16/9 en [NUMERO(16), OP(/), NUMERO(9)]."""
    tokens = tokenizar("16/9")
    assert tokens[0].tipo == TOKEN_NUMERO
    assert tokens[0].valor == "16"
    assert tokens[1].tipo == TOKEN_OPERADOR
    assert tokens[1].valor == "/"
    assert tokens[2].tipo == TOKEN_NUMERO
    assert tokens[2].valor == "9"


def test_tokenizar_simbolo_unicode():
    tokens = tokenizar("φ₉")
    assert tokens[0].tipo == TOKEN_SIMBOLO
    assert tokens[0].valor == "φ₉"


def test_tokenizar_simbolo_ascii():
    tokens = tokenizar("PHI9")
    assert tokens[0].tipo == TOKEN_SIMBOLO
    assert tokens[0].valor == "PHI9"


def test_tokenizar_simbolo_alias():
    tokens = tokenizar("phi9")
    assert tokens[0].tipo == TOKEN_SIMBOLO
    assert tokens[0].valor == "phi9"


# ============================================================
# 2. OPERADORES
# ============================================================

def test_tokenizar_multiplicacion():
    tokens = tokenizar("2 * 3")
    assert tokens[0].tipo == TOKEN_NUMERO
    assert tokens[1].tipo == TOKEN_OPERADOR
    assert tokens[1].valor == "*"
    assert tokens[2].tipo == TOKEN_NUMERO


def test_tokenizar_potencia():
    tokens = tokenizar("2 ** 3")
    assert tokens[1].tipo == TOKEN_OPERADOR
    assert tokens[1].valor == "**"


def test_tokenizar_operadores_canon():
    """Usa símbolos del canon (no 'a' y 'b')."""
    tokens = tokenizar("φ₉ ⊗ ψ₉")
    operadores = [t for t in tokens if t.tipo == TOKEN_OPERADOR]
    assert len(operadores) == 1
    assert operadores[0].valor == "⊗"


# ============================================================
# 3. IGUALDAD Y PARÉNTESIS
# ============================================================

def test_tokenizar_igualdad():
    """Usa símbolos del canon (no 'a' y 'b')."""
    tokens = tokenizar("φ₉ = ψ₉")
    assert tokens[1].tipo == TOKEN_IGUAL


def test_tokenizar_parentesis():
    tokens = tokenizar("(φ₉ + ψ₉)")
    assert tokens[0].tipo == TOKEN_PAREN_IZQ
    assert tokens[-2].tipo == TOKEN_PAREN_DER


# ============================================================
# 4. EXPRESIONES COMPLEJAS
# ============================================================

def test_tokenizar_expresion_completa():
    tokens = tokenizar("φ₉ ** 2 + ψ₉ * T₉")
    tipos = [t.tipo for t in tokens]
    assert TOKEN_NUMERO in tipos
    assert TOKEN_SIMBOLO in tipos
    assert TOKEN_OPERADOR in tipos


def test_tokenizar_espacios_multiples():
    tokens = tokenizar("   φ₉   +   ψ₉   ")
    simbolos = [t for t in tokens if t.tipo == TOKEN_SIMBOLO]
    assert len(simbolos) == 2


# ============================================================
# 5. ERRORES
# ============================================================

def test_caracter_desconocido():
    """El lexer rechaza caracteres que no son del canon."""
    with pytest.raises(ValueError):
        tokenizar("$")


def test_simbolo_no_canonico():
    """El lexer rechaza letras que no son símbolos del canon."""
    with pytest.raises(ValueError):
        tokenizar("abc")


# ============================================================
# 6. CLASE LEXER
# ============================================================

def test_lexer_clase():
    lexer = Lexer("φ₉")
    tokens = lexer.tokenizar()
    assert len(tokens) == 2  # SIMBOLO + FIN


def test_token_repr():
    t = Token(TOKEN_NUMERO, "42", 0)
    assert "42" in repr(t)
    assert "NUMERO" in repr(t)