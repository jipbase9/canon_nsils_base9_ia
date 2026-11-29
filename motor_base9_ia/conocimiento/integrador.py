# -*- coding: utf-8 -*-
"""
Integrador de la base de conocimiento Base 9.

Une:
    - axiomas.py
    - teoremas.py (base)
    - teoremas_aprendidos.py
    - teoremas_avanzados/* (organizados por área)

TIPOS DE RELACIÓN SOPORTADOS:
    - "igualdad"               → lhs == rhs (default)
    - "desigualdad"            → lhs < rhs (estricto)
    - "mayor_o_igual"          → lhs >= rhs (usado en lógica LH9)
    - "no_teorema_euclidiano"  → lhs != rhs (demuestra que fórmula euclidiana NO aplica)
"""
from .axiomas import AXIOMAS, ALIAS_A_SIMBOLO
from .teoremas_avanzados.teoremas_algebra import TEOREMAS_ALGEBRA
from .teoremas_avanzados.teoremas_trigonometria import TEOREMAS_TRIGONOMETRIA
from .teoremas_avanzados.teoremas_geometria import TEOREMAS_GEOMETRIA
from .teoremas_avanzados.teoremas_calculo import TEOREMAS_CALCULO
from .teoremas_avanzados.teoremas_fisica import TEOREMAS_FISICA
from .teoremas_avanzados.teoremas_logica import TEOREMAS_LOGICA
from .teoremas_avanzados.teoremas_areas import TEOREMAS_AREAS
from .teoremas_avanzados.teoremas_criptografia import TEOREMAS_CRIPTOGRAFIA
from .teoremas_avanzados.teoremas_teoria_numeros import TEOREMAS_TEORIA_NUMEROS
from .teoremas_avanzados.teoremas_analisis_funcional import TEOREMAS_ANALISIS_FUNCIONAL
from .teoremas_avanzados.teoremas_topologia import TEOREMAS_TOPOLOGIA
from .teoremas_avanzados.teoremas_teoria_categorias import TEOREMAS_TEORIA_CATEGORIAS
from .teoremas_avanzados.teoremas_teoria_knots import TEOREMAS_TEORIA_KNOTS
from .teoremas_avanzados.teoremas_grafos import TEOREMAS_GRAFOS
from .teoremas_avanzados.teoremas_optimizacion import TEOREMAS_OPTIMIZACION
from .teoremas_avanzados.teoremas_probabilidad import TEOREMAS_PROBABILIDAD
from .teoremas_avanzados.teoremas_estadistica import TEOREMAS_ESTADISTICA
from .teoremas_avanzados.teoremas_analisis_complejo import TEOREMAS_ANALISIS_COMPLEJO
from .teoremas_avanzados.teoremas_series import TEOREMAS_SERIES
from .teoremas_avanzados.teoremas_teoria_representaciones import TEOREMAS_TEORIA_REPRESENTACIONES
from .teoremas_avanzados.teoremas_teoria_informacion import TEOREMAS_TEORIA_INFORMACION
from .teoremas_avanzados.teoremas_mecanica_cuantica import TEOREMAS_MECANICA_CUANTICA
from .teoremas_avanzados.teoremas_relatividad import TEOREMAS_RELATIVIDAD
from .teoremas_avanzados.teoremas_cosmologia import TEOREMAS_COSMOLOGIA
from .teoremas_avanzados.teoremas_quimica import TEOREMAS_QUIMICA
from .teoremas_avanzados.teoremas_biologia import TEOREMAS_BIOLOGIA
from .teoremas_avanzados.teoremas_audio import TEOREMAS_AUDIO
from .teoremas_avanzados.teoremas_economia import TEOREMAS_ECONOMIA
from .teoremas_avanzados.teoremas_teoria_medida import TEOREMAS_TEORIA_MEDIDA
from .teoremas_avanzados.teoremas_finanzas import TEOREMAS_FINANZAS
from .teoremas_avanzados.teoremas_geofisica import TEOREMAS_GEOFISICA
from .teoremas_avanzados.teoremas_geometria_algebraica import TEOREMAS_GEOMETRIA_ALGEBRAICA
from .teoremas_avanzados.teoremas_resistencia_materiales import TEOREMAS_RESISTENCIA_MATERIALES
from .teoremas_avanzados.teoremas_electronica import TEOREMAS_ELECTRONICA
from .teoremas_avanzados.teoremas_telecomunicaciones import TEOREMAS_TELECOMUNICACIONES
from .teoremas_avanzados.teoremas_energia import TEOREMAS_ENERGIA
from .teoremas_avanzados.teoremas_robotica import TEOREMAS_ROBOTICA
from .teoremas_avanzados.teoremas_automatizacion import TEOREMAS_AUTOMATIZACION
from .teoremas_avanzados.teoremas_computacion_cuantica import TEOREMAS_COMPUTACION_CUANTICA


