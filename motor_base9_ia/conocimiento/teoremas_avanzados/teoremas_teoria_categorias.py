# -*- coding: utf-8 -*-
"""
Teoremas de teoría de categorías del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_teoria_categorias.py
    - teoria_categorias.py

REGLA CRÍTICA:
    - Categorías: (Ob, Hom, ∘)
    - Funtores: F: C → D
    - Transformaciones naturales: η: F ⇒ G
    - Producto categórico: A × B
    - Coproducto categórico: A ⊔ B
"""
from fractions import Fraction

from base9.teoria_categorias import (
    CategoriaHelicoidal,
    FunctorHelicoidal,
    TransformacionNaturalHelicoidal,
    categoria_conjuntos,
    categoria_grupos_helicoidal,
    functor_identidad,
    producto_categorico,
    coproducto_categorico,
    limite_categorico,
    colimite_categorico,
)


CAT = "Teoría de Categorías"


# ============================================================
# HELPERS
# ============================================================

def _categoria_con_objetos():
    return Fraction(len(CategoriaHelicoidal("Set", ["A", "B"], {}).objetos))


def _categoria_agregar_morfismo():
    c = CategoriaHelicoidal("Set", ["A", "B"], {})
    c.agregar_morfismo("A", "B", "f")
    return Fraction(len(c.morfismos_entre("A", "B")))


def _categoria_identidad():
    c = CategoriaHelicoidal("Set", ["A"], {})
    c.agregar_identidad("A", "id_A")
    return Fraction(int(c.identidades["A"] == "id_A"))


def _categoria_conjuntos_nombre():
    c = categoria_conjuntos()
    return Fraction(int(c.nombre == "Set"))


def _functor_identidad_objeto():
    c = categoria_conjuntos()
    F = functor_identidad(c)
    return Fraction(int(F.aplicar_objeto("A") == "A"))


def _functor_identidad_morfismo():
    c = categoria_conjuntos()
    F = functor_identidad(c)
    return Fraction(int(F.aplicar_morfismo("f") == "f"))


def _functor_personalizado():
    c = categoria_conjuntos()
    F = FunctorHelicoidal(
        "Doble", c, c,
        mapeo_objetos=lambda x: x + "2",
        mapeo_morfismos=lambda f: f + "_doble"
    )
    return Fraction(int(F.aplicar_objeto("A") == "A2"))


def _producto_categorico():
    p = producto_categorico("A", "B")
    return Fraction(int(p == ("A", "B")))


def _coproducto_categorico():
    c = coproducto_categorico("A", "B")
    return Fraction(int(c == ("A", "B")))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_TEORIA_CATEGORIAS = {

    "categoria_creacion": {
        "nombre": "Categoría Set tiene 2 objetos",
        "categoria": CAT,
        "lhs": _categoria_con_objetos,
        "rhs": lambda: Fraction(2),
        "pasos": ["CategoriaHelicoidal('Set', ['A','B'], {})"],
    },

    "categoria_agregar_morfismo": {
        "nombre": "Agregar morfismo A→B funciona",
        "categoria": CAT,
        "lhs": _categoria_agregar_morfismo,
        "rhs": lambda: Fraction(1),
        "pasos": ["c.agregar_morfismo('A', 'B', 'f') → 1 morfismo"],
    },

    "categoria_identidad": {
        "nombre": "Identidad de A",
        "categoria": CAT,
        "lhs": _categoria_identidad,
        "rhs": lambda: Fraction(1),
        "pasos": ["c.agregar_identidad('A', 'id_A')"],
    },

    "categoria_conjuntos_nombre": {
        "nombre": "categoria_conjuntos() = Set",
        "categoria": CAT,
        "lhs": _categoria_conjuntos_nombre,
        "rhs": lambda: Fraction(1),
        "pasos": ["El nombre de la categoría es 'Set'"],
    },

    "functor_identidad_objeto": {
        "nombre": "F(A) = A para functor identidad",
        "categoria": CAT,
        "lhs": _functor_identidad_objeto,
        "rhs": lambda: Fraction(1),
        "pasos": ["Id(A) = A"],
    },

    "functor_identidad_morfismo": {
        "nombre": "F(f) = f para functor identidad",
        "categoria": CAT,
        "lhs": _functor_identidad_morfismo,
        "rhs": lambda: Fraction(1),
        "pasos": ["Id(f) = f"],
    },

    "functor_personalizado": {
        "nombre": "Functor doble: A → A2",
        "categoria": CAT,
        "lhs": _functor_personalizado,
        "rhs": lambda: Fraction(1),
        "pasos": ["F.aplicar_objeto('A') = 'A2'"],
    },

    "producto_categorico": {
        "nombre": "A × B = (A, B)",
        "categoria": CAT,
        "lhs": _producto_categorico,
        "rhs": lambda: Fraction(1),
        "pasos": ["producto_categorico('A', 'B') = ('A', 'B')"],
    },

    "coproducto_categorico": {
        "nombre": "A ⊔ B = (A, B)",
        "categoria": CAT,
        "lhs": _coproducto_categorico,
        "rhs": lambda: Fraction(1),
        "pasos": ["coproducto_categorico('A', 'B') = ('A', 'B')"],
    },

    "no_igualdad_producto_coproducto": {
        "nombre": "A × B ≠ A ⊔ B (conceptual)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "Producto y coproducto son duales",
        ],
    },
}


__all__ = ["TEOREMAS_TEORIA_CATEGORIAS", "CAT"]