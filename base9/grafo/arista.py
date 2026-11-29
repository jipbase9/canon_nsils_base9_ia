# -*- coding: utf-8 -*-
"""
Arista del grafo de conocimiento del canon Base 9.

Una arista representa una RELACIÓN VERIFICADA entre nodos,
extraída de conjeturas_base9.json.

Cada arista tiene:
    - enunciado: la proposición completa
    - lhs_nombres: nombres simbólicos del lado izquierdo
    - rhs_nombres: nombres simbólicos del lado derecho
    - valor: Fraction (el valor común cuando son iguales)
    - operacion: str (⊗, ⊙, ⊕, ⊖, **, =)
    - estrategia: cómo se descubrió
    - categoria: clasificación (Álgebra, Trigonometría, etc.)

REGLA FUNDAMENTAL:
    - Todos los valores son Fraction.
    - CERO float, math, numpy.
"""
from fractions import Fraction


class AristaCanon:
    """
    Relación verificada entre nodos del canon.

    Ejemplo:
        arista = AristaCanon(
            enunciado="φ₉ ⊗ ψ₉ = T₉",
            lhs_nombres=["φ₉", "ψ₉"],
            rhs_nombres=["T₉"],
            valor=Fraction(1, 3),
            operacion="⊗",
            estrategia="exploración canónica (⊗)",
            categoria="Álgebra",
        )
    """

    __slots__ = (
        "enunciado", "lhs_nombres", "rhs_nombres",
        "valor", "operacion", "estrategia", "categoria",
    )

    def __init__(self, enunciado, lhs_nombres, rhs_nombres, valor,
                 operacion="", estrategia="", categoria="desconocida"):
        self.enunciado = enunciado
        self.lhs_nombres = tuple(lhs_nombres)  # inmutable
        self.rhs_nombres = tuple(rhs_nombres)
        self.valor = Fraction(valor)
        self.operacion = operacion
        self.estrategia = estrategia
        self.categoria = categoria

    # ------------------------------------------------------------
    # PROPIEDADES
    # ------------------------------------------------------------

    @property
    def todos_los_nombres(self):
        """Todos los nombres simbólicos involucrados."""
        return self.lhs_nombres + self.rhs_nombres

    @property
    def n_nombres(self):
        """Cuántos símbolos distintos aparecen."""
        return len(set(self.todos_los_nombres))

    @property
    def es_identidad_trivial(self):
        """¿Relaciona el mismo nombre consigo mismo?"""
        return self.n_nombres <= 1

    @property
    def es_potencia(self):
        """¿La operación es una potencia?"""
        return "**" in self.operacion or self.operacion == "**"

    @property
    def es_simetrica(self):
        """
        ¿Es una igualdad simétrica tipo a⊗b = b⊗a?
        Heurística: misma cantidad de nombres a cada lado.
        """
        return len(self.lhs_nombres) == len(self.rhs_nombres)

    # ------------------------------------------------------------
    # MUTADORES
    # ------------------------------------------------------------

    def toca(self, nombre):
        """¿Esta arista involucra al nodo `nombre`?"""
        return nombre in self.lhs_nombres or nombre in self.rhs_nombres

    # ------------------------------------------------------------
    # REPRESENTACIÓN
    # ------------------------------------------------------------

    def __repr__(self):
        lhs = " ⊗ ".join(self.lhs_nombres) if self.lhs_nombres else "?"
        rhs = " ⊗ ".join(self.rhs_nombres) if self.rhs_nombres else "?"
        return f"AristaCanon({lhs!r} = {rhs!r} = {self.valor})"

    def a_dict(self):
        """Serializa a dict."""
        return {
            "enunciado": self.enunciado,
            "lhs_nombres": list(self.lhs_nombres),
            "rhs_nombres": list(self.rhs_nombres),
            "valor": str(self.valor),
            "operacion": self.operacion,
            "estrategia": self.estrategia,
            "categoria": self.categoria,
            "n_nombres": self.n_nombres,
            "es_potencia": self.es_potencia,
        }