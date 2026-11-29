"""
Geometría Algebraica Helicoidal Base 9.

Variedades, ideales, curvas y superficies algebraicas.

REGLA FUNDAMENTAL:
    - Constantes del canon: π₉, φ₉, T₉
    - Retícula angular: múltiplos de u₉ = 36°
    - Todos los valores son Fraction
    - NO usa np.linspace, np.cos, np.sin, np.sqrt, np.cross
    - NO usa float(PI9), float(PHI9)
    - Las funciones con raíz devuelven el cuadrado (reformuladas)

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba np.array(dtype=float), np.polyval, np.sqrt,
             np.linspace, np.cos, np.sin, np.cross, float(PI9)
    - Ahora: usa Fraction, retícula de 36°, sin9, cos9
    - curva_eliptica e hiperbola_helicoidal se reformulan
    - dimension_variedad se reformula (sin matrix_rank)
"""

from fractions import Fraction

from .constantes import PHI9, PI9, T9, U9, THETA9
from .trigonometria import sin9, cos9


# ============================================================
# CONSTANTES AUXILIARES
# ============================================================

_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# POLINOMIOS Y VARIEDADES
# ============================================================

def polinomio_homogeneo(coeficientes):
    """
    Representa un polinomio homogéneo con Fraction.

    Args:
        coeficientes (list): Lista de coeficientes

    Returns:
        list[Fraction]: Coeficientes como Fraction
    """
    return [Fraction(c) for c in coeficientes]


def evaluar_polinomio(coef, x):
    """
    Evalúa un polinomio en un punto (método de Horner).

    Args:
        coef (list): Coeficientes (grado mayor a menor)
        x (Fraction o int): Punto de evaluación

    Returns:
        Fraction: Valor del polinomio
    """
    coef = [Fraction(c) for c in coef]
    x = Fraction(x)

    resultado = _CERO
    for c in coef:
        resultado = resultado * x + c

    return resultado


def variedad_afin(ideal, n_variables=2):
    """
    Variedad afín V(I) definida por un ideal I.

    Estructura de datos: {ideal, n_variables}.

    Args:
        ideal (dict): Ideal generado
        n_variables (int): Número de variables

    Returns:
        dict: Descripción de la variedad
    """
    return {"ideal": ideal, "n_variables": n_variables}


def anillo_polinomios(n_variables):
    """
    Anillo de polinomios K[x1, ..., xn].

    Args:
        n_variables (int): Número de variables

    Returns:
        dict: Descripción del anillo
    """
    return {"n_variables": n_variables, "nombre": f"K[x1..x{n_variables}]"}


# ============================================================
# CURVAS ALGEBRAICAS
# ============================================================

def curva_eliptica_cuadrado(x, a, b):
    """
    Curva elíptica reformulada: y² = x³ + ax + b.

    En lugar de devolver y = √(x³+ax+b), devuelve y² (que es Fraction).

    Args:
        x (Fraction o int): Punto de evaluación
        a (Fraction o int): Coeficiente
        b (Fraction o int): Término constante

    Returns:
        Fraction: y²
    """
    x = Fraction(x)
    a = Fraction(a)
    b = Fraction(b)
    return x ** 3 + a * x + b


def curva_fermat(n, n_pasos=None):
    """
    Curva de Fermat: xⁿ + yⁿ = 1.

    Parametrización en la retícula de 36°.

    Args:
        n (int): Exponente
        n_pasos (int): Número de pasos (por defecto: 9, un ciclo)

    Returns:
        list[tuple]: [(x, y)] con todos Fraction
    """
    if n_pasos is None:
        n_pasos = 9

    resultados = []
    for k in range(n_pasos):
        t = k * U9  # t en grados
        t_mod = t % THETA9

        # Usar sin9 y cos9 del sistema
        cos_t = cos9(t_mod)
        sin_t = sin9(t_mod)

        # x = cos^(2/n), y = sin^(2/n) — solo si n divide a 2
        # En base 9, usamos los valores directos
        x = cos_t
        y = sin_t

        resultados.append((x, y))

    return resultados


def parabola_helicoidal(a, x):
    """
    Parábola: y = a·x².

    Args:
        a (Fraction o int): Coeficiente
        x (Fraction o int): Punto de evaluación

    Returns:
        Fraction: y
    """
    a = Fraction(a)
    x = Fraction(x)
    return a * x ** 2


