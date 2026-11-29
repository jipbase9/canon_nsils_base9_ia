"""
Lógica Helicoidal Base 9 (LH9).
Valores de verdad: V9 = {0, 1, 2, 3, 4, 5, 6, 7, 8}
"""

V9 = set(range(9))


def _validar(a):
    if a not in V9:
        raise ValueError(f"Valor de verdad inválido: {a}. Debe estar en V9.")


def neg9(a):
    """Negación helicoidal: ¬9(a) = 8 ⊖ a."""
    _validar(a)
    return 8 - a


def and9(a, b):
    """Conjunción: a ∧9 b = min(a, b)."""
    _validar(a); _validar(b)
    return min(a, b)


def or9(a, b):
    """Disyunción: a ∨9 b = max(a, b)."""
    _validar(a); _validar(b)
    return max(a, b)


def imp9(a, b):
    """Implicación: a →9 b = max(¬9(a), b)."""
    _validar(a); _validar(b)
    return max(neg9(a), b)


def iff9(a, b):
    """Bicondicional: a ↔9 b = (a →9 b) ∧9 (b →9 a)."""
    return and9(imp9(a, b), imp9(b, a))


def es_verdadero(a, umbral=4):
    """Un valor es 'verdadero' si es >= umbral (por defecto 4)."""
    _validar(a)
    return a >= umbral


def tabla_verdad(operacion, nombre):
    """Genera una tabla de verdad de 9x9."""
    print(f"\nTabla de verdad: {nombre}")
    print("   " + " ".join(f"{b:>2}" for b in range(9)))
    for a in range(9):
        fila = [operacion(a, b) for b in range(9)]
        print(f"{a:>2} " + " ".join(f"{v:>2}" for v in fila))