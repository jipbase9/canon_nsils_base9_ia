"""
Evaluador del canon Base 9.
Evalúa el AST producido por el parser.
TODOS los valores son Fraction puro.
REGLA FUNDAMENTAL:
    - CERO float en el evaluador.
    - CERO math/numpy en el evaluador.
    - Solo Fraction y operadores del canon.
"""
from fractions import Fraction
from ..conocimiento.axiomas import obtener_valor, es_axioma
from .ast import (
    NodoNumero, NodoSimbolo, NodoOperacion, NodoPotencia,
    NodoFuncion, NodoIgualdad,
)
# ============================================================
# ERRORES
# ============================================================
class ErrorEvaluacion(Exception):
    """Error durante la evaluación."""
    pass
# ============================================================
# EVALUADOR
# ============================================================
class Evaluador:
    """
    Evalúa AST del canon Base 9.
    Ejemplo:
        from motor_base9_ia.lenguaje.parser import parsear
        from motor_base9_ia.lenguaje.evaluador import evaluar
        ast = parsear("φ₉ + ψ₉")
        valor = evaluar(ast)  # Fraction(283, 144)
    """
    def __init__(self):
        self.pasos = []
    def evaluar(self, nodo):
        """Evalúa un nodo del AST."""
        if nodo is None:
            raise ErrorEvaluacion("Nodo vacío")
        if isinstance(nodo, NodoNumero):
            return self._evaluar_numero(nodo)
        if isinstance(nodo, NodoSimbolo):
            return self._evaluar_simbolo(nodo)
        if isinstance(nodo, NodoOperacion):
            return self._evaluar_operacion(nodo)
        if isinstance(nodo, NodoPotencia):
            return self._evaluar_potencia(nodo)
        if isinstance(nodo, NodoFuncion):
            return self._evaluar_funcion(nodo)
        if isinstance(nodo, NodoIgualdad):
            return self._evaluar_igualdad(nodo)
        raise ErrorEvaluacion(f"Nodo desconocido: {type(nodo).__name__}")
    # ------------------------------------------------------------
    # EVALUADORES ESPECÍFICOS
    # ------------------------------------------------------------
    def _evaluar_numero(self, nodo):
        return nodo.valor
    def _evaluar_simbolo(self, nodo):
        if not es_axioma(nodo.nombre):
            raise ErrorEvaluacion(
                f"Símbolo no es axioma: {nodo.nombre}"
            )
        return obtener_valor(nodo.nombre)
    def _evaluar_operacion(self, nodo):
        izq = self.evaluar(nodo.izquierda)
        der = self.evaluar(nodo.derecha)
        op = nodo.operador
        # Operadores del canon
        if op == "⊗":
            return izq * der  # multiplicación helicoidal → multiplicación
        if op == "⊕":
            return izq + der  # suma helicoidal → suma
        if op == "⊖":
            return izq - der  # resta helicoidal
        if op == "⊙":
            if der == 0:
                raise ErrorEvaluacion("División por cero")
            return izq / der  # división helicoidal
        # Operadores euclidianos (permitidos por compatibilidad)
        if op == "+":
            return izq + der
        if op == "-":
            return izq - der
        if op == "*":
            return izq * der
        if op == "/":
            if der == 0:
                raise ErrorEvaluacion("División por cero")
            return izq / der
        raise ErrorEvaluacion(f"Operador desconocido: {op}")
    def _evaluar_potencia(self, nodo):
        base = self.evaluar(nodo.base)
        exp = self.evaluar(nodo.exponente)
        # Exponente debe ser entero para Fraction
        if exp.denominator != 1:
            raise ErrorEvaluacion(
                f"Exponente no entero: {exp}"
            )
        return base ** int(exp)
    def _evaluar_funcion(self, nodo):
        from base9.trigonometria import sin9, cos9, tan9
        from base9.termodinamica import log9_exacto
        nombre = nodo.nombre
        args = [self.evaluar(a) for a in nodo.argumentos]
        if nombre in ("sin9", "sin₉"):
            if len(args) != 1:
                raise ErrorEvaluacion("sin9 requiere 1 argumento")
            return sin9(args[0])
        if nombre in ("cos9", "cos₉"):
            if len(args) != 1:
                raise ErrorEvaluacion("cos9 requiere 1 argumento")
            return cos9(args[0])
        if nombre in ("tan9", "tan₉"):
            if len(args) != 1:
                raise ErrorEvaluacion("tan9 requiere 1 argumento")
            return tan9(args[0])
        if nombre in ("log9", "log₉"):
            if len(args) != 1:
                raise ErrorEvaluacion("log9 requiere 1 argumento")
            return log9_exacto(args[0])
        raise ErrorEvaluacion(f"Función desconocida: {nombre}")
    def _evaluar_igualdad(self, nodo):
        izq = self.evaluar(nodo.izquierda)
        der = self.evaluar(nodo.derecha)
        return (izq, der, izq == der)
# ============================================================
# ✅ NUEVA FUNCIÓN — Estrategia: Producto de constantes helicoidales
# ============================================================

def estrategia_producto_constantes(izquierda, operador, derecha):
    """Evalúa: constante ⊗ constante → su valor helicoidal"""
    if operador != '⊗':
        return None
    
    from ..conocimiento.axiomas import obtener_valor
    
    try:
        val_izq = obtener_valor(izquierda)
        val_der = obtener_valor(derecha)
        return val_izq * val_der
    except (KeyError, ValueError):
        return None

# ============================================================
# FUNCIONES PRINCIPALES
# ============================================================
def evaluar(nodo):
    """
    Evalúa un AST y devuelve el Fraction.
    Args:
        nodo (Nodo): AST
    Returns:
        Fraction: Valor exacto
    """
    return Evaluador().evaluar(nodo)
def evaluar_texto(texto):
    """
    Parsea y evalúa una expresión.
    Args:
        texto (str): Ej: "φ₉ + ψ₉"
    Returns:
        Fraction: Valor exacto
    """
    from .parser import parsear_expresion
    ast = parsear_expresion(texto)
    return evaluar(ast)
def evaluar_igualdad(texto):
    """
    Parsea y evalúa una igualdad.
    Returns:
        dict: {izq, der, resultado}
    """
    from .parser import parsear
    ast = parsear(texto)
    if not isinstance(ast, NodoIgualdad):
        raise ErrorEvaluacion(f"No es igualdad: {texto}")
    izq = evaluar(ast.izquierda)
    der = evaluar(ast.derecha)
    return {
        "izq": izq,
        "der": der,
        "resultado": izq == der,
    }
__all__ = [
    "Evaluador",
    "evaluar",
    "evaluar_texto",
    "evaluar_igualdad",
    "ErrorEvaluacion",
    "estrategia_producto_constantes",
]
