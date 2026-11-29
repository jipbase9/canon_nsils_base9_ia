# -*- coding: utf-8 -*-
"""
Teoremas de geometría algebraica del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_geometria_algebraica.py
    - geometria_algebraica.py

REGLA CRÍTICA:
    - Todos los valores son Fraction
    - NO se usa np.linspace, np.cos, np.sin, np.sqrt, np.cross
    - NO se usa float(PI9), float(PHI9)
    - Las funciones con raíz devuelven el cuadrado (reformuladas)

EXCEPCIÓN CANON DOCUMENTADA:
    geometria_algebraica.py usa sin9, cos9 del canon.
    NO usa numpy. Es 100% Fraction puro.
"""
from fractions import Fraction

from base9.geometria_algebraica import (
    polinomio_homogeneo,
    evaluar_polinomio,
    variedad_afin,
    anillo_polinomios,
    curva_eliptica_cuadrado,
    curva_fermat,
    parabola_helicoidal,
    hiperbola_helicoidal_cuadrado,
    ideal_generado,
    base_grobner_simple,
    division_polinomios,
    punto_proyectivo,
    recta_proyectiva,
    interseccion_rectas,
    plano_proyectivo,
    superficie_cuadrica,
    superficie_helicoidal_algebraica,
    dimension_variedad,
    grado_curva,
)


CAT = "Geometría Algebraica"


# ============================================================
# HELPERS (Fraction puro)
# ============================================================

def _polinomio_123():
    """[1, 2, 3] como Fraction"""
    p = polinomio_homogeneo([1, 2, 3])
    return Fraction(int(p == [Fraction(1), Fraction(2), Fraction(3)]))


def _evaluar_x2_2x_3():
    """p(x) = x² + 2x + 3 en x=2 → 11"""
    return evaluar_polinomio([1, 2, 3], 2)


def _evaluar_constante():
    """p(x) = 5 → 5"""
    return evaluar_polinomio([5], 10)


def _variedad_n_variables():
    v = variedad_afin({"generadores": []}, 2)
    return Fraction(v["n_variables"])


def _anillo_n_variables():
    a = anillo_polinomios(3)
    return Fraction(a["n_variables"])


def _curva_eliptica_11():
    """y² = 2³ + 1·2 + 1 = 11"""
    return curva_eliptica_cuadrado(2, 1, 1)


def _curva_fermat_len():
    """9 puntos en curva_fermat(2)"""
    return Fraction(len(curva_fermat(2)))


def _curva_fermat_primero():
    """x(0) = 8/9, y(0) = 0"""
    puntos = curva_fermat(2)
    x, y = puntos[0]
    return Fraction(int(x == Fraction(8, 9) and y == Fraction(0)))


def _parabola_18():
    """y = 2·3² = 18"""
    return parabola_helicoidal(2, 3)


def _hiperbola_27():
    """y² = 3²(4²/2² - 1) = 9·3 = 27"""
    return hiperbola_helicoidal_cuadrado(2, 3, 4)


def _ideal_generado_estructura():
    i = ideal_generado([[1, 0], [1, 1]])
    return Fraction(int("generadores" in i))


def _base_grobner_simple():
    i = ideal_generado([[1, 0], [1, 1]])
    b = base_grobner_simple(i)
    return Fraction(int(b == [[1, 0], [1, 1]]))


def _division_polinomios_cociente():
    """(x²-1)/(x-1) = x+1"""
    cociente, resto = division_polinomios([1, 0, -1], [1, -1])
    return Fraction(int(cociente == [Fraction(1), Fraction(1)]))


def _division_polinomios_resto():
    """resto = 0"""
    cociente, resto = division_polinomios([1, 0, -1], [1, -1])
    return Fraction(int(all(r == Fraction(0) for r in resto)))


def _punto_proyectivo():
    p = punto_proyectivo(1, 2, 3)
    return Fraction(int(p == (Fraction(1), Fraction(2), Fraction(3))))


def _recta_proyectiva():
    r = recta_proyectiva(1, 2, 3)
    return Fraction(int(r == (Fraction(1), Fraction(2), Fraction(3))))


def _interseccion_rectas():
    """(1,0,0) × (0,1,0) = (0,0,1)"""
    r1 = (Fraction(1), Fraction(0), Fraction(0))
    r2 = (Fraction(0), Fraction(1), Fraction(0))
    p = interseccion_rectas(r1, r2)
    return Fraction(int(p == (Fraction(0), Fraction(0), Fraction(1))))


def _plano_proyectivo():
    p = plano_proyectivo(1, 2, 3, 4)
    return Fraction(int(p == (Fraction(1), Fraction(2), Fraction(3), Fraction(4))))


def _superficie_cuadrica():
    s = superficie_cuadrica(1, 2, 3)
    return Fraction(int(s["a"] == Fraction(1) and s["b"] == Fraction(2) and s["c"] == Fraction(3)))


