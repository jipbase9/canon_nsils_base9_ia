"""
Árbol Sintáctico Abstracto (AST) del canon Base 9.

Tipos de nodo:
    - NodoNumero: valor Fraction
    - NodoSimbolo: referencia a axioma
    - NodoOperacion: operación binaria (⊗, ⊕, ⊖, ⊙)
    - NodoPotencia: potencia (φ₉²)
    - NodoFuncion: llamada a función (sin9, cos9, log9)
"""
from fractions import Fraction


# ============================================================
# NODOS BASE
# ============================================================

class Nodo:
    """Nodo base del AST."""

    def __init__(self, tipo):
        self.tipo = tipo

    def __repr__(self):
        return f"{self.__class__.__name__}({self.__dict__})"


# ============================================================
# NODOS HOJA
# ============================================================

class NodoNumero(Nodo):
    """Número literal (entero o fracción)."""

    def __init__(self, valor):
        super().__init__("numero")
        self.valor = Fraction(valor)

    def __repr__(self):
        return f"Numero({self.valor})"


class NodoSimbolo(Nodo):
    """Símbolo del canon (φ₉, π₉, etc.)."""

    def __init__(self, nombre):
        super().__init__("simbolo")
        self.nombre = nombre

    def __repr__(self):
        return f"Simbolo({self.nombre})"


# ============================================================
# NODOS INTERNOS
# ============================================================

class NodoOperacion(Nodo):
    """Operación binaria del canon."""

    def __init__(self, operador, izquierda, derecha):
        super().__init__("operacion")
        self.operador = operador  # ⊗, ⊕, ⊖, ⊙, +, -, *, /, **
        self.izquierda = izquierda
        self.derecha = derecha

    def __repr__(self):
        return f"Operacion({self.izquierda} {self.operador} {self.derecha})"


class NodoPotencia(Nodo):
    """Potencia: base ** exponente."""

    def __init__(self, base, exponente):
        super().__init__("potencia")
        self.base = base
        self.exponente = exponente

    def __repr__(self):
        return f"Potencia({self.base} ** {self.exponente})"


class NodoFuncion(Nodo):
    """Llamada a función del canon: sin9, cos9, log9."""

    def __init__(self, nombre, argumentos):
        super().__init__("funcion")
        self.nombre = nombre
        self.argumentos = argumentos

    def __repr__(self):
        return f"Funcion({self.nombre}, {self.argumentos})"


class NodoIgualdad(Nodo):
    """Igualdad: lhs = rhs."""

    def __init__(self, izquierda, derecha):
        super().__init__("igualdad")
        self.izquierda = izquierda
        self.derecha = derecha

    def __repr__(self):
        return f"Igualdad({self.izquierda} = {self.derecha})"


# ============================================================
# VISITANTE (para debugging y transformaciones)
# ============================================================

class VisitanteAST:
    """Visitante del AST para debugging."""

    def __init__(self):
        self.profundidad = 0

    def visitar(self, nodo):
        if nodo is None:
            return "None"

        indent = "  " * self.profundidad
        self.profundidad += 1

        if isinstance(nodo, NodoNumero):
            resultado = f"{indent}Numero({nodo.valor})"
        elif isinstance(nodo, NodoSimbolo):
            resultado = f"{indent}Simbolo({nodo.nombre})"
        elif isinstance(nodo, NodoOperacion):
            resultado = f"{indent}Operacion({nodo.operador})"
            resultado += "\n" + self.visitar(nodo.izquierda)
            resultado += "\n" + self.visitar(nodo.derecha)
        elif isinstance(nodo, NodoPotencia):
            resultado = f"{indent}Potencia"
            resultado += "\n" + self.visitar(nodo.base)
            resultado += "\n" + self.visitar(nodo.exponente)
        elif isinstance(nodo, NodoFuncion):
            resultado = f"{indent}Funcion({nodo.nombre})"
            for arg in nodo.argumentos:
                resultado += "\n" + self.visitar(arg)
        elif isinstance(nodo, NodoIgualdad):
            resultado = f"{indent}Igualdad"
            resultado += "\n" + self.visitar(nodo.izquierda)
            resultado += "\n" + self.visitar(nodo.derecha)
        else:
            resultado = f"{indent}Desconocido({nodo})"

        self.profundidad -= 1
        return resultado


def imprimir_ast(nodo):
    """Imprime el AST en formato árbol."""
    print(VisitanteAST().visitar(nodo))


__all__ = [
    "Nodo",
    "NodoNumero", "NodoSimbolo",
    "NodoOperacion", "NodoPotencia", "NodoFuncion", "NodoIgualdad",
    "VisitanteAST", "imprimir_ast",
]