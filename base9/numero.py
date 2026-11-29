"""
Número Helicoidal H9.
Representación: x = 9^a · φ9^b · π9^c · T9^d · e9^e
"""

from fractions import Fraction
from .constantes import PHI9, PI9, T9, E9


class H9:
    """
    Número helicoidal.
    Exponentes enteros (a, b, c, d, e) que definen el número.
    """

    def __init__(self, a=0, b=0, c=0, d=0, e=0):
        self.a = int(a)
        self.b = int(b)
        self.c = int(c)
        self.d = int(d)
        self.e = int(e)

    # ---------- Representación ----------

    def __repr__(self):
        return (f"H9(a={self.a}, b={self.b}, c={self.c}, "
                f"d={self.d}, e={self.e})")

    def __str__(self):
        partes = []
        if self.a != 0:
            partes.append(f"9^{self.a}")
        if self.b != 0:
            partes.append(f"φ9^{self.b}")
        if self.c != 0:
            partes.append(f"π9^{self.c}")
        if self.d != 0:
            partes.append(f"T9^{self.d}")
        if self.e != 0:
            partes.append(f"e9^{self.e}")
        if not partes:
            return "1"
        return " · ".join(partes)

    # ---------- Conversión a base 10 ----------

    def a_fraccion(self):
        """
        Devuelve el valor exacto como fracción.

        NOTA CANON: este método es la única conversión permitida
        en el núcleo. Para obtener un float (visualización en UI),
        usar `float(h9.a_fraccion())` en la capa de interfaz.
        """
        resultado = Fraction(1, 1)
        resultado *= Fraction(9) ** self.a
        resultado *= PHI9 ** self.b
        resultado *= PI9 ** self.c
        resultado *= T9 ** self.d
        resultado *= E9 ** self.e
        return resultado

    # ---------- Operaciones básicas ----------

    def __mul__(self, otro):
        """Multiplicación helicoidal (⊗)."""
        if not isinstance(otro, H9):
            otro = H9(a=int(otro))
        return H9(
            self.a + otro.a,
            self.b + otro.b,
            self.c + otro.c,
            self.d + otro.d,
            self.e + otro.e,
        )

    def __add__(self, otro):
        """Suma helicoidal (⊕) — simplificada."""
        if not isinstance(otro, H9):
            otro = H9(a=int(otro))
        return H9(
            self.a + otro.a,
            self.b + otro.b,
            self.c + otro.c,
            self.d + otro.d,
            self.e + otro.e,
        )

    def __sub__(self, otro):
        """Resta helicoidal (⊖)."""
        if not isinstance(otro, H9):
            otro = H9(a=int(otro))
        return H9(
            self.a - otro.a,
            self.b - otro.b,
            self.c - otro.c,
            self.d - otro.d,
            self.e - otro.e,
        )

    def __truediv__(self, otro):
        """División helicoidal (⊙)."""
        if not isinstance(otro, H9):
            otro = H9(a=int(otro))
        return H9(
            self.a - otro.a,
            self.b - otro.b,
            self.c - otro.c,
            self.d - otro.d,
            self.e - otro.e,
        )

    def __pow__(self, n):
        """Potencia entera."""
        n = int(n)
        return H9(
            self.a * n,
            self.b * n,
            self.c * n,
            self.d * n,
            self.e * n,
        )

    def __eq__(self, otro):
        if not isinstance(otro, H9):
            return False
        return (self.a == otro.a and self.b == otro.b and
                self.c == otro.c and self.d == otro.d and
                self.e == otro.e)

    def __hash__(self):
        return hash((self.a, self.b, self.c, self.d, self.e))

    # ---------- Utilidades ----------

    @classmethod
    def uno(cls):
        """Elemento neutro multiplicativo."""
        return cls(0, 0, 0, 0, 0)

    @classmethod
    def desde_entero(cls, n):
        """Convierte un entero decimal a H9 (solo si es potencia de 9)."""
        n = int(n)
        a = 0
        while n % 9 == 0 and n > 1:
            n //= 9
            a += 1
        if n != 1:
            raise ValueError(f"{n} no es potencia exacta de 9")
        return cls(a=a)