# -*- coding: utf-8 -*-
"""
Graficador 3D del canon Base 9 — NÚCLEO.

Construye objetos 3D (Objeto9) con vértices Vector3_9.
Todos los componentes son Fraction puro.

Auditado por test_coherencia_canon.py como CANÓNICO.

REGLA:
    - Cálculo interno: Fraction puro.
    - La conversión a float vive FUERA de este módulo.
    - La conversión canónico → euclidiano TAMBIÉN vive fuera.

Retículas soportadas:
    - 9 pasos de 36°:  θ = k·36°,   k = 0..9    (Trigonometría v2.0)
    - 12 pasos de 27°: θ = k·27°,   k = 0..12   (Matriz cromática)

NOTA SOBRE EL CIERRE DEL CICLO (v2.1):
    El círculo canónico es 324°.
    Las retículas generan n_pasos + 1 puntos:
        θ = 0, paso, 2·paso, ..., n_pasos·paso
    El último punto tiene θ = n_pasos · paso.
        - 9 pasos  × 36° = 324°  → cos9(324)=cos9(0), sin9(324)=sin9(0)
        - 12 pasos × 27° = 324°  → idem
    Ese último punto es GEOMÉTRICAMENTE IDÉNTICO al primero (324° ≡ 0°).
    Se incluye EXPLÍCITAMENTE para que la polilínea del render cierre
    sin ambigüedad, sin que el render tenga que "adivinar" el cierre.

    Esto NO viola el canon:
        - x, y, z siguen siendo Fraction puro.
        - θ se mantiene en grados canónicos.
        - No se introduce ningún float ni conversión angular interna.

    El punto extra es un alias del nodo 0, no un nodo nuevo del canon.
    Si un consumidor quiere los n_pasos nodos "puros" (sin el cierre),
    puede hacer `theta_vals[:-1]` / `r_vals[:-1]` / `z_vals[:-1]`.
"""
from fractions import Fraction

from .vectores import Vector3_9
from .render_3d import Objeto9, Escena9
from .colores import COLORES_9
from .trigonometria import sin9, cos9
from .constantes import PHI9, PI9, T9, THETA9, U9


_CERO = Fraction(0)
_UNO = Fraction(1)
_DOS = Fraction(2)

# Retículas
PASO_9 = 36      # 9 pasos de 36° = 324°
PASO_12 = 27     # 12 pasos de 27° = 324°
N_PASOS_9 = 9
N_PASOS_12 = 12

# Círculo canónico: alias semántico de Θ₉ = 324 (Fraction).
# ⚠️ NO usar 324.0 (float literal) — viola el canon.
CIRCULO_CANONICO = THETA9


# ============================================================
# ERRORES
# ============================================================

class ErrorGraficador3D(Exception):
    pass


class ErrorSintaxis3D(ErrorGraficador3D):
    pass


class ErrorVariable3D(ErrorGraficador3D):
    pass


class ErrorEvaluacion3D(ErrorGraficador3D):
    pass


class ErrorCanon3D(ErrorGraficador3D):
    pass


# ============================================================
# φ₉ⁿ — POTENCIA CON EXPONENTE ENTERO
# ============================================================

def phi9_pot(n):
    """φ₉ⁿ = (16/9)ⁿ, con n ENTERO (Álgebra v2.0, Axioma 2)."""
    if isinstance(n, Fraction):
        if n.denominator != 1:
            raise ErrorCanon3D(
                f"φ₉^({n}) no está definido en el canon: "
                f"el exponente debe ser entero. "
                f"Muestrea θ en múltiplos de 36 (u₉)."
            )
        n = n.numerator
    if not isinstance(n, int):
        raise ErrorCanon3D(
            f"φ₉^n requiere exponente entero, no {type(n).__name__}."
        )
    return PHI9 ** n


# ============================================================
# ENTORNO DE EVALUACIÓN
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


