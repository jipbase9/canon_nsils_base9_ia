"""
Parser del canon Base 9.

Gramática:
    igualdad    := expresion "=" expresion
    expresion   := termino (("⊗"|"⊕"|"⊖"|"⊙"|"+"|"-") termino)*
    termino     := factor (("**"|"*"|"/") factor)*
    factor      := NUMERO | SIMBOLO | FUNCION "(" expresion ")" | "(" expresion ")"
    funcion     := "sin9" | "cos9" | "tan9" | "log9"

REGLA FUNDAMENTAL:
    - El parser produce AST puro.
    - El evaluador convertirá a Fraction.
"""
from fractions import Fraction

from .lexer import (
    tokenizar, Token,
    TOKEN_NUMERO, TOKEN_SIMBOLO, TOKEN_OPERADOR,
    TOKEN_PAREN_IZQ, TOKEN_PAREN_DER, TOKEN_IGUAL, TOKEN_FIN,
)
from .ast import (
    NodoNumero, NodoSimbolo, NodoOperacion, NodoPotencia,
    NodoFuncion, NodoIgualdad,
)


# ============================================================
# ERRORES
# ============================================================

class ErrorParser(Exception):
    """Error durante el parseo."""
    pass


# ============================================================
# PARSER
# ============================================================

class Parser:
    """
    Parser descendente recursivo del canon.

    Ejemplo:
        parser = Parser("π₉ = φ₉ ** 2")
        ast = parser.parsear()
    """

    def __init__(self, texto):
        self.texto = texto
        self.tokens = tokenizar(texto)
        self.pos = 0

    def actual(self):
        """Token actual."""
        return self.tokens[self.pos]

    def avanzar(self):
        """Avanza al siguiente token."""
        self.pos += 1

    def esperar(self, tipo, valor=None):
        """Verifica que el token actual sea del tipo esperado."""
        token = self.actual()
        if token.tipo != tipo:
            raise ErrorParser(
                f"Se esperaba {tipo}, se encontró {token.tipo} ({token.valor!r})"
            )
        if valor is not None and token.valor != valor:
            raise ErrorParser(
                f"Se esperaba {valor!r}, se encontró {token.valor!r}"
            )
        return token

    # ------------------------------------------------------------
    # REGLAS DE PRODUCCIÓN
    # ------------------------------------------------------------

    def parsear(self):
        """Punto de entrada. Parsea igualdad o expresión."""
        if self.actual().tipo == TOKEN_FIN:
            raise ErrorParser("Expresión vacía")

        # Detectar si hay igualdad
        tiene_igualdad = any(
            t.tipo == TOKEN_IGUAL for t in self.tokens
        )

        if tiene_igualdad:
            ast = self.parsear_igualdad()
        else:
            ast = self.parsear_expresion()

        if self.actual().tipo != TOKEN_FIN:
            raise ErrorParser(
                f"Tokens sobrantes: {self.actual()}"
            )
        return ast

    def parsear_igualdad(self):
        """Parsea: expresion = expresion"""
        izq = self.parsear_expresion()
        self.esperar(TOKEN_IGUAL)
        self.avanzar()
        der = self.parsear_expresion()
        return NodoIgualdad(izq, der)

    def parsear_expresion(self):
        """Parsea suma/resta helicoidal o euclidiana."""
        izq = self.parsear_termino()

        while self.actual().tipo == TOKEN_OPERADOR and \
              self.actual().valor in ("⊕", "⊖", "+", "-"):
            op = self.actual().valor
            self.avanzar()
            der = self.parsear_termino()
            izq = NodoOperacion(op, izq, der)

        return izq

    def parsear_termino(self):
        """Parsea multiplicación/división."""
        izq = self.parsear_potencia()

        while self.actual().tipo == TOKEN_OPERADOR and \
              self.actual().valor in ("⊗", "⊙", "*", "/"):
            op = self.actual().valor
            self.avanzar()
            der = self.parsear_potencia()
            izq = NodoOperacion(op, izq, der)

        return izq

    def parsear_potencia(self):
        """Parsea potencia: base ** exponente."""
        base = self.parsear_factor()

        if self.actual().tipo == TOKEN_OPERADOR and \
           self.actual().valor == "**":
            self.avanzar()
            exponente = self.parsear_factor()
            return NodoPotencia(base, exponente)

        return base

    def parsear_factor(self):
        """Parsea factor: número, símbolo, función o paréntesis."""
        token = self.actual()

        # Paréntesis
        if token.tipo == TOKEN_PAREN_IZQ:
            self.avanzar()
            expr = self.parsear_expresion()
            self.esperar(TOKEN_PAREN_DER)
            self.avanzar()
            return expr

        # Número
        if token.tipo == TOKEN_NUMERO:
            self.avanzar()
            return NodoNumero(token.valor)

        # Símbolo (puede ser función)
        if token.tipo == TOKEN_SIMBOLO:
            nombre = token.valor
            self.avanzar()

            # ¿Es función? (sin9, cos9, tan9, log9)
            if nombre in ("sin9", "cos9", "tan9", "log9", "sin₉", "cos₉", "tan₉", "log₉"):
                # Esperar paréntesis
                if self.actual().tipo == TOKEN_PAREN_IZQ:
                    self.avanzar()
                    args = [self.parsear_expresion()]
                    while self.actual().tipo == TOKEN_OPERADOR and \
                          self.actual().valor == ",":
                        self.avanzar()
                        args.append(self.parsear_expresion())
                    self.esperar(TOKEN_PAREN_DER)
                    self.avanzar()
                    return NodoFuncion(nombre, args)
                else:
                    # Función sin paréntesis: log9 x
                    arg = self.parsear_factor()
                    return NodoFuncion(nombre, [arg])

            # Es un símbolo del canon
            return NodoSimbolo(nombre)

        raise ErrorParser(
            f"Token inesperado: {token.tipo} ({token.valor!r})"
        )


# ============================================================
# FUNCIONES PRINCIPALES
# ============================================================

def parsear(texto):
    """
    Parsea una expresión del canon.

    Args:
        texto (str): Ej: "π₉ = φ₉ ** 2"

    Returns:
        Nodo: AST
    """
    return Parser(texto).parsear()


def parsear_igualdad(texto):
    """
    Parsea una igualdad y devuelve (izq, der).

    Args:
        texto (str): Ej: "π₉ = φ₉²"

    Returns:
        tuple: (NodoIzq, NodoDer)
    """
    ast = parsear(texto)
    if not isinstance(ast, NodoIgualdad):
        raise ErrorParser(f"No es una igualdad: {texto}")
    return ast.izquierda, ast.derecha


def parsear_expresion(texto):
    """Parsea una expresión simple."""
    return parsear(texto)


__all__ = [
    "Parser",
    "parsear",
    "parsear_igualdad",
    "parsear_expresion",
    "ErrorParser",
]
