# -*- coding: utf-8 -*-
"""
Graficador del canon Base 9 — NÚCLEO.

Convierte ecuaciones del canon en puntos (Fraction, Fraction).
NO usa float. NO usa math. NO usa numpy. NO usa math.pi.

Auditado por test_coherencia_canon.py como CANÓNICO.

Regla:
    - Todo el muestreo y la evaluación es Fraction puro.
    - La conversión a float vive FUERA de este módulo,
      en la capa de render (modulos/mod_graficador.py),
      y solo para pintar píxeles.
    - El float no vuelve jamás al núcleo.

Símbolos del canon soportados:
    φ₉, ψ₉, δ₉, π₉, T₉, Θ₉, u₉, e₉, N₀₉, sin₉, cos₉

Modos:
    1. Explícito:    y = f(x)
    2. Paramétrico:  (x(t), y(t))
    3. Espiral canon: r(θ) = R·φ₉^(θ/36)
"""
from fractions import Fraction

from .trigonometria import sin9, cos9
from .constantes import PHI9, PI9, T9, THETA9, U9


# ============================================================
# ERRORES
# ============================================================

class ErrorGraficador(Exception):
    """Error base del graficador."""
    pass


class ErrorSintaxis(ErrorGraficador):
    """La ecuación no tiene el formato esperado."""
    pass


class ErrorVariable(ErrorGraficador):
    """La ecuación usa variables no soportadas."""
    pass


class ErrorEvaluacion(ErrorGraficador):
    """No se pudo evaluar la expresión en un punto."""
    pass


class ErrorCanon(ErrorGraficador):
    """Se intentó usar una operación no permitida en el canon."""
    pass


# ============================================================
# MAPA DE SÍMBOLOS DEL CANON
# ============================================================

SIMBOLOS_CANON = {
    "φ₉": "PHI9",
    "ψ₉": "PSI9",
    "δ₉": "DELTA9",
    "π₉": "PI9",
    "T₉": "T9",
    "Θ₉": "THETA9",
    "u₉": "U9",
    "e₉": "E9",
    "N₀₉": "N09",
    "sin₉": "sin9",
    "cos₉": "cos9",
}


# ============================================================
# φ₉ⁿ — POTENCIA CON EXPONENTE ENTERO
# ============================================================

def phi9_pot(n):
    """
    φ₉ⁿ = (16/9)ⁿ, con n ENTERO.

    En el canon (Tratado de Álgebra v2.0, Axioma 2), los exponentes
    de φ₉ son enteros. NO existe φ₉^q con q fraccionario: eso sería
    un irracional, que no cabe en Fraction.

    Si necesitas dibujar la espiral del canon r(θ) = R·φ₉^(θ/36),
    muestrea θ en múltiplos de 36 (u₉), de modo que θ/36 sea entero.

    Args:
        n (int o Fraction con denominador 1): exponente.

    Returns:
        Fraction: φ₉ⁿ exacto.

    Raises:
        ErrorCanon: si n no es entero.
    """
    if isinstance(n, Fraction):
        if n.denominator != 1:
            raise ErrorCanon(
                f"φ₉^({n}) no está definido en el canon: "
                f"el exponente debe ser entero (Álgebra v2.0, Axioma 2). "
                f"Muestrea θ en múltiplos de 36 (u₉) para que θ/36 sea entero."
            )
        n = n.numerator
    if not isinstance(n, int):
        raise ErrorCanon(
            f"φ₉^n requiere exponente entero, no {type(n).__name__}."
        )
    return PHI9 ** n


# ============================================================
# CONSTANTES Y FUNCIONES DEL CANON
# ============================================================

CONSTANTES_CANON = {
    "PHI9": PHI9,
    "PI9": PI9,
    "T9": T9,
    "THETA9": THETA9,
    "U9": U9,
}

FUNCIONES_CANON = {
    "sin9": sin9,
    "cos9": cos9,
    "phi9_pot": phi9_pot,
}


# ============================================================
# NORMALIZACIÓN
# ============================================================

def normalizar_ecuacion(texto):
    """Reemplaza símbolos Unicode del canon por nombres Python."""
    resultado = texto
    for unicode_sim, python_nom in sorted(
        SIMBOLOS_CANON.items(), key=lambda kv: -len(kv[0])
    ):
        resultado = resultado.replace(unicode_sim, python_nom)
    return resultado


def parsear_ecuacion(texto):
    """Divide 'y = f(x)' en ('y', 'f(x)')."""
    if "=" not in texto:
        raise ErrorSintaxis(
            f"La ecuación debe contener '='. Recibí: {texto!r}"
        )
    partes = texto.split("=")
    if len(partes) != 2:
        raise ErrorSintaxis(
            f"La ecuación debe tener exactamente un '='. Recibí: {texto!r}"
        )
    izq = normalizar_ecuacion(partes[0].strip())
    der = normalizar_ecuacion(partes[1].strip())
    return izq, der