def _forzar_fraction(resultado, expresion, contexto):
    if isinstance(resultado, float):
        raise ErrorCanon3D(
            f"{expresion!r} produjo float en {contexto}. "
            f"El canon no permite float. Usa phi9_pot con enteros."
        )
    if isinstance(resultado, bool):
        raise ErrorEvaluacion3D(
            f"{expresion!r} produjo bool en {contexto}."
        )
    if isinstance(resultado, int):
        resultado = Fraction(resultado)
    if not isinstance(resultado, Fraction):
        raise ErrorEvaluacion3D(
            f"{expresion!r} no es Fraction: {type(resultado).__name__}."
        )
    return resultado


def _eval(expresion, entorno, contexto):
    builtins_seguros = {"abs": abs, "int": int, "Fraction": Fraction}
    try:
        r = eval(expresion, {"__builtins__": builtins_seguros}, entorno)
    except ZeroDivisionError:
        raise ErrorEvaluacion3D(f"División por cero en {contexto}")
    except NameError as e:
        raise ErrorVariable3D(f"Variable desconocida en {expresion!r}: {e}")
    except ErrorCanon3D:
        raise
    except Exception as e:
        raise ErrorEvaluacion3D(
            f"Error al evaluar {expresion!r} en {contexto}: {e}"
        )
    return _forzar_fraction(r, expresion, contexto)


# ============================================================
# GENERADORES 3D
# ============================================================

def generar_explicita_3d(expr_z, x_min, x_max, y_min, y_max, n_x, n_y):
    """Superficie z = f(x, y). Malla n_x × n_y."""
    x_min = Fraction(x_min); x_max = Fraction(x_max)
    y_min = Fraction(y_min); y_max = Fraction(y_max)
    if x_max <= x_min or y_max <= y_min:
        raise ErrorGraficador3D("Rango inválido: máx debe ser > mín.")

    entorno_base = {}
    entorno_base.update(CONSTANTES_CANON)
    entorno_base.update(FUNCIONES_CANON)

    x_vals = []
    for i in range(n_x + 1):
        t = Fraction(i, n_x)
        x_vals.append(x_min + t * (x_max - x_min))

    y_vals = []
    for j in range(n_y + 1):
        t = Fraction(j, n_y)
        y_vals.append(y_min + t * (y_max - y_min))

    z_vals = []
    for x in x_vals:
        fila = []
        for y in y_vals:
            entorno = dict(entorno_base)
            entorno["x"] = x
            entorno["y"] = y
            z = _eval(expr_z, entorno, f"x={x}, y={y}")
            fila.append(z)
        z_vals.append(fila)

    return {
        "x_vals": x_vals,
        "y_vals": y_vals,
        "z_vals": z_vals,
        "n_x": n_x,
        "n_y": n_y,
    }


def generar_parametrica_3d(expr_x, expr_y, expr_z, t_min, t_max, n_pasos):
    """
    Curva paramétrica (x(t), y(t), z(t)).

    ⚠️ Las paramétricas NO aplican conversión angular.
    `t` es un parámetro libre, no un ángulo polar.

    Devuelve n_pasos + 1 puntos, con t = t_min .. t_max inclusive,
    para que t = t_max sea el punto de cierre cuando la curva es cerrada.
    """
    t_min = Fraction(t_min); t_max = Fraction(t_max)
    if t_max <= t_min:
        raise ErrorGraficador3D("t_max debe ser > t_min.")

    entorno_base = {}
    entorno_base.update(CONSTANTES_CANON)
    entorno_base.update(FUNCIONES_CANON)

    puntos = []
    t_vals = []
    ancho = t_max - t_min

    for k in range(n_pasos + 1):
        s = Fraction(k, n_pasos)
        t = t_min + s * ancho
        entorno = dict(entorno_base)
        entorno["t"] = t
        x = _eval(expr_x, entorno, f"t={t}")
        y = _eval(expr_y, entorno, f"t={t}")
        z = _eval(expr_z, entorno, f"t={t}")
        puntos.append(Vector3_9(x, y, z))
        t_vals.append(t)

    return {"puntos": puntos, "t_vals": t_vals}