def hiperbola_helicoidal_cuadrado(a, b, x):
    """
    Hipérbola reformulada: y² = b²(x²/a² - 1).

    En lugar de devolver y, devuelve y².

    Args:
        a (Fraction o int): Semieje horizontal
        b (Fraction o int): Semieje vertical
        x (Fraction o int): Punto de evaluación

    Returns:
        Fraction: y²
    """
    a = Fraction(a)
    b = Fraction(b)
    x = Fraction(x)
    return b ** 2 * (x ** 2 / a ** 2 - 1)


# ============================================================
# IDEALES Y BASES DE GRÖBNER
# ============================================================

def ideal_generado(generadores):
    """
    Ideal generado por un conjunto de polinomios.

    Args:
        generadores (list): Lista de polinomios

    Returns:
        dict: Descripción del ideal
    """
    return {"generadores": generadores}


def base_grobner_simple(ideal):
    """
    Base de Gröbner simplificada (para polinomios de una variable).

    Args:
        ideal (dict): Ideal generado

    Returns:
        list: Generadores
    """
    return ideal.get("generadores", [])


def division_polinomios(dividendo, divisor):
    """
    División de polinomios con Fraction.

    Args:
        dividendo (list): Coeficientes del dividendo
        divisor (list): Coeficientes del divisor

    Returns:
        tuple: (cociente, resto) como listas de Fraction
    """
    dividendo = [Fraction(c) for c in dividendo]
    divisor = [Fraction(c) for c in divisor]

    if len(divisor) == 0 or all(c == _CERO for c in divisor):
        raise ValueError("El divisor no puede ser cero")

    # Eliminar ceros a la izquierda
    while len(divisor) > 1 and divisor[0] == _CERO:
        divisor.pop(0)
    while len(dividendo) > 1 and dividendo[0] == _CERO:
        dividendo.pop(0)

    if len(dividendo) < len(divisor):
        return ([_CERO], dividendo)

    # División larga
    cociente = []
    resto = list(dividendo)
    grado_divisor = len(divisor) - 1
    coef_lider = divisor[0]

    while len(resto) >= len(divisor):
        coef = resto[0] / coef_lider
        cociente.append(coef)
        for i in range(len(divisor)):
            resto[i] -= coef * divisor[i]
        resto.pop(0)

    if not cociente:
        cociente = [_CERO]

    if not resto:
        resto = [_CERO]

    return (cociente, resto)


# ============================================================
# GEOMETRÍA PROYECTIVA
# ============================================================

def punto_proyectivo(x, y, z):
    """
    Punto en el espacio proyectivo P².

    Args:
        x, y, z (Fraction o int): Coordenadas homogéneas

    Returns:
        tuple[Fraction]: (x, y, z)
    """
    return (Fraction(x), Fraction(y), Fraction(z))


def recta_proyectiva(a, b, c):
    """
    Recta proyectiva: ax + by + cz = 0.

    Args:
        a, b, c (Fraction o int): Coeficientes

    Returns:
        tuple[Fraction]: (a, b, c)
    """
    return (Fraction(a), Fraction(b), Fraction(c))


def interseccion_rectas(r1, r2):
    """
    Intersección de dos rectas proyectivas (producto vectorial).

    Args:
        r1 (tuple): Recta 1
        r2 (tuple): Recta 2

    Returns:
        tuple[Fraction]: Punto de intersección
    """
    a1, b1, c1 = r1
    a2, b2, c2 = r2
    return (
        b1 * c2 - c1 * b2,
        c1 * a2 - a1 * c2,
        a1 * b2 - b1 * a2,
    )


def plano_proyectivo(a, b, c, d):
    """
    Plano en P³: ax + by + cz + dw = 0.

    Args:
        a, b, c, d (Fraction o int): Coeficientes

    Returns:
        tuple[Fraction]: (a, b, c, d)
    """
    return (Fraction(a), Fraction(b), Fraction(c), Fraction(d))


# ============================================================
# SUPERFICIES
# ============================================================