# ============================================================
# EVALUACIÓN EN FRACTION — EXPLÍCITAS  y = f(x)
# ============================================================

def evaluar_en_fraction(expresion, x):
    """
    Evalúa `expresion` con la variable `x` (Fraction).

    El entorno solo expone constantes y funciones del canon.
    CERO builtins de Python (excepto abs, int, Fraction).
    CERO float.
    """
    if not isinstance(x, Fraction):
        raise ErrorEvaluacion(
            f"x debe ser Fraction, recibí {type(x).__name__}"
        )

    entorno = {}
    entorno.update(CONSTANTES_CANON)
    entorno.update(FUNCIONES_CANON)
    entorno["x"] = x

    builtins_seguros = {"abs": abs, "int": int, "Fraction": Fraction}

    try:
        resultado = eval(
            expresion,
            {"__builtins__": builtins_seguros},
            entorno,
        )
    except ZeroDivisionError:
        raise ErrorEvaluacion(f"División por cero en x = {x}")
    except NameError as e:
        raise ErrorVariable(
            f"Variable desconocida en {expresion!r}: {e}"
        )
    except ErrorCanon:
        raise
    except Exception as e:
        raise ErrorEvaluacion(
            f"Error al evaluar {expresion!r} en x = {x}: {e}"
        )

    return _forzar_fraction(resultado, expresion, f"x = {x}")


# ============================================================
# EVALUACIÓN EN FRACTION — PARAMÉTRICAS  (x(t), y(t))
# ============================================================

def evaluar_parametrica(expr_x, expr_y, t):
    """
    Evalúa un par paramétrico (x(t), y(t)) en Fraction.

    El entorno solo expone constantes y funciones del canon.
    CERO float.
    """
    if not isinstance(t, Fraction):
        raise ErrorEvaluacion(
            f"t debe ser Fraction, recibí {type(t).__name__}"
        )

    entorno = {}
    entorno.update(CONSTANTES_CANON)
    entorno.update(FUNCIONES_CANON)
    entorno["t"] = t

    builtins_seguros = {"abs": abs, "int": int, "Fraction": Fraction}

    def _eval(expr):
        try:
            r = eval(expr, {"__builtins__": builtins_seguros}, entorno)
        except ZeroDivisionError:
            raise ErrorEvaluacion(f"División por cero en t = {t}")
        except NameError as e:
            raise ErrorVariable(
                f"Variable desconocida en {expr!r}: {e}"
            )
        except ErrorCanon:
            raise
        except Exception as e:
            raise ErrorEvaluacion(
                f"Error al evaluar {expr!r} en t = {t}: {e}"
            )
        return _forzar_fraction(r, expr, f"t = {t}")

    return _eval(expr_x), _eval(expr_y)


def _forzar_fraction(resultado, expresion, contexto):
    """
    Verifica que el resultado sea Fraction. Rechaza float con
    mensaje explicativo.
    """
    if isinstance(resultado, float):
        raise ErrorCanon(
            f"La expresión {expresion!r} produjo float en {contexto}. "
            f"El canon no permite float. Si usaste una potencia "
            f"fraccionaria como PHI9 ** (t/36), usa phi9_pot(t/36) "
            f"con t múltiplo de 36 (u₉)."
        )
    if isinstance(resultado, bool):
        raise ErrorEvaluacion(
            f"La expresión {expresion!r} produjo bool en {contexto}."
        )
    if isinstance(resultado, int):
        resultado = Fraction(resultado)
    if not isinstance(resultado, Fraction):
        raise ErrorEvaluacion(
            f"El resultado de {expresion!r} en {contexto} no es Fraction, "
            f"es {type(resultado).__name__}."
        )
    return resultado


# ============================================================
# MUESTREO EXPLÍCITO  y = f(x)
# ============================================================

def muestrear(expresion_der, x_min, x_max, n_puntos):
    """Genera n_puntos+1 pares (x, y) en Fraction puro."""
    if n_puntos < 1:
        raise ErrorGraficador("n_puntos debe ser >= 1")

    x_min = Fraction(x_min)
    x_max = Fraction(x_max)
    if x_max <= x_min:
        raise ErrorGraficador("x_max debe ser > x_min")

    ancho = x_max - x_min
    puntos = []

    for i in range(n_puntos + 1):
        s = Fraction(i, n_puntos)
        x = x_min + s * ancho
        try:
            y = evaluar_en_fraction(expresion_der, x)
        except ErrorEvaluacion:
            continue
        puntos.append((x, y))

    return puntos