def generar_cilindrica_3d(expr_r, expr_z, n_pasos, paso_angular=PASO_9):
    """
    Curva cilíndrica (r(θ), θ, z(θ)) con θ = k · paso_angular.

    REGLA DE VISUALIZACIÓN (v2.1):
        - θ(k) = k · paso_angular  con k = 0 .. n_pasos
        - Devuelve EXACTAMENTE n_pasos + 1 puntos:
              k = 0, 1, ..., n_pasos
          El último punto (k = n_pasos) tiene θ = n_pasos · paso.
              - 9  × 36° = 324°  → cos9(324)=cos9(0), sin9(324)=sin9(0)
              - 12 × 27° = 324°  → idem
          Es decir, el último punto es GEOMÉTRICAMENTE IDÉNTICO al primero.
          Se incluye explícitamente para que la polilínea del render cierre
          sin ambigüedad.

        - Los valores r, z son Fraction exacto.
        - θ se mantiene en GRADOS CANÓNICOS, no euclidianos.
        - El punto extra es un alias del nodo 0, no un nodo nuevo del canon.
          Para obtener solo los n_pasos nodos "puros" (sin cierre), usar
          theta_vals[:-1] / r_vals[:-1] / z_vals[:-1].
    """
    entorno_base = {}
    entorno_base.update(CONSTANTES_CANON)
    entorno_base.update(FUNCIONES_CANON)

    puntos = []
    r_vals = []
    theta_vals = []
    z_vals = []

    for k in range(n_pasos + 1):
        theta = (k * paso_angular) % 324
        theta_frac = Fraction(theta)

        entorno = dict(entorno_base)
        entorno["t"] = Fraction(k)
        entorno["theta"] = theta_frac
        r = _eval(expr_r, entorno, f"θ={theta}")
        z = _eval(expr_z, entorno, f"θ={theta}")

        cos_val = cos9(theta)
        sin_val = sin9(theta)
        x = r * cos_val
        y = r * sin_val

        puntos.append(Vector3_9(x, y, z))
        r_vals.append(r)
        theta_vals.append(theta_frac)
        z_vals.append(z)

    return {
        "puntos": puntos,
        "r_vals": r_vals,
        "theta_vals": theta_vals,
        "z_vals": z_vals,
    }


def generar_superficie_cilindrica_3d(expr_r, expr_z, n_theta, n_z):
    """
    Genera una malla de superficie cilíndrica.
    r(t, theta) y z(t, theta).
    
    n_theta: número de divisiones angulares (ej. 36)
    n_z: número de divisiones verticales (ej. 20)
    """
    entorno_base = {}
    entorno_base.update(CONSTANTES_CANON)
    entorno_base.update(FUNCIONES_CANON)

    thetas = [Fraction(k * 324, n_theta) for k in range(n_theta + 1)]
    zetas = [Fraction(k, n_z) for k in range(n_z + 1)] # z de 0 a 1 (t)

    malla = []
    
    # Para cada anillo de Z...
    for j, t_z in enumerate(zetas):
        anillo = []
        for i, theta in enumerate(thetas):
            entorno = dict(entorno_base)
            entorno["t"] = t_z
            entorno["theta"] = theta
            
            # Evaluar radio y altura
            r = _eval(expr_r, entorno, f"θ={theta}, t={t_z}")
            z = _eval(expr_z, entorno, f"θ={theta}, t={t_z}")
            
            # Coordenadas cartesianas canónicas
            theta_int = int(theta) % 324
            x = r * cos9(theta_int)
            y = r * sin9(theta_int)
            
            # Almacenar el vértice
            anillo.append((x, y, z))
            
        malla.append(anillo)

    return malla


