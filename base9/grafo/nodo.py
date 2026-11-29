# -*- coding: utf-8 -*-
"""
Nodo del grafo de conocimiento del canon Base 9.

Un nodo representa un ÁTOMO CANÓNICO: un nombre simbólico del canon
(φ₉, ψ₉, π₉, sin₉(36), etc.) con su valor exacto (Fraction).

REGLA FUNDAMENTAL:
    - Todos los valores son Fraction.
    - CERO float, math, numpy.
    - Los nodos se indexan por nombre y por valor.
"""
from fractions import Fraction


class NodoCanon:
    """
    Átomo canónico del grafo.

    Atributos:
        nombre: str  → "φ₉", "sin₉(36)", "T_CMB,₉", etc.
        valor: Fraction | None  → valor exacto si se conoce
        categoria: str  → "algebra" | "trigonometrica" | "fisica" | "desconocida"
        frecuencia: int  → cuántas veces aparece en conjeturas
        aristas: set[str]  → nombres de nodos relacionados
    """

    __slots__ = (
        "nombre", "valor", "categoria",
        "frecuencia", "aristas",
    )

    def __init__(self, nombre, valor=None, categoria="desconocida"):
        self.nombre = nombre
        self.valor = Fraction(valor) if valor is not None else None
        self.categoria = categoria
        self.frecuencia = 0
        self.aristas = set()

    # ------------------------------------------------------------
    # MUTADORES
    # ------------------------------------------------------------

    def fijar_valor(self, valor):
        """
        Fija el valor del nodo si aún no lo tiene.
        Si ya lo tiene y el nuevo valor es distinto, avisa
        pero no sobrescribe (se queda el primero verificado).
        """
        valor = Fraction(valor)
        if self.valor is None:
            self.valor = valor
            return True
        return self.valor == valor

    def incrementar_frecuencia(self):
        self.frecuencia += 1

    def agregar_arista(self, nombre_otro):
        if nombre_otro != self.nombre:
            self.aristas.add(nombre_otro)

    # ------------------------------------------------------------
    # PROPIEDADES
    # ------------------------------------------------------------

    @property
    def tiene_valor(self):
        return self.valor is not None

    @property
    def es_entero(self):
        """¿Es un entero? (frontera de renderizado)"""
        return self.valor is not None and self.valor.denominator == 1

    @property
    def es_potencia_de_9(self):
        """¿Es 9^k para algún k entero?"""
        if self.valor is None or self.valor <= 0:
            return False
        num = self.valor.numerator
        den = self.valor.denominator

        def _es_pot_3(n):
            if n <= 0:
                return None
            k = 0
            while n > 1 and n % 3 == 0:
                n //= 3
                k += 1
            return k if n == 1 else None

        k_num = _es_pot_3(num)
        k_den = _es_pot_3(den)
        if k_num is None or k_den is None:
            return False
        return (k_num - k_den) % 2 == 0

    @property
    def grado(self):
        """Número de aristas (nodos relacionados)."""
        return len(self.aristas)

    # ------------------------------------------------------------
    # REPRESENTACIÓN
    # ------------------------------------------------------------

    def __repr__(self):
        v = str(self.valor) if self.valor is not None else "∅"
        return f"NodoCanon({self.nombre!r}, {v}, [{self.categoria}])"

    def a_dict(self):
        """Serializa a dict."""
        return {
            "nombre": self.nombre,
            "valor": str(self.valor) if self.valor is not None else None,
            "categoria": self.categoria,
            "frecuencia": self.frecuencia,
            "grado": self.grado,
            "es_entero": self.es_entero,
            "es_potencia_de_9": self.es_potencia_de_9,
        }