# ============================================================
# REGISTRO GLOBAL DE TEOREMAS AVANZADOS
# ============================================================

TEOREMAS_AVANZADOS = {}
TEOREMAS_AVANZADOS.update(TEOREMAS_ALGEBRA)
TEOREMAS_AVANZADOS.update(TEOREMAS_TRIGONOMETRIA)
TEOREMAS_AVANZADOS.update(TEOREMAS_GEOMETRIA)
TEOREMAS_AVANZADOS.update(TEOREMAS_CALCULO)
TEOREMAS_AVANZADOS.update(TEOREMAS_FISICA)
TEOREMAS_AVANZADOS.update(TEOREMAS_LOGICA)
TEOREMAS_AVANZADOS.update(TEOREMAS_AREAS)
TEOREMAS_AVANZADOS.update(TEOREMAS_CRIPTOGRAFIA)
TEOREMAS_AVANZADOS.update(TEOREMAS_TEORIA_NUMEROS)
TEOREMAS_AVANZADOS.update(TEOREMAS_ANALISIS_FUNCIONAL)
TEOREMAS_AVANZADOS.update(TEOREMAS_TOPOLOGIA)
TEOREMAS_AVANZADOS.update(TEOREMAS_TEORIA_CATEGORIAS)
TEOREMAS_AVANZADOS.update(TEOREMAS_TEORIA_KNOTS)
TEOREMAS_AVANZADOS.update(TEOREMAS_GRAFOS)
TEOREMAS_AVANZADOS.update(TEOREMAS_OPTIMIZACION)
TEOREMAS_AVANZADOS.update(TEOREMAS_PROBABILIDAD)
TEOREMAS_AVANZADOS.update(TEOREMAS_ESTADISTICA)
TEOREMAS_AVANZADOS.update(TEOREMAS_ANALISIS_COMPLEJO)
TEOREMAS_AVANZADOS.update(TEOREMAS_SERIES)
TEOREMAS_AVANZADOS.update(TEOREMAS_TEORIA_REPRESENTACIONES)
TEOREMAS_AVANZADOS.update(TEOREMAS_TEORIA_INFORMACION)
TEOREMAS_AVANZADOS.update(TEOREMAS_MECANICA_CUANTICA)
TEOREMAS_AVANZADOS.update(TEOREMAS_RELATIVIDAD)
TEOREMAS_AVANZADOS.update(TEOREMAS_COSMOLOGIA)
TEOREMAS_AVANZADOS.update(TEOREMAS_QUIMICA)
TEOREMAS_AVANZADOS.update(TEOREMAS_BIOLOGIA)
TEOREMAS_AVANZADOS.update(TEOREMAS_AUDIO)
TEOREMAS_AVANZADOS.update(TEOREMAS_ECONOMIA)
TEOREMAS_AVANZADOS.update(TEOREMAS_TEORIA_MEDIDA)
TEOREMAS_AVANZADOS.update(TEOREMAS_FINANZAS)
TEOREMAS_AVANZADOS.update(TEOREMAS_GEOFISICA)
TEOREMAS_AVANZADOS.update(TEOREMAS_GEOMETRIA_ALGEBRAICA)
TEOREMAS_AVANZADOS.update(TEOREMAS_RESISTENCIA_MATERIALES)
TEOREMAS_AVANZADOS.update(TEOREMAS_ELECTRONICA)
TEOREMAS_AVANZADOS.update(TEOREMAS_TELECOMUNICACIONES)
TEOREMAS_AVANZADOS.update(TEOREMAS_ENERGIA)
TEOREMAS_AVANZADOS.update(TEOREMAS_ROBOTICA)
TEOREMAS_AVANZADOS.update(TEOREMAS_AUTOMATIZACION)
TEOREMAS_AVANZADOS.update(TEOREMAS_COMPUTACION_CUANTICA)