def generar_esferica_3d(expr_r, n_theta, n_phi):
    """
    Superficie esférica (r(θ, φ), θ, φ).

    ⚠️ NOTA CANÓNICA:
        cos₉/sin₉ solo válidos para múltiplos de 36°.
        El render debe convertir a euclidiano.

    Nota sobre el cierre (v2.1):
        Al igual que en cilíndrica, se generan n_theta + 1 y n_phi + 1
        muestras para que el último meridiano / paralelo coincida con el
        primero (θ = 324° ≡ 0°, φ = 324° ≡ 0°).
    """
    entorno_base = {}
    entorno_base.update(CONSTANTES_CANON)
    entorno_base.update(FUNCIONES_CANON)

    theta_vals = [Fraction(k * 324, n_theta) for k in range(n_theta + 1)]
    phi_vals = [Fraction(k * 324, n_phi) for k in range(n_phi + 1)]

    puntos = []
    malla = []

    for i, theta in enumerate(theta_vals):
        fila = []
        for j, phi in enumerate(phi_vals):
            entorno = dict(entorno_base)
            entorno["theta"] = theta
            entorno["phi"] = phi
            r = _eval(expr_r, entorno, f"θ={theta}, φ={phi}")

            theta_int = int(theta) % 324
            phi_int = int(phi) % 324

            x = r * cos9(theta_int) * cos9(phi_int)
            y = r * sin9(theta_int) * cos9(phi_int)
            z = r * sin9(phi_int)

            puntos.append(Vector3_9(x, y, z))
            fila.append(len(puntos) - 1)
        malla.append(fila)

    return {
        "puntos": puntos,
        "theta_vals": theta_vals,
        "phi_vals": phi_vals,
        "malla": malla,
    }


# ============================================================
# OBJETOS Y ESCENAS
# ============================================================

def curva_a_objeto9(puntos, nombre="curva", color_nombre="amarillo", cerrar=False):
    """
    Convierte una lista de Vector3_9 en un Objeto9 (curva).

    Si `cerrar=True`, añade una arista del último vértice al primero.
    Como ahora `generar_cilindrica_3d` y `generar_parametrica_3d`
    incluyen explícitamente el punto de cierre (θ = 324° ≡ 0°),
    para círculos NO es necesario pasar `cerrar=True` (el último
    vértice ya coincide con el primero). Para curvas abiertas,
    `cerrar=False` (default) es lo correcto.
    """
    aristas = [(i, i + 1) for i in range(len(puntos) - 1)]
    if cerrar and len(puntos) > 2:
        aristas.append((len(puntos) - 1, 0))
    return Objeto9(
        nombre=nombre,
        vertices=puntos,
        aristas=aristas,
        caras=[],
        color=COLORES_9.get(color_nombre, COLORES_9["amarillo"]),
    )


def superficie_a_objeto9(x_vals, y_vals, z_vals, nombre="superficie", color_nombre="cian"):
    n_x = len(x_vals)
    n_y = len(y_vals)
    puntos = []
    for i in range(n_x):
        for j in range(n_y):
            puntos.append(Vector3_9(x_vals[i], y_vals[j], z_vals[i][j]))
    caras = []
    for i in range(n_x - 1):
        for j in range(n_y - 1):
            a = i * n_y + j
            b = i * n_y + (j + 1)
            c = (i + 1) * n_y + (j + 1)
            d = (i + 1) * n_y + j
            caras.append((a, b, c, d))
    return Objeto9(
        nombre=nombre,
        vertices=puntos,
        aristas=[],
        caras=caras,
        color=COLORES_9.get(color_nombre, COLORES_9["cian"]),
    )


def escena_de_objetos(objetos):
    esc = Escena9()
    for obj in objetos:
        esc.agregar(obj)
    return esc


def objeto9_a_dict(obj):
    return {
        "nombre": obj.nombre,
        "vertices": [v.a_tupla() for v in obj.vertices],
        "aristas": list(obj.aristas),
        "caras": list(obj.caras),
        "color": obj.color,
    }


__all__ = [
    "ErrorGraficador3D",
    "ErrorSintaxis3D",
    "ErrorVariable3D",
    "ErrorEvaluacion3D",
    "ErrorCanon3D",
    "CONSTANTES_CANON",
    "FUNCIONES_CANON",
    "phi9_pot",
    "PASO_9", "PASO_12", "N_PASOS_9", "N_PASOS_12",
    "CIRCULO_CANONICO",
    "generar_explicita_3d",
    "generar_parametrica_3d",
    "generar_cilindrica_3d",
    "generar_superficie_cilindrica_3d",
    "generar_esferica_3d",
    "curva_a_objeto9",
    "superficie_a_objeto9",
    "escena_de_objetos",
    "objeto9_a_dict",
]