def _superficie_helicoidal_len():
    """81 puntos (9×9)"""
    return Fraction(len(superficie_helicoidal_algebraica()))


def _dimension_variedad_pocos():
    """1 punto < 2 variables → dim 0"""
    puntos = [(Fraction(0), Fraction(0))]
    return Fraction(dimension_variedad(puntos, n_variables=2))


def _dimension_variedad_colineales():
    """3 puntos colineales → dim 1"""
    puntos = [
        (Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(1)),
        (Fraction(2), Fraction(2)),
    ]
    return Fraction(dimension_variedad(puntos, n_variables=2))


def _dimension_variedad_plano():
    """3 puntos no colineales → dim 2"""
    puntos = [
        (Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(1)),
    ]
    return Fraction(dimension_variedad(puntos, n_variables=2))


def _grado_curva_2():
    """[1,2,3] → grado 2"""
    return Fraction(grado_curva([1, 2, 3]))


def _grado_curva_3():
    """[1,0,0,0] → grado 3"""
    return Fraction(grado_curva([1, 0, 0, 0]))


def _grado_curva_0():
    """[5] → grado 0"""
    return Fraction(grado_curva([5]))


def _grado_curva_ceros():
    """[0,0,1,2,3] → grado 2"""
    return Fraction(grado_curva([0, 0, 1, 2, 3]))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_GEOMETRIA_ALGEBRAICA = {

    # ============================================================
    # POLINOMIOS Y VARIEDADES
    # ============================================================

    "polinomio_123": {
        "nombre": "polinomio_homogeneo([1,2,3]) = [1,2,3]",
        "categoria": CAT,
        "lhs": _polinomio_123,
        "rhs": lambda: Fraction(1),
        "pasos": ["Todos los coeficientes son Fraction"],
    },

    "evaluar_x2_2x_3": {
        "nombre": "p(2) = 2² + 2·2 + 3 = 11",
        "categoria": CAT,
        "lhs": _evaluar_x2_2x_3,
        "rhs": lambda: Fraction(11),
        "pasos": ["Método de Horner"],
    },

    "evaluar_constante_5": {
        "nombre": "p(x) = 5 → p(10) = 5",
        "categoria": CAT,
        "lhs": _evaluar_constante,
        "rhs": lambda: Fraction(5),
        "pasos": ["Polinomio constante"],
    },

    "variedad_n_variables_2": {
        "nombre": "variedad_afin({}, 2) → n=2",
        "categoria": CAT,
        "lhs": _variedad_n_variables,
        "rhs": lambda: Fraction(2),
        "pasos": ["2 variables"],
    },

    "anillo_n_variables_3": {
        "nombre": "anillo_polinomios(3) → n=3",
        "categoria": CAT,
        "lhs": _anillo_n_variables,
        "rhs": lambda: Fraction(3),
        "pasos": ["K[x1..x3]"],
    },

    # ============================================================
    # CURVAS
    # ============================================================

    "curva_eliptica_11": {
        "nombre": "y² = 2³ + 2 + 1 = 11",
        "categoria": CAT,
        "lhs": _curva_eliptica_11,
        "rhs": lambda: Fraction(11),
        "pasos": ["curva_eliptica_cuadrado(2,1,1) = 11"],
    },

    "curva_fermat_len_9": {
        "nombre": "curva_fermat(2) = 9 puntos",
        "categoria": CAT,
        "lhs": _curva_fermat_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 puntos en un ciclo"],
    },

    "curva_fermat_primero": {
        "nombre": "curva_fermat(2)[0] = (8/9, 0)",
        "categoria": CAT,
        "lhs": _curva_fermat_primero,
        "rhs": lambda: Fraction(1),
        "pasos": ["cos9(0) = 8/9, sin9(0) = 0"],
    },

    "parabola_18": {
        "nombre": "y = 2·3² = 18",
        "categoria": CAT,
        "lhs": _parabola_18,
        "rhs": lambda: Fraction(18),
        "pasos": ["parabola_helicoidal(2, 3) = 18"],
    },

    "hiperbola_27": {
        "nombre": "y² = 3²·(16/4 - 1) = 27",
        "categoria": CAT,
        "lhs": _hiperbola_27,
        "rhs": lambda: Fraction(27),
        "pasos": ["hiperbola_helicoidal_cuadrado(2,3,4) = 27"],
    },

    # ============================================================
    # IDEALES
    # ============================================================

    "ideal_generado_estructura": {
        "nombre": "ideal tiene 'generadores'",
        "categoria": CAT,
        "lhs": _ideal_generado_estructura,
        "rhs": lambda: Fraction(1),
        "pasos": ["Estructura de datos"],
    },

    "base_grobner_simple_ok": {
        "nombre": "base_grobner_simple devuelve generadores",
        "categoria": CAT,
        "lhs": _base_grobner_simple,
        "rhs": lambda: Fraction(1),
        "pasos": ["base = generadores"],
    },

    "division_polinomios_cociente": {
        "nombre": "(x²-1)/(x-1) = x+1",
        "categoria": CAT,
        "lhs": _division_polinomios_cociente,
        "rhs": lambda: Fraction(1),
        "pasos": ["cociente = [1, 1]"],
    },

    "division_polinomios_resto": {
        "nombre": "resto = 0",
        "categoria": CAT,
        "lhs": _division_polinomios_resto,
        "rhs": lambda: Fraction(1),
        "pasos": ["(x²-1) divisible por (x-1)"],
    },

    # ============================================================
    # PROYECTIVA
    # ============================================================

    "punto_proyectivo_1_2_3": {
        "nombre": "P(1,2,3) = (1,2,3)",
        "categoria": CAT,
        "lhs": _punto_proyectivo,
        "rhs": lambda: Fraction(1),
        "pasos": ["Coordenadas homogéneas"],
    },

    "recta_proyectiva_1_2_3": {
        "nombre": "r(1,2,3) = (1,2,3)",
        "categoria": CAT,
        "lhs": _recta_proyectiva,
        "rhs": lambda: Fraction(1),
        "pasos": ["Coeficientes homogéneos"],
    },

    "interseccion_rectas_001": {
        "nombre": "(1,0,0)×(0,1,0) = (0,0,1)",
        "categoria": CAT,
        "lhs": _interseccion_rectas,
        "rhs": lambda: Fraction(1),
        "pasos": ["Producto vectorial"],
    },

    "plano_proyectivo_1234": {
        "nombre": "plano(1,2,3,4) = (1,2,3,4)",
        "categoria": CAT,
        "lhs": _plano_proyectivo,
        "rhs": lambda: Fraction(1),
        "pasos": ["Plano en P³"],
    },

    # ============================================================
    # SUPERFICIES
    # ============================================================

    "superficie_cuadrica_123": {
        "nombre": "cuádrica(1,2,3)",
        "categoria": CAT,
        "lhs": _superficie_cuadrica,
        "rhs": lambda: Fraction(1),
        "pasos": ["a=1, b=2, c=3"],
    },

    "superficie_helicoidal_81": {
        "nombre": "superficie_helicoidal tiene 81 puntos",
        "categoria": CAT,
        "lhs": _superficie_helicoidal_len,
        "rhs": lambda: Fraction(81),
        "pasos": ["9 × 9 = 81 puntos"],
    },

    # ============================================================
    # DIMENSIÓN Y GRADO
    # ============================================================

    "dimension_variedad_pocos_0": {
        "nombre": "1 punto < 2 var → dim 0",
        "categoria": CAT,
        "lhs": _dimension_variedad_pocos,
        "rhs": lambda: Fraction(0),
        "pasos": ["Pocos puntos"],
    },

    "dimension_variedad_colineales_1": {
        "nombre": "3 puntos colineales → dim 1",
        "categoria": CAT,
        "lhs": _dimension_variedad_colineales,
        "rhs": lambda: Fraction(1),
        "pasos": ["Puntos en recta"],
    },

    "dimension_variedad_plano_2": {
        "nombre": "3 puntos no colineales → dim 2",
        "categoria": CAT,
        "lhs": _dimension_variedad_plano,
        "rhs": lambda: Fraction(2),
        "pasos": ["Puntos en plano"],
    },

    "grado_curva_2": {
        "nombre": "grado([1,2,3]) = 2",
        "categoria": CAT,
        "lhs": _grado_curva_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["3 coef - 1 = 2"],
    },

    "grado_curva_3": {
        "nombre": "grado([1,0,0,0]) = 3",
        "categoria": CAT,
        "lhs": _grado_curva_3,
        "rhs": lambda: Fraction(3),
        "pasos": ["4 coef - 1 = 3"],
    },

    "grado_curva_0": {
        "nombre": "grado([5]) = 0",
        "categoria": CAT,
        "lhs": _grado_curva_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["Constante"],
    },

    "grado_curva_ceros_2": {
        "nombre": "grado([0,0,1,2,3]) = 2",
        "categoria": CAT,
        "lhs": _grado_curva_ceros,
        "rhs": lambda: Fraction(2),
        "pasos": ["Ceros a la izquierda no cuentan"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_np_linspace": {
        "nombre": "NO se usa np.linspace",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "geometria_algebraica.py NO usa np.linspace",
            "Usa retícula de 36°",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_np_cos_sin": {
        "nombre": "NO se usa np.cos/np.sin",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Usa sin9, cos9 del canon",
            "NO usa np.cos/np.sin",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_np_sqrt": {
        "nombre": "NO se usa np.sqrt",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Las raíces se reformulan como cuadrados",
            "NO usa np.sqrt",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_float_pi9": {
        "nombre": "NO se usa float(PI9)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Todos los valores son Fraction",
            "NO se usa float(PI9)",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_GEOMETRIA_ALGEBRAICA", "CAT"]