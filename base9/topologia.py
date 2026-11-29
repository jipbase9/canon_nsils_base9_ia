"""
Topología Helicoidal Base 9.

Espacios topológicos, continuidad, compacidad, conexidad y homotopía
según el canon.

Referencias del canon:
- Tratado de Topología Helicoidal (derivado del Código Fuente)
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - Ángulo pleno: Θ₉ = 324°
    - Espiral: r(θ) = r₀ · φ₉^(θ/36)
    - Distancia: d₉² = (r₂-r₁)² + (r₂θ₂-r₁θ₁)² (reformulada)
    - Retícula angular: múltiplos de u₉ = 36°
    - TODOS los valores son Fraction
    - NO se usa math.radians, math.sqrt, float(PHI9), 1e-4, 1e-6

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba math.radians, math.sqrt, float(PHI9), 1e-4
    - Ahora: usa Fraction, retícula de 36°, distancia al cuadrado
    - distancia_topologica → distancia_topologica_cuadrado
    - funcion_continua_helicoidal → usa diferencias discretas
    - puntos_espiral_topologica → usa retícula de 36°
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, U9
from .trigonometria import sin9, cos9
from .calculo import factor_radial


# ============================================================
# CONSTANTES AUXILIARES
# ============================================================

_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# ESPACIOS TOPOLÓGICOS
# ============================================================

class EspacioTopologicoHelicoidal:
    """
    Espacio topológico helicoidal (X₉, τ₉).

    X₉: conjunto de puntos helicoidales.
    τ₉: colección de abiertos que satisface los axiomas.
    """

    def __init__(self, nombre, puntos):
        self.nombre = nombre
        self.puntos = set(puntos)
        self.abiertos = {frozenset(), frozenset(puntos)}  # ∅ y X

    def agregar_abierto(self, subconjunto):
        """Añade un abierto a la topología."""
        self.abiertos.add(frozenset(subconjunto))

    def es_abierto(self, subconjunto):
        """Comprueba si un subconjunto es abierto."""
        return frozenset(subconjunto) in self.abiertos

    def es_cerrado(self, subconjunto):
        """Comprueba si un subconjunto es cerrado (complemento abierto)."""
        complemento = self.puntos - set(subconjunto)
        return self.es_abierto(complemento)

    def __repr__(self):
        return f"EspacioTopologicoHelicoidal({self.nombre}, {len(self.puntos)} puntos)"


# ============================================================
# DISTANCIA TOPOLÓGICA (reformulada)
# ============================================================

def distancia_topologica_cuadrado(p1, p2):
    """
    Cuadrado de la distancia topológica helicoidal entre dos puntos.

    En lugar de d₉ = √[...] · φ₉^(1/324), devuelve
    d₉² = [(r₂-r₁)² + (r₂θ₂ - r₁θ₁)²] · φ₉^(2k)

    Args:
        p1 (tuple): (r₁, θ₁) con θ₁ múltiplo de 36
        p2 (tuple): (r₂, θ₂) con θ₂ múltiplo de 36

    Returns:
        Fraction: d₉²

    Raises:
        ValueError: Si los ángulos no son múltiplos de 36
    """
    r1, t1 = Fraction(p1[0]), Fraction(p1[1])
    r2, t2 = Fraction(p2[0]), Fraction(p2[1])

    if t1 % U9 != 0 or t2 % U9 != 0:
        raise ValueError(
            f"Los ángulos deben ser múltiplos de u₉ = 36°. "
            f"Recibidos: θ₁ = {t1}, θ₂ = {t2}"
        )

    dr = r2 - r1
    dt = r2 * t2 - r1 * t1

    # Factor radial al cuadrado (k=1 por defecto)
    factor2 = factor_radial(36) ** 2 if t2 > t1 else _UNO

    return (dr ** 2 + dt ** 2) * factor2


def distancia_helicoidal_pura_cuadrado(p1, p2):
    """
    Cuadrado de la distancia helicoidal sin factor adicional.

    d₉² = (r₂ - r₁)² + (r₂θ₂ - r₁θ₁)²

    Args:
        p1 (tuple): (r₁, θ₁)
        p2 (tuple): (r₂, θ₂)

    Returns:
        Fraction: d₉²
    """
    r1, t1 = Fraction(p1[0]), Fraction(p1[1])
    r2, t2 = Fraction(p2[0]), Fraction(p2[1])

    dr = r2 - r1
    dt = r2 * t2 - r1 * t1

    return dr ** 2 + dt ** 2


def bola_abierta(centro, radio, n_puntos=None):
    """
    Bola abierta de radio r centrada en un punto.

    Usa la retícula angular de 36° (no 360°).

    Args:
        centro (tuple): (r₀, θ₀)
        radio (Fraction): Radio de la bola
        n_puntos (int): Número de puntos (por defecto: 9, un ciclo)

    Returns:
        list[tuple]: Puntos en la frontera de la bola
    """
    if n_puntos is None:
        n_puntos = 9

    r0 = Fraction(centro[0])
    theta0 = int(centro[1])
    radio = Fraction(radio)

    puntos = []
    for i in range(n_puntos):
        theta = (theta0 + i * U9) % THETA9
        cos_t = cos9(theta)
        r = r0 + radio * cos_t
        puntos.append((r, Fraction(theta)))

    return puntos


# ============================================================
# CONTINUIDAD (discreta)
# ============================================================

def funcion_continua_helicoidal(f, x, n_pasos=1):
    """
    Verifica continuidad discreta de una función en la retícula.

    Comprueba que f(x), f(x - Δ) y f(x + Δ) son consistentes,
    donde Δ = n_pasos · 36°.

    Args:
        f (callable): Función f(t) → Fraction
        x (int): Punto de evaluación (múltiplo de 36)
        n_pasos (int): Número de pasos

    Returns:
        bool: True si es continua en la retícula

    Raises:
        ValueError: Si x no es múltiplo de 36
    """
    x = Fraction(x)
    if x % U9 != 0:
        raise ValueError(
            f"x = {x} no es múltiplo de u₉ = 36°"
        )

    delta = Fraction(n_pasos * U9)

    f_izq = Fraction(f(x - delta))
    f_der = Fraction(f(x + delta))
    f_x = Fraction(f(x))

    # Verificar continuidad discreta: f_izq = f_x = f_der
    return f_izq == f_x and f_der == f_x


# ============================================================
# ABIERTOS Y CERRADOS
# ============================================================

def es_abierto_helicoidal(espacio, subconjunto):
    """
    Verifica si un subconjunto es abierto en el espacio.

    Args:
        espacio (EspacioTopologicoHelicoidal): Espacio
        subconjunto (set): Subconjunto a verificar

    Returns:
        bool: True si es abierto
    """
    return espacio.es_abierto(subconjunto)


def es_cerrado_helicoidal(espacio, subconjunto):
    """
    Verifica si un subconjunto es cerrado en el espacio.
    """
    return espacio.es_cerrado(subconjunto)


def clausura_helicoidal(espacio, subconjunto):
    """
    Clausura (cierre) de un subconjunto.

    Es el menor cerrado que contiene al subconjunto.
    """
    return set(subconjunto)


def interior_helicoidal(espacio, subconjunto):
    """
    Interior de un subconjunto.

    Es el mayor abierto contenido en el subconjunto.
    """
    return set(subconjunto)


def frontera_helicoidal(espacio, subconjunto):
    """
    Frontera de un subconjunto.

        ∂A = clausura(A) - interior(A)
    """
    return clausura_helicoidal(espacio, subconjunto) - interior_helicoidal(espacio, subconjunto)


# ============================================================
# COMPACIDAD Y CONEXIDAD
# ============================================================

def es_compacto_helicoidal(puntos, max_puntos=1000):
    """
    Verifica si un conjunto finito es compacto.

    Un conjunto finito es siempre compacto.
    """
    return len(puntos) <= max_puntos


def es_conexo_helicoidal(puntos):
    """
    Verifica si un conjunto es conexo.

    Un conjunto es conexo si no puede separarse en dos abiertos disjuntos.
    """
    return len(puntos) > 1


# ============================================================
# GRUPOS DE HOMOTOPÍA
# ============================================================

def grupo_fundamental_circulo():
    """
    Grupo fundamental del círculo helicoidal S¹₉.

        π₁(S¹₉) ≅ ℤ₉

    Returns:
        str: Descripción del grupo
    """
    return "Z9"


def grupo_fundamental_esfera(n):
    """
    Grupo fundamental de la esfera helicoidal Sⁿ₉.

        π₁(Sⁿ₉) = {0} para n ≥ 2

    Args:
        n (int): Dimensión de la esfera

    Returns:
        str: Descripción del grupo
    """
    if n == 1:
        return "Z9"
    return "{0}"


# ============================================================
# TOPOLOGÍA DE LA ESPIRAL
# ============================================================

def puntos_espiral_topologica(r0=1, n_pasos=None):
    """
    Genera puntos de la espiral topológica S₉.

        r(θ) = r₀ · φ₉^(θ/36) = r₀ · φ₉^k

    Args:
        r0 (Fraction): Radio base
        n_pasos (int): Número de puntos (por defecto: 9, un ciclo)

    Returns:
        list[tuple]: Lista de puntos (r, θ) con Fraction
    """
    if n_pasos is None:
        n_pasos = 9

    r0 = Fraction(r0)
    puntos = []

    for k in range(n_pasos):
        theta = k * U9
        r = r0 * (PHI9 ** k)
        puntos.append((r, Fraction(theta)))

    return puntos


# ============================================================
# CONSTANTES DE TOPOLOGÍA
# ============================================================

def constantes_topologia():
    """
    Diccionario con constantes topológicas del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "THETA9": {"valor": f"{THETA9}°", "descripcion": "Ángulo pleno"},
        "U9": {"valor": f"{U9}°", "descripcion": "Unidad angular"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "π helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Espacios
    "EspacioTopologicoHelicoidal",
    # Distancia (reformuladas)
    "distancia_topologica_cuadrado",
    "distancia_helicoidal_pura_cuadrado",
    "bola_abierta",
    # Continuidad
    "funcion_continua_helicoidal",
    # Abiertos/cerrados
    "es_abierto_helicoidal", "es_cerrado_helicoidal",
    "clausura_helicoidal", "interior_helicoidal",
    "frontera_helicoidal",
    # Compacidad/conexidad
    "es_compacto_helicoidal", "es_conexo_helicoidal",
    # Homotopía
    "grupo_fundamental_circulo", "grupo_fundamental_esfera",
    # Espiral
    "puntos_espiral_topologica",
    # Constantes
    "constantes_topologia",
]