def verificar_muestreo(puntos, expresion_der):
    """Re-verifica cada par (x, y) evaluando en Fraction."""
    detalles = []
    ok_global = True
    for x, y in puntos:
        y_recalculado = evaluar_en_fraction(expresion_der, x)
        coincide = (y_recalculado == y)
        if not coincide:
            ok_global = False
        detalles.append({
            "x": x,
            "y_original": y,
            "y_recalculado": y_recalculado,
            "coincide": coincide,
        })
    return ok_global, detalles


# ============================================================
# MUESTREO PARAMÉTRICO  (x(t), y(t))
# ============================================================

def muestrear_parametrica(expr_x, expr_y, t_min, t_max, n_puntos):
    """Genera n_puntos+1 pares (x, y) en Fraction puro."""
    if n_puntos < 1:
        raise ErrorGraficador("n_puntos debe ser >= 1")

    t_min = Fraction(t_min)
    t_max = Fraction(t_max)
    if t_max <= t_min:
        raise ErrorGraficador("t_max debe ser > t_min")

    ancho = t_max - t_min
    puntos = []

    for i in range(n_puntos + 1):
        s = Fraction(i, n_puntos)
        t = t_min + s * ancho
        try:
            x, y = evaluar_parametrica(expr_x, expr_y, t)
        except ErrorEvaluacion:
            continue
        puntos.append((x, y))

    return puntos


def verificar_muestreo_parametrico(puntos, expr_x, expr_y,
                                    t_min, t_max, n_puntos):
    """Re-verifica cada par (x, y) en Fraction."""
    detalles = []
    ok_global = True
    ancho = Fraction(t_max) - Fraction(t_min)

    for i, (x, y) in enumerate(puntos):
        t = Fraction(t_min) + Fraction(i, n_puntos) * ancho
        x_re, y_re = evaluar_parametrica(expr_x, expr_y, t)
        coincide = (x_re == x and y_re == y)
        if not coincide:
            ok_global = False
        detalles.append({
            "t": t, "x": x, "y": y, "coincide": coincide,
        })

    return ok_global, detalles


# ============================================================
# API DE ALTO NIVEL
# ============================================================

def generar_curva(ecuacion, x_min, x_max, n_puntos=400,
                  verificar=True):
    """
    Pipeline completo para curvas explícitas y = f(x).

    Returns:
        dict con:
            - "izq": str
            - "der": str
            - "puntos": list[tuple[Fraction, Fraction]]
            - "verificacion": dict o None
    """
    izq, der = parsear_ecuacion(ecuacion)

    if izq != "y":
        raise ErrorVariable(
            f"Solo se soporta 'y = f(x)'. Recibí '{izq}'."
        )

    puntos = muestrear(der, x_min, x_max, n_puntos)

    verificacion = None
    if verificar and puntos:
        ok, detalles = verificar_muestreo(puntos, der)
        verificacion = {"ok": ok, "n_puntos": len(detalles)}

    return {
        "izq": izq,
        "der": der,
        "puntos": puntos,
        "verificacion": verificacion,
    }


def generar_parametrica(expr_x, expr_y, t_min, t_max, n_puntos=36,
                        verificar=True):
    """
    Pipeline completo para curvas paramétricas (x(t), y(t)).

    Para la espiral del canon, usa:
        expr_x = "100 * phi9_pot(t / 36) * cos9(t)"
        expr_y = "100 * phi9_pot(t / 36) * sin9(t)"
        t_min = 0, t_max = 324, n_puntos = 9
    (así t/36 ∈ {0,1,...,9} y phi9_pot recibe enteros).
    """
    expr_x = normalizar_ecuacion(expr_x.strip())
    expr_y = normalizar_ecuacion(expr_y.strip())

    puntos = muestrear_parametrica(
        expr_x, expr_y, t_min, t_max, n_puntos
    )

    verificacion = None
    if verificar and puntos:
        ok, detalles = verificar_muestreo_parametrico(
            puntos, expr_x, expr_y, t_min, t_max, n_puntos
        )
        verificacion = {"ok": ok, "n_puntos": len(detalles)}

    return {
        "expr_x": expr_x,
        "expr_y": expr_y,
        "puntos": puntos,
        "verificacion": verificacion,
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Errores
    "ErrorGraficador",
    "ErrorSintaxis",
    "ErrorVariable",
    "ErrorEvaluacion",
    "ErrorCanon",
    # Símbolos y entorno
    "SIMBOLOS_CANON",
    "CONSTANTES_CANON",
    "FUNCIONES_CANON",
    # Potencia canónica
    "phi9_pot",
    # Normalización y parseo
    "normalizar_ecuacion",
    "parsear_ecuacion",
    # Explícitas
    "evaluar_en_fraction",
    "muestrear",
    "verificar_muestreo",
    "generar_curva",
    # Paramétricas
    "evaluar_parametrica",
    "muestrear_parametrica",
    "verificar_muestreo_parametrico",
    "generar_parametrica",
]