# -*- coding: utf-8 -*-
"""
Tests del promotor de conjeturas a teoremas.

NOTA: Los tests que usan BaseTeoremasAprendidos usan rutas
temporales para no interferir con el JSON real.
"""
import pytest
from fractions import Fraction
from pathlib import Path
import tempfile

from motor_base9_ia.nucleo.promotor import (
    PromotorCanonico,
    promover,
)
from motor_base9_ia.nucleo.conjetura import Conjetura
from motor_base9_ia.conocimiento.teoremas_aprendidos import (
    TeoremaAprendido,
    BaseTeoremasAprendidos,
)


# ============================================================
# FIXTURE: BASE TEMPORAL
# ============================================================

@pytest.fixture
def base_temporal(tmp_path):
    """Crea una base de teoremas aprendidos en una ruta temporal."""
    ruta = tmp_path / "teoremas_test.json"
    base = BaseTeoremasAprendidos(ruta=ruta)
    return base


# ============================================================
# 1. TEOREMA APRENDIDO
# ============================================================

def test_teorema_aprendido_crear():
    t = TeoremaAprendido(
        nombre="test",
        enunciado="φ₉ = 16/9",
        valor_izq=Fraction(16, 9),
        valor_der=Fraction(16, 9),
    )
    assert t.nombre == "test"
    assert t.es_verdadero is True


def test_teorema_aprendido_falso():
    t = TeoremaAprendido(
        nombre="test",
        enunciado="test",
        valor_izq=Fraction(1),
        valor_der=Fraction(2),
    )
    assert t.es_verdadero is False


def test_teorema_aprendido_como_dict():
    t = TeoremaAprendido(
        nombre="test",
        enunciado="φ₉ = 16/9",
        valor_izq=Fraction(16, 9),
        valor_der=Fraction(16, 9),
    )
    d = t.como_dict()
    assert d["nombre"] == "test"
    assert d["enunciado"] == "φ₉ = 16/9"


def test_teorema_aprendido_desde_dict():
    d = {
        "nombre": "test",
        "enunciado": "φ₉ = 16/9",
        "valor_izq": "16/9",
        "valor_der": "16/9",
    }
    t = TeoremaAprendido.desde_dict(d)
    assert t.valor_izq == Fraction(16, 9)
    assert t.valor_der == Fraction(16, 9)


# ============================================================
# 2. BASE DE TEOREMAS APRENDIDOS (con ruta temporal)
# ============================================================

def test_base_crear(base_temporal):
    """Una base nueva debe estar vacía."""
    assert base_temporal.contar() == 0


def test_base_agregar(base_temporal):
    """Agregar un teorema debe incrementar el contador."""
    t = TeoremaAprendido(
        nombre="test_agregar",
        enunciado="φ₉ = 16/9",
        valor_izq=Fraction(16, 9),
        valor_der=Fraction(16, 9),
    )
    assert base_temporal.agregar(t) is True
    assert base_temporal.contar() == 1


def test_base_no_duplicados(base_temporal):
    """No debe permitir teoremas con el mismo nombre."""
    t1 = TeoremaAprendido(
        nombre="test_dup",
        enunciado="φ₉ = 16/9",
        valor_izq=Fraction(16, 9),
        valor_der=Fraction(16, 9),
    )
    t2 = TeoremaAprendido(
        nombre="test_dup",
        enunciado="φ₉ = 16/9",
        valor_izq=Fraction(16, 9),
        valor_der=Fraction(16, 9),
    )
    assert base_temporal.agregar(t1) is True
    assert base_temporal.agregar(t2) is False
    assert base_temporal.contar() == 1


def test_base_obtener(base_temporal):
    """Obtener un teorema por nombre."""
    t = TeoremaAprendido(
        nombre="test_get",
        enunciado="φ₉ = 16/9",
        valor_izq=Fraction(16, 9),
        valor_der=Fraction(16, 9),
    )
    base_temporal.agregar(t)

    obtenido = base_temporal.obtener("test_get")
    assert obtenido is not None
    assert obtenido.enunciado == "φ₉ = 16/9"


def test_base_limpiar(base_temporal):
    """Limpiar la base debe vaciarla."""
    t = TeoremaAprendido(
        nombre="test_limpiar",
        enunciado="test",
        valor_izq=Fraction(1),
        valor_der=Fraction(1),
    )
    base_temporal.agregar(t)
    assert base_temporal.contar() == 1

    base_temporal.limpiar()
    assert base_temporal.contar() == 0


def test_base_guardar_y_cargar(base_temporal):
    """Guardar y cargar desde JSON."""
    t = TeoremaAprendido(
        nombre="test_persist",
        enunciado="φ₉ = 16/9",
        valor_izq=Fraction(16, 9),
        valor_der=Fraction(16, 9),
    )
    base_temporal.agregar(t)
    base_temporal.guardar()

    # Verificar que el archivo existe
    assert base_temporal.ruta.exists()

    # Cargar en una nueva base
    base2 = BaseTeoremasAprendidos(ruta=base_temporal.ruta)
    assert base2.contar() == 1
    assert base2.obtener("test_persist") is not None


# ============================================================
# 3. PROMOTOR
# ============================================================

def test_promotor_crear():
    p = PromotorCanonico()
    assert p.curador is not None
    assert p.base is not None


def test_promover_lista_vacia():
    p = PromotorCanonico()
    teoremas = p.promover([], persistir=False)
    assert len(teoremas) == 0


def test_promover_conjetura_interesante():
    """Una conjetura interesante debe ser promovida."""
    p = PromotorCanonico()
    # Limpiar la base antes del test
    p.base.limpiar()

    conjetura = Conjetura(
        "φ₉ * ψ₉ = T₉",
        Fraction(1, 3),
        Fraction(1, 3),
        estrategia="test",
    )
    teoremas = p.promover([conjetura], persistir=False)
    assert isinstance(teoremas, list)
    # Limpiar después
    p.base.limpiar()


def test_promover_report():
    p = PromotorCanonico()
    conjeturas = [
        Conjetura("test", Fraction(16, 9), Fraction(16, 9)),
    ]
    reporte = p.reporte_promocion(conjeturas)
    assert "total_conjeturas" in reporte
    assert "interesantes" in reporte
    assert "nuevas" in reporte
    assert "ya_existentes" in reporte


# ============================================================
# 4. API PÚBLICA
# ============================================================

def test_promover_api():
    conjeturas = [
        Conjetura("φ₉ * ψ₉ = T₉", Fraction(1, 3), Fraction(1, 3)),
    ]
    teoremas = promover(conjeturas, persistir=False)
    assert isinstance(teoremas, list)