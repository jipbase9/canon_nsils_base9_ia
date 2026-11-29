# -*- coding: utf-8 -*-
"""
Teoremas de teoría de nudos del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_teoria_knots.py
    - teoria_knots.py

REGLA CRÍTICA:
    - Nudos básicos: trivial, trébol, figura-ocho, cinco
    - Polinomios: Alexander, Jones, HOMFLY
    - Invariantes: cruces, género, alternante, primo
"""
from fractions import Fraction

from base9.teoria_knots import (
    nudo_trivial, nudo_trefoil, nudo_figura_ocho, nudo_cinco,
    polinomio_alexander, polinomio_jones, polinomio_homfly,
    numero_cruces, genero_nudo,
    es_nudo_alternante, es_nudo_prime,
    suma_conectada, reflexion_nudo, inversion_nudo,
    enlace_hopf, enlace_borromeo, numero_enlazamiento,
    grupo_fundamental_nudo,
)


CAT = "Teoría de Nudos"


# ============================================================
# HELPERS
# ============================================================

def _cruces_trivial():
    return Fraction(numero_cruces(nudo_trivial()))


def _cruces_trefoil():
    return Fraction(numero_cruces(nudo_trefoil()))


def _cruces_figura_ocho():
    return Fraction(numero_cruces(nudo_figura_ocho()))


def _cruces_cinco():
    return Fraction(numero_cruces(nudo_cinco()))


def _genero_trivial():
    return Fraction(genero_nudo(nudo_trivial()))


def _genero_trefoil():
    return Fraction(genero_nudo(nudo_trefoil()))


def _genero_cinco():
    return Fraction(genero_nudo(nudo_cinco()))


def _alexander_trefoil_longitud():
    return Fraction(len(polinomio_alexander(nudo_trefoil())))


def _jones_figura_ocho_longitud():
    return Fraction(len(polinomio_jones(nudo_figura_ocho())))


def _suma_conectada_cruces():
    s = suma_conectada(nudo_trefoil(), nudo_figura_ocho())
    return Fraction(s["cruces"])


def _reflexion_conserva_cruces():
    r = reflexion_nudo(nudo_trefoil())
    return Fraction(r["cruces"])


def _inversion_conserva_cruces():
    i = inversion_nudo(nudo_trefoil())
    return Fraction(i["cruces"])


def _hopf_componentes():
    return Fraction(enlace_hopf()["componentes"])


def _borromeo_componentes():
    return Fraction(enlace_borromeo()["componentes"])


def _enlazamiento_hopf():
    return Fraction(numero_enlazamiento(enlace_hopf()))


def _enlazamiento_borromeo():
    return Fraction(numero_enlazamiento(enlace_borromeo()))


def _trefoil_alternante():
    return Fraction(int(es_nudo_alternante(nudo_trefoil())))


