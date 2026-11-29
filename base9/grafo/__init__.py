# -*- coding: utf-8 -*-
"""
Grafo de conocimiento del canon Base 9.

Carga `conjeturas_base9.json` y expone un grafo navegable:
    - Nodos = átomos canónicos (φ₉, ψ₉, sin₉(36), ...)
    - Aristas = relaciones verificadas

Uso básico:
    from base9.grafo import GrafoCanon
    from base9.grafo.consultas import que_vale, equivalencias_multiples

    g = GrafoCanon()
    g.cargar_json("conjeturas_base9.json")
    g.reporte()

    print(g.que_vale(9))  # {'e₉', 'c₉', 'V₉'}
"""

from .nodo import NodoCanon
from .arista import AristaCanon
from .grafo import GrafoCanon
from . import consultas


__all__ = [
    "NodoCanon",
    "AristaCanon",
    "GrafoCanon",
    "consultas",
]