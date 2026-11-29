# -*- coding: utf-8 -*-
"""
Módulo Química Helicoidal — NÚCLEO MATEMÁTICO.

Átomos, enlaces, reacciones, termoquímica, ácidos/bases y cinética
en el canon Base 9.

REGLA FUNDAMENTAL:
    - TODO en Fraction puro.
    - CERO float en el núcleo.
    - CERO math, numpy, streamlit en el núcleo.
    - El factor radial φ₉^(2r/324) solo se define en la retícula
      de u₉ = 36° (r debe ser múltiplo de 36).
"""
from fractions import Fraction


# ============================================================
# CONSTANTES QUÍMICAS DEL CANON (Fraction puro)
# ============================================================

R_9 = Fraction(81, 16)             # Constante de gases
K_B_9 = Fraction(81, 16)           # Boltzmann
N_A_9 = Fraction(81, 1)            # Avogadro (canónico: 81)
E_9_Q = Fraction(9, 1)             # Carga elemental
E_ION_H_9 = Fraction(68, 5) * Fraction(81, 256)  # Ionización del H (eV) = 1377/320
PH_NEUTRO_9 = Fraction(9, 2)       # pH neutro = 4.5

NIVELES_CANON = [1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 27]

# Constantes de la retícula
U9 = 36                            # u₉ = 36°
THETA9 = 324                       # Θ₉ = 324°


# ============================================================
# UTILIDADES INTERNAS
# ============================================================

def _a_fraction(x):
    """Convierte x a Fraction (acepta int, str, Fraction)."""
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return Fraction(x, 1)
    if isinstance(x, str):
        return Fraction(x)
    return Fraction(x)


def _es_multiplo_reticula(r, u=U9):
    """Verifica si r es múltiplo de u₉ (retícula)."""
    return r % u == 0


