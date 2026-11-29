# -*- coding: utf-8 -*-
"""
Teoremas de teoría de pruebas del canon Base 9.

Extraídos LITERALMENTE de:
    - base9/teoria_pruebas.py

REGLA CRÍTICA:
    - Cálculo de secuentes (Gentzen)
    - Curry-Howard
    - Tipos dependientes
    - NO se usa math, numpy ni float
"""
from fractions import Fraction

from base9.teoria_pruebas import (
    Secuente,
    regla_axioma,
    regla_corte,
    regla_introduccion_conjuncion,
    regla_eliminacion_conjuncion,
    regla_introduccion_disyuncion,
    regla_eliminacion_disyuncion,
    regla_introduccion_implicacion,
    regla_eliminacion_implicacion,
    Tipo,
    TipoFuncion,
    TipoProducto,
    TipoSuma,
    curry_howard,
    termino_identidad,
    termino_composicion,
    termino_aplicacion,
    verificar_prueba,
    prueba_valida,
    teorema_deduccion,
    teorema_completitud,
    teorema_incompletitud,
    teorema_corte_eliminacion,
)


CAT = "Teoría de Pruebas"


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _secuente_axioma_antecedentes():
    """Secuente A ⊢ A tiene 1 antecedente."""
    s = regla_axioma()
    return Fraction(len(s.antecedentes))


def _secuente_axioma_consecuentes():
    """Secuente A ⊢ A tiene 1 consecuente."""
    s = regla_axioma()
    return Fraction(len(s.consecuentes))


def _secuente_axioma_igual():
    """Antecedentes == consecuentes (A ⊢ A)."""
    s = regla_axioma()
    return Fraction(int(s.antecedentes == s.consecuentes))


def _secuente_custom():
    """Secuente custom A,B ⊢ C."""
    s = Secuente(["A", "B"], ["C"])
    return Fraction(len(s.antecedentes) + len(s.consecuentes))


def _regla_corte_es_str():
    """Regla de corte devuelve string."""
    return Fraction(int(isinstance(regla_corte(), str)))


def _regla_conj_intro_str():
    return Fraction(int(isinstance(regla_introduccion_conjuncion(), str)))


def _regla_conj_elim_str():
    return Fraction(int(isinstance(regla_eliminacion_conjuncion(), str)))


def _regla_disj_intro_str():
    return Fraction(int(isinstance(regla_introduccion_disyuncion(), str)))


def _regla_disj_elim_str():
    return Fraction(int(isinstance(regla_eliminacion_disyuncion(), str)))


def _regla_imp_intro_str():
    return Fraction(int(isinstance(regla_introduccion_implicacion(), str)))


def _regla_imp_elim_str():
    return Fraction(int(isinstance(regla_eliminacion_implicacion(), str)))


def _total_reglas():
    """8 reglas de inferencia."""
    reglas = [
        regla_axioma(),
        regla_corte(),
        regla_introduccion_conjuncion(),
        regla_eliminacion_conjuncion(),
        regla_introduccion_disyuncion(),
        regla_eliminacion_disyuncion(),
        regla_introduccion_implicacion(),
        regla_eliminacion_implicacion(),
    ]
    return Fraction(len(reglas))


def _tipo_nombre_a():
    t = Tipo("A")
    return Fraction(int(t.nombre == "A"))


def _tipo_funcion_nombre():
    """TipoFuncion(A, B) → 'A → B'."""
    t = TipoFuncion("A", "B")
    return Fraction(int(t.A == "A" and t.B == "B"))


def _tipo_producto_nombre():
    """TipoProducto(A, B) → 'A × B'."""
    t = TipoProducto("A", "B")
    return Fraction(int(t.A == "A" and t.B == "B"))


def _tipo_suma_nombre():
    """TipoSuma(A, B) → 'A + B'."""
    t = TipoSuma("A", "B")
    return Fraction(int(t.A == "A" and t.B == "B"))


def _curry_howard_str():
    """curry_howard devuelve string."""
    r = curry_howard("A")
    return Fraction(int(isinstance(r, str)))


def _termino_identidad_str():
    """termino_identidad devuelve string."""
    r = termino_identidad("A")
    return Fraction(int(isinstance(r, str)))


def _termino_composicion_str():
    """termino_composicion devuelve string."""
    r = termino_composicion("f", "g")
    return Fraction(int(isinstance(r, str)))


