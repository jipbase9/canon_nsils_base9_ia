# -*- coding: utf-8 -*-
"""
Tests del curador de conjeturas.
"""
import pytest
from fractions import Fraction

from motor_base9_ia.nucleo.curador import (
    CuradorCanonico,
    curar,
    filtrar_interesantes,
    INTERES_ALTO,
    INTERES_MEDIO,
    INTERES_BAJO,
    INTERES_TRIVIAL,
)
from motor_base9_ia.nucleo.conjetura import Conjetura


# ============================================================
# 1. INSTANCIACIÓN
# ============================================================

def test_curador_crear():
    c = CuradorCanonico()
    assert c.axiomas is not None
    assert len(c.valores_axiomas) > 0


# ============================================================
# 2. CURACIÓN
# ============================================================

def test_curar_lista_vacia():
    c = CuradorCanonico()
    resultado = c.curar([])
    assert len(resultado[INTERES_ALTO]) == 0
    assert len(resultado[INTERES_TRIVIAL]) == 0


def test_curar_trivial_por_cero():
    """Una conjetura con 0 debe ser trivial."""
    c = CuradorCanonico()
    conjetura = Conjetura("φ₉ * 0 = 0", Fraction(0), Fraction(0))
    resultado = c.curar([conjetura])
    assert len(resultado[INTERES_TRIVIAL]) == 1


def test_curar_trivial_por_uno():
    c = CuradorCanonico()
    conjetura = Conjetura("φ₉ * 1 = φ₉", Fraction(16, 9), Fraction(16, 9))
    resultado = c.curar([conjetura])
    assert len(resultado[INTERES_TRIVIAL]) == 1


def test_curar_interesante_phi9_psi9():
    """φ₉ * ψ₉ = T₉ debe ser interesante."""
    c = CuradorCanonico()
    conjetura = Conjetura(
        "φ₉ * ψ₉ = T₉",
        Fraction(1, 3),
        Fraction(1, 3),
    )
    resultado = c.curar([conjetura])
    # No debe ser trivial
    assert len(resultado[INTERES_TRIVIAL]) == 0


def test_filtrar_interesantes():
    c = CuradorCanonico()
    conjeturas = [
        Conjetura("trivial", Fraction(0), Fraction(0)),
        Conjetura("interesante", Fraction(16, 9), Fraction(16, 9)),
    ]
    filtradas = c.filtrar_interesantes(conjeturas, min_nivel=INTERES_BAJO)
    # Debe excluir las triviales
    assert all(c.enunciado != "trivial" for c in filtradas)


# ============================================================
# 3. REPORTE
# ============================================================

def test_reporte():
    c = CuradorCanonico()
    conjeturas = [
        Conjetura("t1", Fraction(0), Fraction(0)),
        Conjetura("t2", Fraction(16, 9), Fraction(16, 9)),
    ]
    reporte = c.reporte(conjeturas)
    assert "alto" in reporte
    assert "medio" in reporte
    assert "bajo" in reporte
    assert "trivial" in reporte


# ============================================================
# 4. API PÚBLICA
# ============================================================

def test_curar_api():
    conjeturas = [Conjetura("test", Fraction(1), Fraction(1))]
    resultado = curar(conjeturas)
    assert INTERES_ALTO in resultado


def test_filtrar_interesantes_api():
    conjeturas = [
        Conjetura("trivial", Fraction(0), Fraction(0)),
        Conjetura("interesante", Fraction(16, 9), Fraction(16, 9)),
    ]
    filtradas = filtrar_interesantes(conjeturas)
    assert isinstance(filtradas, list)