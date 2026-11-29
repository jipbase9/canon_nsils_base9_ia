"""
Conversión entre base 9 y base 10.
"""


def a_base9(n):
    """
    Convierte un entero decimal a string en base 9.
    Ejemplo: 102 -> '123' (porque 123_9 = 102_10)
    """
    n = int(n)
    if n == 0:
        return "0"
    negativo = n < 0
    n = abs(n)
    digitos = []
    while n > 0:
        digitos.append(str(n % 9))
        n //= 9
    if negativo:
        return "-" + "".join(reversed(digitos))
    return "".join(reversed(digitos))


def a_base10(s):
    """
    Convierte un string en base 9 a entero decimal.
    Ejemplo: '123' -> 102
    """
    s = str(s).strip()
    negativo = s.startswith("-")
    if negativo:
        s = s[1:]
    resultado = 0
    for c in s:
        d = int(c)
        if d < 0 or d > 8:
            raise ValueError(f"Dígito inválido en base 9: {c}")
        resultado = resultado * 9 + d
    return -resultado if negativo else resultado


def formatear_base9(n):
    """
    Devuelve un string mostrando el número en base 9 con subíndice.
    """
    return f"{a_base9(n)}_9"


def formatear_base10(n):
    """
    Devuelve un string mostrando el número en base 10.
    """
    return f"{n}_10"