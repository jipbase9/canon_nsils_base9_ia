"""
Operaciones helicoidales como funciones.
"""

from .numero import H9


def multiplicar(x, y):
    """Multiplicación helicoidal (⊗)."""
    if not isinstance(x, H9):
        x = H9(a=int(x))
    if not isinstance(y, H9):
        y = H9(a=int(y))
    return x * y


def sumar(x, y):
    """Suma helicoidal (⊕)."""
    if not isinstance(x, H9):
        x = H9(a=int(x))
    if not isinstance(y, H9):
        y = H9(a=int(y))
    return x + y


def restar(x, y):
    """Resta helicoidal (⊖)."""
    if not isinstance(x, H9):
        x = H9(a=int(x))
    if not isinstance(y, H9):
        y = H9(a=int(y))
    return x - y


def dividir(x, y):
    """División helicoidal (⊙)."""
    if not isinstance(x, H9):
        x = H9(a=int(x))
    if not isinstance(y, H9):
        y = H9(a=int(y))
    return x / y