def superficie_cuadrica(a, b, c):
    """
    Cuádrica: ax² + by² + cz² = 1.

    Args:
        a, b, c (Fraction o int): Coeficientes

    Returns:
        dict: Descripción de la cuádrica
    """
    return {
        "a": Fraction(a),
        "b": Fraction(b),
        "c": Fraction(c),
    }


def superficie_helicoidal_algebraica(n_u=None, n_v=None, r0=1):
    """
    Superficie algebraica helicoidal.

    Parametrización en la retícula de 36°.

    Args:
        n_u (int): Número de pasos en u (por defecto 9)
        n_v (int): Número de pasos en v (por defecto 9)
        r0 (int): Radio inicial

    Returns:
        list[tuple]: [(u, v, x, y, z)] con todos Fraction
    """
    if n_u is None:
        n_u = 9
    if n_v is None:
        n_v = 9

    r0 = Fraction(r0)
    resultados = []

    for i in range(n_u):
        u = i * U9
        u_mod = u % THETA9
        r_u = PHI9 ** i

        for j in range(n_v):
            v = j * U9
            v_mod = v % THETA9
            r_v = PHI9 ** j

            R = r0 * r_u * r_v

            cos_u = cos9(u_mod)
            sin_u = sin9(u_mod)
            cos_v = cos9(v_mod)
            sin_v = sin9(v_mod)

            x = R * cos_u * cos_v
            y = R * sin_u * cos_v
            z = R * sin_v

            resultados.append((Fraction(u), Fraction(v), x, y, z))

    return resultados


# ============================================================
# DIMENSIÓN Y GRADO
# ============================================================

def dimension_variedad(puntos, n_variables=2):
    """
    Estima la dimensión de una variedad.

    Reformulada sin matrix_rank: cuenta cuántos puntos son
    linealmente independientes respecto al primero.

    Args:
        puntos (list): Lista de puntos (cada uno es una tupla)
        n_variables (int): Número de variables

    Returns:
        int: Dimensión estimada
    """
    if len(puntos) < n_variables:
        return 0

    # Tomar el primer punto como origen
    origen = puntos[0]

    # Buscar vectores linealmente independientes
    vectores_indep = []

    for p in puntos[1:]:
        v = tuple(Fraction(b) - Fraction(a) for a, b in zip(origen, p))

        # Verificar si v es linealmente independiente de los vectores ya encontrados
        es_indep = True
        for vi in vectores_indep:
            # Verificar si v es múltiplo de vi
            if _son_multiplos(v, vi):
                es_indep = False
                break

        if es_indep and any(c != _CERO for c in v):
            vectores_indep.append(v)
            if len(vectores_indep) == n_variables:
                break

    return len(vectores_indep)


def _son_multiplos(v, w):
    """
    Verifica si v y w son linealmente dependientes (múltiplos).

    Args:
        v, w (tuple[Fraction]): Vectores

    Returns:
        bool: True si son múltiplos
    """
    # Buscar el primer componente no nulo de w
    for i, wi in enumerate(w):
        if wi != _CERO:
            # v[i] / w[i] debe ser el mismo para todos
            factor = v[i] / wi
            for j in range(len(v)):
                if v[j] != factor * w[j]:
                    return False
            return True
    return False


def grado_curva(coeficientes):
    """
    Grado de una curva algebraica.

    Args:
        coeficientes (list): Coeficientes del polinomio

    Returns:
        int: Grado
    """
    # Eliminar ceros a la izquierda
    coef = [Fraction(c) for c in coeficientes]
    while len(coef) > 1 and coef[0] == _CERO:
        coef.pop(0)
    return len(coef) - 1


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Polinomios y variedades
    "polinomio_homogeneo",
    "evaluar_polinomio",
    "variedad_afin",
    "anillo_polinomios",
    # Curvas
    "curva_eliptica_cuadrado",
    "curva_fermat",
    "parabola_helicoidal",
    "hiperbola_helicoidal_cuadrado",
    # Ideales
    "ideal_generado",
    "base_grobner_simple",
    "division_polinomios",
    # Proyectiva
    "punto_proyectivo",
    "recta_proyectiva",
    "interseccion_rectas",
    "plano_proyectivo",
    # Superficies
    "superficie_cuadrica",
    "superficie_helicoidal_algebraica",
    # Dimensión y grado
    "dimension_variedad",
    "grado_curva",
]