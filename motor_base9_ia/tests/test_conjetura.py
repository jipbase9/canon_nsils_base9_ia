# -*- coding: utf-8 -*-
"""
Tests de la clase Conjetura y LibroConjeturas.
"""
import pytest
from fractions import Fraction

from motor_base9_ia.nucleo.conjetura import (
    Conjetura,
    LibroConjeturas,
    ESTADO_PENDIENTE,
    ESTADO_VERIFICADA,
    ESTADO_REFUTADA,
    ESTADO_INTERESANTE,
)


# ============================================================
# 1. CREACIÓN DE CONJETURAS
# ============================================================

def test_crear_conjetura():
    c = Conjetura("φ₉ = 16/9", Fraction(16, 9), Fraction(16, 9))
    assert c.enunciado == "φ₉ = 16/9"
    assert c.valor_izq == Fraction(16, 9)
    assert c.valor_der == Fraction(16, 9)


def test_conjetura_verdadera():
    c = Conjetura("test", Fraction(1), Fraction(1))
    assert c.es_verdadera is True


def test_conjetura_falsa():
    c = Conjetura("test", Fraction(1), Fraction(2))
    assert c.es_verdadera is False


def test_conjetura_error():
    c1 = Conjetura("test", Fraction(3), Fraction(1))
    assert c1.error == Fraction(2)

    c2 = Conjetura("test", Fraction(5), Fraction(10))
    assert c2.error == Fraction(5)


def test_conjetura_estado_inicial():
    c = Conjetura("test", Fraction(1), Fraction(1))
    assert c.estado == ESTADO_PENDIENTE


def test_conjetura_timestamp():
    c = Conjetura("test", Fraction(1), Fraction(1))
    assert c.timestamp is not None
    assert len(c.timestamp) > 0


# ============================================================
# 2. VERIFICACIÓN
# ============================================================

def test_verificar_conjetura_verdadera():
    c = Conjetura("test", Fraction(1), Fraction(1))
    estado = c.verificar()
    assert estado == ESTADO_VERIFICADA
    assert c.estado == ESTADO_VERIFICADA


def test_verificar_conjetura_falsa():
    c = Conjetura("test", Fraction(1), Fraction(2))
    estado = c.verificar()
    assert estado == ESTADO_REFUTADA
    assert c.estado == ESTADO_REFUTADA


# ============================================================
# 3. REPRESENTACIÓN
# ============================================================

def test_repr_conjetura():
    c = Conjetura("π₉ = φ₉²", Fraction(256, 81), Fraction(256, 81))
    r = repr(c)
    assert "Conjetura" in r
    assert "π₉" in r


def test_como_dict():
    c = Conjetura("test", Fraction(1), Fraction(1))
    d = c.como_dict()
    assert "enunciado" in d
    assert "valor_izq" in d
    assert "valor_der" in d
    assert "estado" in d
    assert "timestamp" in d


def test_como_dict_valores_como_str():
    c = Conjetura("test", Fraction(256, 81), Fraction(256, 81))
    d = c.como_dict()
    assert isinstance(d["valor_izq"], str)
    assert isinstance(d["valor_der"], str)
    assert d["valor_izq"] == "256/81"


# ============================================================
# 4. LIBRO DE CONJETURAS
# ============================================================

def test_libro_vacio():
    libro = LibroConjeturas()
    assert libro.contar()["total"] == 0


def test_libro_agregar():
    libro = LibroConjeturas()
    c = Conjetura("test", Fraction(1), Fraction(1))
    assert libro.agregar(c) is True
    assert libro.contar()["total"] == 1


def test_libro_no_duplicados():
    libro = LibroConjeturas()
    c1 = Conjetura("test", Fraction(1), Fraction(1))
    c2 = Conjetura("test", Fraction(1), Fraction(1))
    assert libro.agregar(c1) is True
    assert libro.agregar(c2) is False
    assert libro.contar()["total"] == 1


def test_libro_clasifica_verificadas():
    libro = LibroConjeturas()
    c = Conjetura("test", Fraction(1), Fraction(1))
    libro.agregar(c)
    assert len(libro.obtener_verificadas()) == 1
    assert len(libro.obtener_refutadas()) == 0


def test_libro_clasifica_refutadas():
    libro = LibroConjeturas()
    c = Conjetura("test", Fraction(1), Fraction(2))
    libro.agregar(c)
    assert len(libro.obtener_verificadas()) == 0
    assert len(libro.obtener_refutadas()) == 1


def test_libro_agregar_muchas():
    libro = LibroConjeturas()
    conjeturas = [
        Conjetura(f"test_{i}", Fraction(i), Fraction(i))
        for i in range(1, 6)
    ]
    agregadas = libro.agregar_muchas(conjeturas)
    assert agregadas == 5
    assert libro.contar()["total"] == 5


def test_libro_filtrar_categoria():
    libro = LibroConjeturas()
    c1 = Conjetura("test1", Fraction(1), Fraction(1), categoria="A")
    c2 = Conjetura("test2", Fraction(2), Fraction(2), categoria="B")
    c3 = Conjetura("test3", Fraction(3), Fraction(3), categoria="A")
    libro.agregar_muchas([c1, c2, c3])

    filtradas = libro.filtrar_por_categoria("A")
    assert len(filtradas) == 2


def test_libro_contar():
    libro = LibroConjeturas()
    libro.agregar(Conjetura("test1", Fraction(1), Fraction(1)))
    libro.agregar(Conjetura("test2", Fraction(2), Fraction(3)))

    conteo = libro.contar()
    assert conteo["total"] == 2
    assert conteo["verificadas"] == 1
    assert conteo["refutadas"] == 1


def test_libro_limpiar():
    libro = LibroConjeturas()
    libro.agregar(Conjetura("test", Fraction(1), Fraction(1)))
    assert libro.contar()["total"] == 1

    libro.limpiar()
    assert libro.contar()["total"] == 0


def test_libro_exportar():
    libro = LibroConjeturas()
    libro.agregar(Conjetura("test", Fraction(1), Fraction(1)))
    exportado = libro.exportar()
    assert isinstance(exportado, list)
    assert len(exportado) == 1
    assert isinstance(exportado[0], dict)


def test_libro_repr():
    libro = LibroConjeturas()
    libro.agregar(Conjetura("test", Fraction(1), Fraction(1)))
    assert "LibroConjeturas" in repr(libro)
    assert "1" in repr(libro)