def _termino_aplicacion_str():
    """termino_aplicacion devuelve string."""
    r = termino_aplicacion("f", "x")
    return Fraction(int(isinstance(r, str)))


def _verificar_prueba_dict():
    """verificar_prueba devuelve dict con clave 'valida'."""
    s = regla_axioma()
    r = verificar_prueba(s, [])
    return Fraction(int(isinstance(r, dict) and "valida" in r))


def _prueba_valida_true():
    """Prueba con reglas no-None es válida."""
    return Fraction(int(prueba_valida(["r1", "r2"])))


def _prueba_valida_false():
    """Prueba con alguna regla None NO es válida."""
    return Fraction(int(not prueba_valida(["r1", None])))


def _teorema_deduccion_str():
    """teorema_deduccion devuelve string."""
    return Fraction(int(isinstance(teorema_deduccion(), str)))


def _teorema_completitud_str():
    """teorema_completitud devuelve string."""
    return Fraction(int(isinstance(teorema_completitud(), str)))


def _teorema_incompletitud_str():
    """teorema_incompletitud devuelve string."""
    return Fraction(int(isinstance(teorema_incompletitud(), str)))


def _teorema_corte_eliminacion_str():
    """teorema_corte_eliminacion devuelve string."""
    return Fraction(int(isinstance(teorema_corte_eliminacion(), str)))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_TEORIA_PRUEBAS = {

    # ============================================================
    # SECUENTES
    # ============================================================

    "secuente_axioma_antecedentes_1": {
        "nombre": "Axioma tiene 1 antecedente",
        "categoria": CAT,
        "lhs": _secuente_axioma_antecedentes,
        "rhs": lambda: Fraction(1),
        "pasos": ["A ⊢ A tiene 1 antecedente A"],
    },

    "secuente_axioma_consecuentes_1": {
        "nombre": "Axioma tiene 1 consecuente",
        "categoria": CAT,
        "lhs": _secuente_axioma_consecuentes,
        "rhs": lambda: Fraction(1),
        "pasos": ["A ⊢ A tiene 1 consecuente A"],
    },

    "secuente_axioma_igual": {
        "nombre": "Axioma: antecedentes == consecuentes",
        "categoria": CAT,
        "lhs": _secuente_axioma_igual,
        "rhs": lambda: Fraction(1),
        "pasos": ["A ⊢ A: antecedentes = consecuentes = A"],
    },

    "secuente_custom_3": {
        "nombre": "Secuente A,B ⊢ C tiene 3 elementos",
        "categoria": CAT,
        "lhs": _secuente_custom,
        "rhs": lambda: Fraction(3),
        "pasos": ["2 antecedentes + 1 consecuente = 3"],
    },

    # ============================================================
    # REGLAS DE INFERENCIA
    # ============================================================

    "regla_corte_es_str": {
        "nombre": "regla_corte() devuelve str",
        "categoria": CAT,
        "lhs": _regla_corte_es_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Firma de la regla de corte"],
    },

    "regla_conj_intro_str": {
        "nombre": "regla_introduccion_conjuncion() devuelve str",
        "categoria": CAT,
        "lhs": _regla_conj_intro_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Firma de la regla"],
    },

    "regla_conj_elim_str": {
        "nombre": "regla_eliminacion_conjuncion() devuelve str",
        "categoria": CAT,
        "lhs": _regla_conj_elim_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Firma de la regla"],
    },

    "regla_disj_intro_str": {
        "nombre": "regla_introduccion_disyuncion() devuelve str",
        "categoria": CAT,
        "lhs": _regla_disj_intro_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Firma de la regla"],
    },

    "regla_disj_elim_str": {
        "nombre": "regla_eliminacion_disyuncion() devuelve str",
        "categoria": CAT,
        "lhs": _regla_disj_elim_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Firma de la regla"],
    },

    "regla_imp_intro_str": {
        "nombre": "regla_introduccion_implicacion() devuelve str",
        "categoria": CAT,
        "lhs": _regla_imp_intro_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Firma de la regla"],
    },

    "regla_imp_elim_str": {
        "nombre": "regla_eliminacion_implicacion() devuelve str",
        "categoria": CAT,
        "lhs": _regla_imp_elim_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Firma de la regla"],
    },

    "total_reglas_8": {
        "nombre": "8 reglas de inferencia",
        "categoria": CAT,
        "lhs": _total_reglas,
        "rhs": lambda: Fraction(8),
        "pasos": [
            "axioma, corte, ∧-intro, ∧-elim, ∨-intro, ∨-elim, →-intro, →-elim",
        ],
    },

    # ============================================================
    # TIPOS
    # ============================================================

    "tipo_nombre_a": {
        "nombre": "Tipo('A').nombre = 'A'",
        "categoria": CAT,
        "lhs": _tipo_nombre_a,
        "rhs": lambda: Fraction(1),
        "pasos": ["Constructor de tipo simple"],
    },

    "tipo_funcion": {
        "nombre": "TipoFuncion(A, B)",
        "categoria": CAT,
        "lhs": _tipo_funcion_nombre,
        "rhs": lambda: Fraction(1),
        "pasos": ["A → B con componentes A y B"],
    },

    "tipo_producto": {
        "nombre": "TipoProducto(A, B)",
        "categoria": CAT,
        "lhs": _tipo_producto_nombre,
        "rhs": lambda: Fraction(1),
        "pasos": ["A × B con componentes A y B"],
    },

    "tipo_suma": {
        "nombre": "TipoSuma(A, B)",
        "categoria": CAT,
        "lhs": _tipo_suma_nombre,
        "rhs": lambda: Fraction(1),
        "pasos": ["A + B con componentes A y B"],
    },

    # ============================================================
    # CURRY-HOWARD
    # ============================================================

    "curry_howard_str": {
        "nombre": "curry_howard(A) devuelve str",
        "categoria": CAT,
        "lhs": _curry_howard_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Correspondencia tipo ↔ proposición"],
    },

    "termino_identidad_str": {
        "nombre": "termino_identidad(A) devuelve str",
        "categoria": CAT,
        "lhs": _termino_identidad_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["λx:A. x"],
    },

    "termino_composicion_str": {
        "nombre": "termino_composicion(f, g) devuelve str",
        "categoria": CAT,
        "lhs": _termino_composicion_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["λx. g(f(x))"],
    },

    "termino_aplicacion_str": {
        "nombre": "termino_aplicacion(f, x) devuelve str",
        "categoria": CAT,
        "lhs": _termino_aplicacion_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["f(x)"],
    },

    # ============================================================
    # VERIFICACIÓN
    # ============================================================

    "verificar_prueba_dict": {
        "nombre": "verificar_prueba devuelve dict con 'valida'",
        "categoria": CAT,
        "lhs": _verificar_prueba_dict,
        "rhs": lambda: Fraction(1),
        "pasos": ["Verificación paso a paso"],
    },

    "prueba_valida_true": {
        "nombre": "prueba_valida(['r1','r2']) = True",
        "categoria": CAT,
        "lhs": _prueba_valida_true,
        "rhs": lambda: Fraction(1),
        "pasos": ["Todas las reglas son no-None"],
    },

    "prueba_valida_false": {
        "nombre": "prueba_valida(['r1', None]) = False",
        "categoria": CAT,
        "lhs": _prueba_valida_false,
        "rhs": lambda: Fraction(1),
        "pasos": ["Alguna regla es None"],
    },

    # ============================================================
    # TEOREMAS META
    # ============================================================

    "teorema_deduccion_str": {
        "nombre": "teorema_deduccion() devuelve str",
        "categoria": CAT,
        "lhs": _teorema_deduccion_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Γ, A ⊢ B → Γ ⊢ A → B"],
    },

    "teorema_completitud_str": {
        "nombre": "teorema_completitud() devuelve str",
        "categoria": CAT,
        "lhs": _teorema_completitud_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Toda fórmula válida es demostrable"],
    },

    "teorema_incompletitud_str": {
        "nombre": "teorema_incompletitud() devuelve str",
        "categoria": CAT,
        "lhs": _teorema_incompletitud_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["Existen proposiciones verdaderas no demostrables"],
    },

    "teorema_corte_eliminacion_str": {
        "nombre": "teorema_corte_eliminacion() devuelve str",
        "categoria": CAT,
        "lhs": _teorema_corte_eliminacion_str,
        "rhs": lambda: Fraction(1),
        "pasos": ["La regla de corte es eliminable (Gentzen)"],
    },
}


__all__ = ["TEOREMAS_TEORIA_PRUEBAS", "CAT"]