def _trefoil_primo():
    return Fraction(int(es_nudo_prime(nudo_trefoil())))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_TEORIA_KNOTS = {

    "nudo_trivial_cruces": {
        "nombre": "Nudo trivial: 0 cruces",
        "categoria": CAT,
        "lhs": _cruces_trivial,
        "rhs": lambda: Fraction(0),
        "pasos": ["El nudo trivial no tiene cruces"],
    },

    "nudo_trefoil_cruces": {
        "nombre": "Nudo trébol: 3 cruces",
        "categoria": CAT,
        "lhs": _cruces_trefoil,
        "rhs": lambda: Fraction(3),
        "pasos": ["El nudo trébol tiene 3 cruces"],
    },

    "nudo_figura_ocho_cruces": {
        "nombre": "Nudo figura-ocho: 4 cruces",
        "categoria": CAT,
        "lhs": _cruces_figura_ocho,
        "rhs": lambda: Fraction(4),
        "pasos": ["La figura-ocho tiene 4 cruces"],
    },

    "nudo_cinco_cruces": {
        "nombre": "Nudo de 5 cruces",
        "categoria": CAT,
        "lhs": _cruces_cinco,
        "rhs": lambda: Fraction(5),
        "pasos": ["El nudo cinco tiene 5 cruces"],
    },

    "polinomio_alexander_trivial": {
        "nombre": "Alexander(trivial) = [1]",
        "categoria": CAT,
        "lhs": lambda: Fraction(polinomio_alexander(nudo_trivial())[0]),
        "rhs": lambda: Fraction(1),
        "pasos": ["El polinomio de Alexander del trivial es [1]"],
    },

    "polinomio_alexander_trefoil_longitud": {
        "nombre": "len(Alexander(trébol)) = 3",
        "categoria": CAT,
        "lhs": _alexander_trefoil_longitud,
        "rhs": lambda: Fraction(3),
        "pasos": ["Alexander(trébol) = [1, -1, 1] (3 coeficientes)"],
    },

    "polinomio_jones_figura_ocho_longitud": {
        "nombre": "len(Jones(figura-ocho)) = 5",
        "categoria": CAT,
        "lhs": _jones_figura_ocho_longitud,
        "rhs": lambda: Fraction(5),
        "pasos": ["Jones(figura-ocho) = [1, 0, -1, 0, 1] (5 coeficientes)"],
    },

    "genero_trivial": {
        "nombre": "Genero(trivial) = 0",
        "categoria": CAT,
        "lhs": _genero_trivial,
        "rhs": lambda: Fraction(0),
        "pasos": ["El nudo trivial tiene género 0"],
    },

    "genero_trefoil": {
        "nombre": "Genero(trébol) = 1",
        "categoria": CAT,
        "lhs": _genero_trefoil,
        "rhs": lambda: Fraction(1),
        "pasos": ["El trébol tiene género 1"],
    },

    "genero_cinco": {
        "nombre": "Genero(cinco) = 2",
        "categoria": CAT,
        "lhs": _genero_cinco,
        "rhs": lambda: Fraction(2),
        "pasos": ["El nudo cinco tiene género 2"],
    },

    "trefoil_alternante": {
        "nombre": "Trébol es alternante",
        "categoria": CAT,
        "lhs": _trefoil_alternante,
        "rhs": lambda: Fraction(1),
        "pasos": ["es_nudo_alternante(trébol) = True"],
    },

    "trefoil_primo": {
        "nombre": "Trébol es primo",
        "categoria": CAT,
        "lhs": _trefoil_primo,
        "rhs": lambda: Fraction(1),
        "pasos": ["es_nudo_prime(trébol) = True"],
    },

    "suma_conectada_cruces": {
        "nombre": "Suma trébol + figura-ocho = 7 cruces",
        "categoria": CAT,
        "lhs": _suma_conectada_cruces,
        "rhs": lambda: Fraction(7),
        "pasos": ["3 cruces + 4 cruces = 7 cruces"],
    },

    "reflexion_conserva_cruces": {
        "nombre": "Reflexión conserva cruces",
        "categoria": CAT,
        "lhs": _reflexion_conserva_cruces,
        "rhs": lambda: Fraction(3),
        "pasos": ["reflexion(trébol) tiene 3 cruces"],
    },

    "inversion_conserva_cruces": {
        "nombre": "Inversión conserva cruces",
        "categoria": CAT,
        "lhs": _inversion_conserva_cruces,
        "rhs": lambda: Fraction(3),
        "pasos": ["inversion(trébol) tiene 3 cruces"],
    },

    "enlace_hopf_componentes": {
        "nombre": "Hopf: 2 componentes",
        "categoria": CAT,
        "lhs": _hopf_componentes,
        "rhs": lambda: Fraction(2),
        "pasos": ["El enlace de Hopf tiene 2 componentes"],
    },

    "enlace_borromeo_componentes": {
        "nombre": "Borromeo: 3 componentes",
        "categoria": CAT,
        "lhs": _borromeo_componentes,
        "rhs": lambda: Fraction(3),
        "pasos": ["El enlace de Borromeo tiene 3 componentes"],
    },

    "numero_enlazamiento_hopf": {
        "nombre": "Linking number Hopf = 1",
        "categoria": CAT,
        "lhs": _enlazamiento_hopf,
        "rhs": lambda: Fraction(1),
        "pasos": ["Hopf tiene linking number 1"],
    },

    "numero_enlazamiento_borromeo": {
        "nombre": "Linking number Borromeo = 0",
        "categoria": CAT,
        "lhs": _enlazamiento_borromeo,
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Borromeo tiene linking number 0",
            "Pero está enlazado (paradoja)",
        ],
    },

    "no_trefoil_es_trivial": {
        "nombre": "Trébol ≠ trivial",
        "categoria": CAT,
        "lhs": _cruces_trefoil,
        "rhs": _cruces_trivial,
        "pasos": [
            "El trébol tiene 3 cruces",
            "El trivial tiene 0 cruces",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_TEORIA_KNOTS", "CAT"]