def _log9_exacto(x):
    """
    log₉ de x para x que sea potencia entera de 9.

    log_9(9^k) = k

    Si x no es potencia de 9, se eleva ValueError porque
    el resultado no es exacto en Fraction.
    """
    x = _a_fraction(x)
    if x <= 0:
        raise ValueError("log_9 requiere x > 0")
    if x == 1:
        return Fraction(0)

    # Verificar si x = 9^k para algún k entero
    # x = p/q, y queremos (p/q) = 9^k = 3^(2k)
    # Es decir p/q debe ser potencia de 3 con exponente par
    num = x.numerator
    den = x.denominator

    def _potencia_3(n):
        """Devuelve k si n = 3^k, si no devuelve None."""
        if n <= 0:
            return None
        k = 0
        while n > 1 and n % 3 == 0:
            n //= 3
            k += 1
        return k if n == 1 else None

    k_num = _potencia_3(num)
    k_den = _potencia_3(den)

    if k_num is None or k_den is None:
        raise ValueError(
            f"log_9({x}) no es exacto en Fraction. "
            f"El argumento debe ser potencia entera de 9."
        )

    exponente_total = k_num - k_den
    if exponente_total % 2 != 0:
        raise ValueError(
            f"log_9({x}) no es entero. "
            f"El argumento debe ser 9^k para k entero."
        )

    return Fraction(exponente_total // 2)


def _potencia_9_entera(k):
    """Devuelve 9^k como Fraction (k puede ser negativo)."""
    k = int(k)
    if k >= 0:
        return Fraction(9) ** k
    return Fraction(1, 9 ** (-k))


# ============================================================
# 1. ESTRUCTURA ATÓMICA
# ============================================================

def numero_atomico_helicoidal(elemento=None):
    """
    Devuelve el número atómico Z de un elemento, o la lista completa
    de números atómicos canónicos si no se pasa argumento.

    Args:
        elemento: símbolo del elemento (str) o número (int) o None

    Returns:
        - None: devuelve NIVELES_CANON (lista completa)
        - int/str: devuelve Z del elemento
    """
    if elemento is None:
        return list(NIVELES_CANON)

    tabla = {
        "H": 1, "He": 2, "Li": 3, "Be": 4, "B": 5, "C": 6,
        "N": 7, "O": 8, "F": 9, "Ne": 10, "Na": 11, "Mg": 12,
        "Al": 13, "Si": 14, "P": 15, "S": 16, "Cl": 17, "Ar": 18,
        "K": 19, "Ca": 20, "Sc": 21, "Ti": 22, "V": 23,
        "Cr": 24, "Mn": 25, "Fe": 26, "Co": 27,
    }
    if isinstance(elemento, int):
        return elemento
    return tabla.get(elemento, 1)


def niveles_energia_atomico(n, Z=1):
    """
    Energía del nivel n para número atómico Z.

    Fórmula canónica:
        E_n = -13.6 · (Z²/n²) · (81/256)

    donde 81/256 = 1/π₉ y 13.6 = 68/5.

    Args:
        n (int): Nivel de energía. Debe estar en NIVELES_CANON.
        Z (int): Número atómico. Default 1 (hidrógeno).

    Returns:
        Fraction: Energía en eV (negativa)

    Raises:
        ValueError: si n no está en NIVELES_CANON, o n<0, o Z<0
    """
    n = int(n)
    Z = int(Z)

    if n <= 0:
        raise ValueError(f"n debe ser > 0, recibido: {n}")
    if Z <= 0:
        raise ValueError(f"Z debe ser > 0, recibido: {Z}")
    if n not in NIVELES_CANON:
        raise ValueError(
            f"n = {n} no está en NIVELES_CANON = {NIVELES_CANON}"
        )

    factor_13_6 = Fraction(68, 5)
    factor_pi9_inv = Fraction(81, 256)

    E = -factor_13_6 * Fraction(Z * Z, n * n) * factor_pi9_inv
    return E


def configuracion_electronica(n_electrones):
    """
    Configuración electrónica en el canon Base 9.

    Orden de llenado (Aufbau canónico):
        1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, 5s, 4d, 5p, ...

    Returns:
        list[tuple]: [(orbital, electrones), ...]
    """
    n = int(n_electrones)
    if n <= 0:
        return []

    orden_orbitales = [
        ("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6),
        ("4s", 2), ("3d", 10), ("4p", 6), ("5s", 2), ("4d", 10),
        ("5p", 6), ("6s", 2), ("4f", 14), ("5d", 10), ("6p", 6),
    ]

    restantes = n
    config = []
    for orbital, cap in orden_orbitales:
        if restantes <= 0:
            break
        ocupados = min(restantes, cap)
        config.append((orbital, ocupados))
        restantes -= ocupados

    return config


# ============================================================
# 2. ENLACES
# ============================================================

def energia_enlace_coulomb_cuadrado(q1, q2, r):
    """
    Energía de Coulomb al cuadrado (canon Base 9).

    Fórmula:
        E² = (k₉ · q₁ · q₂ / r)²

    Nota: para r múltiplo de 36, el factor radial φ₉^(2r/324)
    puede calcularse como φ₉^(r/162). Cuando r/162 es entero,
    el resultado sigue siendo Fraction.

    Args:
        q1, q2: cargas (números, se convierten a Fraction)
        r: distancia (entero > 0, preferiblemente múltiplo de 36)

    Returns:
        Fraction con E² (siempre positivo)

    Raises:
        ValueError: si r <= 0
    """
    r = int(r)
    if r <= 0:
        raise ValueError(f"r debe ser > 0, recibido: {r}")
    if not _es_multiplo_reticula(r, U9):
        raise ValueError(
            f"θ = {r} no es múltiplo de u₉ = {U9}°. "
            f"El factor radial solo se define en la retícula."
        )

    q1 = _a_fraction(q1)
    q2 = _a_fraction(q2)

    k9 = Fraction(9, 1)
    base = k9 * q1 * q2 / Fraction(r, 1)
    base_cuadrado = base ** 2

    # φ₉^(2r/324) = φ₉^(r/162). Solo aplicamos si r/162 es entero.
    phi9 = Fraction(16, 9)
    exponente_num = 2 * r
    exponente_den = THETA9

    # Reducir exponente
    g = _gcd(exponente_num, exponente_den)
    exp_num = exponente_num // g
    exp_den = exponente_den // g

    if exp_den == 1:
        factor_radial = phi9 ** exp_num
    else:
        # Exponente no entero: el resultado no es Fraction exacta.
        # En el canon, devolvemos solo el término base (o aplicamos
        # la potencia entera más cercana).
        factor_radial = Fraction(1, 1)

    return base_cuadrado * factor_radial


def _gcd(a, b):
    """GCD entero sin math (Euclides)."""
    while b:
        a, b = b, a % b
    return abs(a)


def energia_enlace_covalente_cuadrado(E_A, E_B):
    """
    Energía de enlace covalente al cuadrado.

    Fórmula:
        E² = E_A · E_B

    Args:
        E_A, E_B: energías de enlace (números → Fraction)

    Returns:
        Fraction: E²
    """
    return _a_fraction(E_A) * _a_fraction(E_B)


def longitud_enlace(r0, k=0):
    """
    Longitud de enlace canónica.

    Fórmula:
        r = r₀ · φ₉^k

    Args:
        r0: longitud base
        k (int): exponente entero (default 0)

    Returns:
        Fraction
    """
    r0 = _a_fraction(r0)
    k = int(k)
    phi9 = Fraction(16, 9)
    if k >= 0:
        return r0 * (phi9 ** k)
    return r0 / (phi9 ** (-k))


def angulo_enlace_helicoidal(n_pares):
    """
    Ángulo de enlace helicoidal según pares de electrones.

    Fórmula canónica:
        θ = Θ₉ / n = 324° / n

    n=2 → 162° (lineal)
    n=3 → 108° (trigonal)
    n=4 → 81° (tetraédrico)
    n=6 → 54° (octaédrico)
    """
    n = int(n_pares)
    if n <= 0:
        return Fraction(0)
    return Fraction(THETA9, n)


# ============================================================
# 3. CINÉTICA Y EQUILIBRIO
# ============================================================

def velocidad_reaccion(k, concentraciones, ordenes):
    """v = k · ∏ [A_i]^a_i (orden entero)."""
    k = _a_fraction(k)
    v = k
    for c, a in zip(concentraciones, ordenes):
        c = _a_fraction(c)
        a = _a_fraction(a)
        if a.denominator != 1:
            raise ValueError(
                f"Orden no entero: {a}. Solo se admiten órdenes enteros."
            )
        v *= c ** int(a)
    return v


def ecuacion_arrhenius(A, Ea, T, R=None):
    """
    Ecuación de Arrhenius canónica.

    Fórmula:
        k = A · 9^(-Ea/(R₉·T))

    Restricción: Ea/(R₉·T) debe ser entero para que el resultado
    sea Fraction exacta.

    Args:
        A: factor preexponencial
        Ea: energía de activación
        T: temperatura (>0)
        R: constante de gases (default R_9)

    Returns:
        Fraction

    Raises:
        ValueError: si T<=0 o si Ea/(R·T) no es entero
    """
    A = _a_fraction(A)
    Ea = _a_fraction(Ea)
    T = _a_fraction(T)
    R = _a_fraction(R) if R is not None else R_9

    if T <= 0:
        raise ValueError("T debe ser > 0")

    exponente = -Ea / (R * T)

    if exponente.denominator != 1:
        raise ValueError(
            f"Ea/(R·T) = {exponente} no es entero. "
            f"El canon solo admite exponentes enteros en Fraction."
        )

    return A * _potencia_9_entera(int(exponente))


def equilibrio_kc(productos, reactivos):
    """Kc = ∏[productos] / ∏[reactivos]."""
    if not reactivos:
        raise ValueError("Reactivos vacíos")

    num = Fraction(1)
    for p in productos:
        num *= _a_fraction(p)

    den = Fraction(1)
    for r in reactivos:
        r = _a_fraction(r)
        if r == 0:
            raise ValueError("Reactivo igual a 0")
        den *= r

    return num / den


def constante_equilibrio_gibbs(delta_G, T, R=None):
    """
    Constante de equilibrio desde ΔG.

    Fórmula:
        K = 9^(-ΔG/(R₉·T))

    Restricción: -ΔG/(R₉·T) debe ser entero.

    Args:
        delta_G: energía libre de Gibbs
        T: temperatura (>0)
        R: constante de gases (default R_9)

    Raises:
        ValueError: si T<=0 o exponente no entero
    """
    delta_G = _a_fraction(delta_G)
    T = _a_fraction(T)
    R = _a_fraction(R) if R is not None else R_9

    if T <= 0:
        raise ValueError("T debe ser > 0")

    exponente = -delta_G / (R * T)

    if exponente.denominator != 1:
        raise ValueError(
            f"-ΔG/(R·T) = {exponente} no es entero."
        )

    return _potencia_9_entera(int(exponente))


# ============================================================
# 4. DISOLUCIONES
# ============================================================

def ley_henry(k_H, presion):
    """C = k_H · P."""
    return _a_fraction(k_H) * _a_fraction(presion)


def ley_raoult(x_soluto, P_puro):
    """P = (1 - x_soluto) · P_puro."""
    x = _a_fraction(x_soluto)
    return (Fraction(1) - x) * _a_fraction(P_puro)


# ============================================================
# 5. TERMOQUÍMICA
# ============================================================

def entalpia_reaccion(H_productos, H_reactivos):
    """ΔH = ΣH_productos - ΣH_reactivos."""
    sp = sum((_a_fraction(h) for h in H_productos), Fraction(0))
    sr = sum((_a_fraction(h) for h in H_reactivos), Fraction(0))
    return sp - sr


def entropia_reaccion(S_productos, S_reactivos):
    """ΔS = ΣS_productos - ΣS_reactivos."""
    sp = sum((_a_fraction(s) for s in S_productos), Fraction(0))
    sr = sum((_a_fraction(s) for s in S_reactivos), Fraction(0))
    return sp - sr


def energia_libre_gibbs(H, T, S):
    """
    ΔG = H - T·S.

    Args:
        H: entalpía
        T: temperatura
        S: entropía
    """
    return _a_fraction(H) - _a_fraction(T) * _a_fraction(S)


def espontaneidad(dG):
    """Devuelve 'espontánea' / 'no espontánea' / 'equilibrio'."""
    dG = _a_fraction(dG)
    if dG < 0:
        return "espontánea"
    if dG > 0:
        return "no espontánea"
    return "equilibrio"


# ============================================================
# 6. ÁCIDOS Y BASES
# ============================================================

def ph_desde_concentracion(H_conc):
    """pH₉ = -log₉([H⁺])."""
    c = _a_fraction(H_conc)
    if c <= 0:
        raise ValueError("[H⁺] debe ser > 0")
    return -_log9_exacto(c)


def poh_desde_concentracion(OH_conc):
    """pOH₉ = -log₉([OH⁻])."""
    c = _a_fraction(OH_conc)
    if c <= 0:
        raise ValueError("[OH⁻] debe ser > 0")
    return -_log9_exacto(c)


def ph_desde_poh(pOH):
    """pH₉ = 9 - pOH₉."""
    return Fraction(9) - _a_fraction(pOH)


def constante_acidez_desde_Ka(Ka):
    """pKa₉ = -log₉(Ka)."""
    Ka = _a_fraction(Ka)
    if Ka <= 0:
        raise ValueError("Ka debe ser > 0")
    return -_log9_exacto(Ka)


def buffer_hasselbalch(pKa, A_concentracion, HA_concentracion):
    """
    pH₉ = pKa₉ + log₉([A⁻]/[HA]).

    Args:
        pKa: constante de acidez
        A_concentracion: [A⁻]
        HA_concentracion: [HA]

    Raises:
        ValueError: si A_concentracion <= 0 o HA_concentracion <= 0
    """
    pKa = _a_fraction(pKa)
    A = _a_fraction(A_concentracion)
    HA = _a_fraction(HA_concentracion)

    if A <= 0 or HA <= 0:
        raise ValueError("Concentraciones deben ser > 0")

    return pKa + _log9_exacto(A / HA)


def ph_neutro():
    """pH neutro canónico = 4.5."""
    return PH_NEUTRO_9


# ============================================================
# 7. CINÉTICA (vida media)
# ============================================================

def vida_media_primer_orden(k):
    """
    t½ = T₉ / k = (1/3) / k (primer orden).

    En el canon Base 9, la vida media del primer orden
    usa T₉ = 1/3 en lugar de log₉(2).

    Args:
        k: constante de velocidad (>0)

    Raises:
        ValueError: si k <= 0
    """
    k = _a_fraction(k)
    if k <= 0:
        raise ValueError("k debe ser > 0")
    T9 = Fraction(1, 3)
    return T9 / k


def vida_media_segundo_orden(k, A0):
    """t½ = 1 / (k · A₀) (segundo orden)."""
    k = _a_fraction(k)
    A0 = _a_fraction(A0)
    if k <= 0 or A0 <= 0:
        raise ValueError("k y A₀ deben ser > 0")
    return Fraction(1) / (k * A0)


# ============================================================
# 8. CONSTANTES QUÍMICAS
# ============================================================

def constantes_quimicas():
    """Devuelve las constantes químicas del canon."""
    return {
        "R_9": {"valor": str(R_9), "descripcion": "Constante de gases"},
        "K_B_9": {"valor": str(K_B_9), "descripcion": "Constante de Boltzmann"},
        "N_A_9": {"valor": str(N_A_9), "descripcion": "Número de Avogadro"},
        "E_9_Q": {"valor": str(E_9_Q), "descripcion": "Carga elemental"},
        "E_ION_H_9": {"valor": str(E_ION_H_9), "descripcion": "Ionización del H (eV)"},
        "PH_NEUTRO_9": {"valor": str(PH_NEUTRO_9), "descripcion": "pH neutro canónico"},
        "U9": {"valor": str(U9), "descripcion": "Paso de retícula (grados)"},
        "THETA9": {"valor": str(THETA9), "descripcion": "Círculo pleno (grados)"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "R_9", "K_B_9", "N_A_9", "E_9_Q", "E_ION_H_9",
    "PH_NEUTRO_9", "NIVELES_CANON", "U9", "THETA9",
    # Estructura atómica
    "numero_atomico_helicoidal",
    "niveles_energia_atomico",
    "configuracion_electronica",
    # Enlaces
    "energia_enlace_coulomb_cuadrado",
    "energia_enlace_covalente_cuadrado",
    "longitud_enlace",
    "angulo_enlace_helicoidal",
    # Cinética y equilibrio
    "velocidad_reaccion",
    "ecuacion_arrhenius",
    "equilibrio_kc",
    "constante_equilibrio_gibbs",
    # Disoluciones
    "ley_henry",
    "ley_raoult",
    # Termoquímica
    "entalpia_reaccion",
    "entropia_reaccion",
    "energia_libre_gibbs",
    "espontaneidad",
    # Ácidos y bases
    "ph_desde_concentracion",
    "poh_desde_concentracion",
    "ph_desde_poh",
    "constante_acidez_desde_Ka",
    "buffer_hasselbalch",
    "ph_neutro",
    # Vida media
    "vida_media_primer_orden",
    "vida_media_segundo_orden",
    # Constantes
    "constantes_quimicas",
]