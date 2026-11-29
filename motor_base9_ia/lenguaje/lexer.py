"""
Lexer del canon Base 9.

Tokeniza expresiones matemáticas del canon.
Acepta notación Unicode (φ₉) y ASCII (PHI9, phi9).

REGLA FUNDAMENTAL:
    - CERO float en el lexer.
    - Solo procesa strings y produce tokens.
"""
import re


# ============================================================
# TIPOS DE TOKEN
# ============================================================

TOKEN_NUMERO = "NUMERO"
TOKEN_SIMBOLO = "SIMBOLO"
TOKEN_OPERADOR = "OPERADOR"
TOKEN_PAREN_IZQ = "PAREN_IZQ"
TOKEN_PAREN_DER = "PAREN_DER"
TOKEN_IGUAL = "IGUAL"
TOKEN_FIN = "FIN"


# ============================================================
# PATRONES
# ============================================================

# Símbolos del canon (Unicode + ASCII)
SIMBOLOS_CANON = [
    "φ₉", "ψ₉", "δ₉", "π₉", "T₉", "e₉", "N₀₉",
    "Θ₉", "u₉", "f₀", "c_s,9", "c₉", "i₉",
    "PHI9", "PSI9", "DELTA9", "PI9", "T9", "E9", "N09",
    "THETA9", "U9", "F0", "CS9", "C9", "I9",
    "sin9", "cos9", "tan9",
    "sin₉", "cos₉", "tan₉",
    "log9",
    "phi9", "psi9", "delta9", "pi9", "theta9", "u9", "f0", "cs9", "c9", "i9",
    "γ₉", "α₉", "β₉",
    "gamma9", "alpha9", "beta9",
]

# Operadores del canon
OPERADORES_CANON = ["⊗", "⊕", "⊖", "⊙"]

# Operadores euclidianos (detectar como ADVERTENCIA)
OPERADORES_EUCLIDIANOS = ["+", "-", "*", "/", "**"]


# ============================================================
# CLASE TOKEN
# ============================================================

class Token:
    """Token del canon."""

    def __init__(self, tipo, valor, posicion=0):
        self.tipo = tipo
        self.valor = valor
        self.posicion = posicion

    def __repr__(self):
        return f"Token({self.tipo}, {self.valor!r})"


# ============================================================
# LEXER
# ============================================================

class Lexer:
    """
    Tokeniza expresiones del canon.

    Ejemplo:
        lexer = Lexer("π₉ = φ₉²")
        tokens = lexer.tokenizar()
    """

    def __init__(self, texto):
        self.texto = texto
        self.pos = 0

    def tokenizar(self):
        """Devuelve la lista de tokens."""
        tokens = []
        texto = self.texto

        while self.pos < len(texto):
            # Saltar espacios
            if texto[self.pos].isspace():
                self.pos += 1
                continue

            # Igualdad
            if texto[self.pos] == "=":
                tokens.append(Token(TOKEN_IGUAL, "=", self.pos))
                self.pos += 1
                continue

            # Paréntesis
            if texto[self.pos] == "(":
                tokens.append(Token(TOKEN_PAREN_IZQ, "(", self.pos))
                self.pos += 1
                continue
            if texto[self.pos] == ")":
                tokens.append(Token(TOKEN_PAREN_DER, ")", self.pos))
                self.pos += 1
                continue

            # Operadores del canon
            encontrado_op = False
            for op in OPERADORES_CANON:
                if texto.startswith(op, self.pos):
                    tokens.append(Token(TOKEN_OPERADOR, op, self.pos))
                    self.pos += len(op)
                    encontrado_op = True
                    break
            if encontrado_op:
                continue

            # Operadores euclidianos
            for op in ["**", "*", "+", "-", "/"]:
                if texto.startswith(op, self.pos):
                    tokens.append(Token(TOKEN_OPERADOR, op, self.pos))
                    self.pos += len(op)
                    encontrado_op = True
                    break
            if encontrado_op:
                continue

            # Símbolos del canon (buscar los más largos primero)
            simbolos_ordenados = sorted(SIMBOLOS_CANON, key=len, reverse=True)
            encontrado_simbolo = False
            for simbolo in simbolos_ordenados:
                if texto.startswith(simbolo, self.pos):
                    tokens.append(Token(TOKEN_SIMBOLO, simbolo, self.pos))
                    self.pos += len(simbolo)
                    encontrado_simbolo = True
                    break
            if encontrado_simbolo:
                continue

            # Números enteros
            match = re.match(r"\d+", texto[self.pos:])
            if match:
                valor = match.group()
                tokens.append(Token(TOKEN_NUMERO, valor, self.pos))
                self.pos += len(valor)
                continue

            # Fracción "16/9"
            match = re.match(r"\d+/\d+", texto[self.pos:])
            if match:
                valor = match.group()
                tokens.append(Token(TOKEN_NUMERO, valor, self.pos))
                self.pos += len(valor)
                continue

            # Carácter desconocido
            raise ValueError(
                f"Carácter desconocido en posición {self.pos}: "
                f"{texto[self.pos]!r}"
            )

        tokens.append(Token(TOKEN_FIN, "", self.pos))
        return tokens


# ============================================================
# FUNCIÓN PRINCIPAL
# ============================================================

def tokenizar(texto):
    """Tokeniza una expresión del canon."""
    return Lexer(texto).tokenizar()


def detectar_operadores_euclidianos(texto):
    """
    Detecta operadores euclidianos en una expresión.

    Returns:
        list: Lista de (operador, posición)
    """
    encontrados = []
    for i, c in enumerate(texto):
        if c in OPERADORES_EUCLIDIANOS:
            # Verificar que no sea parte de un símbolo del canon
            encontrados.append((c, i))
    return encontrados


__all__ = [
    "Token",
    "Lexer",
    "tokenizar",
    "detectar_operadores_euclidianos",
    "TOKEN_NUMERO", "TOKEN_SIMBOLO", "TOKEN_OPERADOR",
    "TOKEN_PAREN_IZQ", "TOKEN_PAREN_DER", "TOKEN_IGUAL", "TOKEN_FIN",
    "SIMBOLOS_CANON", "OPERADORES_CANON", "OPERADORES_EUCLIDIANOS",
]