# ============================================================
# API UNIFICADA
# ============================================================

def listar_teoremas_avanzados():
    """Devuelve todos los nombres de teoremas avanzados."""
    return list(TEOREMAS_AVANZADOS.keys())


def obtener_teorema_avanzado(nombre):
    """Devuelve la info completa de un teorema avanzado."""
    if nombre not in TEOREMAS_AVANZADOS:
        raise ValueError(f"Teorema avanzado desconocido: {nombre}")
    return TEOREMAS_AVANZADOS[nombre]


def listar_teoremas_por_categoria(categoria):
    """Filtra teoremas avanzados por categoría."""
    return [
        n for n, info in TEOREMAS_AVANZADOS.items()
        if info.get("categoria") == categoria
    ]


def verificar_teorema_avanzado(nombre):
    """
    Ejecuta lhs() y rhs() de un teorema y verifica la relación.

    Tipos soportados:
        - "igualdad"               → lhs == rhs (default)
        - "desigualdad"            → lhs < rhs (estricto)
        - "mayor_o_igual"          → lhs >= rhs (lógica LH9)
        - "no_teorema_euclidiano"  → lhs != rhs

    Returns:
        tuple: (ok, lhs, rhs, pasos)
    """
    info = obtener_teorema_avanzado(nombre)
    lhs = info["lhs"]()
    rhs = info["rhs"]()
    tipo = info.get("tipo", "igualdad")

    if tipo == "desigualdad":
        ok = lhs < rhs
    elif tipo == "mayor_o_igual":
        ok = lhs >= rhs
    elif tipo == "no_teorema_euclidiano":
        ok = lhs != rhs
    else:
        ok = (lhs == rhs)

    return ok, lhs, rhs, info.get("pasos", [])


def verificar_todos():
    """
    Verifica TODOS los teoremas avanzados.

    Returns:
        dict: {nombre: (ok, lhs, rhs)}
    """
    resultados = {}
    for nombre in TEOREMAS_AVANZADOS:
        try:
            ok, lhs, rhs, _ = verificar_teorema_avanzado(nombre)
            resultados[nombre] = (ok, lhs, rhs)
        except Exception as e:
            resultados[nombre] = (False, None, f"ERROR: {e}")
    return resultados


def resumen():
    """Resumen de la base de conocimiento."""
    return {
        "axiomas": len(AXIOMAS),
        "teoremas_avanzados": len(TEOREMAS_AVANZADOS),
        "por_categoria": {
            cat: len(listar_teoremas_por_categoria(cat))
            for cat in {t["categoria"] for t in TEOREMAS_AVANZADOS.values()}
        },
    }


__all__ = [
    "TEOREMAS_AVANZADOS",
    "listar_teoremas_avanzados",
    "obtener_teorema_avanzado",
    "listar_teoremas_por_categoria",
    "verificar_teorema_avanzado",
    "verificar_todos",
    "resumen",
]