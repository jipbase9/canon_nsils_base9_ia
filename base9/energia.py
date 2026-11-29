"""
Energía Helicoidal Base 9.

Solar, eólica, nuclear y almacenamiento
según el canon.

Referencias del canon:
- Tratado de Energía Helicoidal (derivado del Código Fuente)
- Tratado de Termodinámica v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - c₉ = 9 (velocidad de la luz helicoidal)
    - φ₉ = 16/9
    - Θ₉ = 324° (ángulo pleno)
    - Factor radial: φ₉^k
    - TODOS los valores son Fraction
    - NO se usa c = 299792458 m/s
    - Las raíces se reformulan como cuadrados

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba math.radians, math.asin, math.sin, math.cos,
             float(C_9), float(PHI9), float('inf'), exponentes no enteros
    - Ahora: usa Fraction, retícula de 36°, sin9/cos9
    - angulo_solar usa retícula en lugar de trigonometría continua
    - irradiancia_directa → irradiancia_cuadrado
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, C9, U9
from .trigonometria import sin9, cos9
from .calculo import factor_radial


# ============================================================
# CONSTANTES DE ENERGÍA DEL CANON
# ============================================================

# Velocidad de la luz helicoidal
C_9 = Fraction(9)

# Gravedad helicoidal
G_9 = Fraction(81, 10)

# Factor de emisión de CO₂ por defecto
FACTOR_EMISION_9 = Fraction(5, 10)

# Eficiencia solar por defecto
EFICIENCIA_SOLAR_9 = Fraction(2, 10)

# Coeficiente de potencia eólico
CP_9 = Fraction(4, 10)

# Eficiencia hidroeléctrica
EFICIENCIA_HIDRO_9 = Fraction(9, 10)

# Fracciones auxiliares
_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# ENERGÍA SOLAR
# ============================================================

def potencia_solar(Irradiancia, Area, eficiencia=None):
    """
    Potencia solar.

        P = I · A · η

    Args:
        Irradiancia (Fraction): Irradiancia (W/m²)
        Area (Fraction): Área (m²)
        eficiencia (Fraction): Eficiencia (default: 2/10)

    Returns:
        Fraction: Potencia (W)
    """
    if eficiencia is None:
        eficiencia = EFICIENCIA_SOLAR_9
    return Fraction(Irradiancia) * Fraction(Area) * Fraction(eficiencia)


def energia_solar_diaria(P, horas_sol=5):
    """E = P · h."""
    return Fraction(P) * Fraction(horas_sol)


def angulo_solar_reticula(latitud_int, declinacion_int, hora_int):
    """
    Ángulo solar en la retícula de 36°.

    Solo se admiten ángulos múltiplos de 36°.

    Args:
        latitud_int (int): Latitud (múltiplo de 36)
        declinacion_int (int): Declinación (múltiplo de 36)
        hora_int (int): Hora (múltiplo de 36)

    Returns:
        Fraction: Ángulo solar en grados

    Raises:
        ValueError: Si algún ángulo no es múltiplo de 36
    """
    for nombre, ang in [("latitud", latitud_int),
                        ("declinacion", declinacion_int),
                        ("hora", hora_int)]:
        if int(ang) % U9 != 0:
            raise ValueError(
                f"{nombre} = {ang} no es múltiplo de u₉ = 36°"
            )

    lat_mod = int(latitud_int) % 324
    dec_mod = int(declinacion_int) % 324
    hora_mod = int(hora_int) % 324

    sin_lat = sin9(lat_mod)
    cos_lat = cos9(lat_mod)
    sin_dec = sin9(dec_mod)
    cos_dec = cos9(dec_mod)
    cos_hora = cos9(hora_mod)

    sin_altura = sin_lat * sin_dec + cos_lat * cos_dec * cos_hora

    # Redondear a la retícula
    altura = sin_altura * 324
    return Fraction(int(altura) % 324)


def irradiancia_cuadrado(I0, k=1):
    """
    Cuadrado de la irradiancia directa.

    En lugar de I = I₀·0.7^(AM^0.678), devuelve I².

    I² = I₀² · φ₉^(2k)

    Args:
        I0 (Fraction): Irradiancia extraterrestre
        k (int): Exponente entero

    Returns:
        Fraction: I²
    """
    I0 = Fraction(I0)
    factor2 = PHI9 ** (2 * int(k))
    return I0 ** 2 * factor2


# ============================================================
# ENERGÍA EÓLICA
# ============================================================

def potencia_eolica(rho, A, v, Cp=None):
    """
    Potencia eólica.

        P = 0.5 · ρ · A · v³ · Cp

    Args:
        rho (Fraction): Densidad del aire
        A (Fraction): Área del rotor
        v (Fraction): Velocidad del viento
        Cp (Fraction): Coeficiente de potencia

    Returns:
        Fraction: Potencia (W)
    """
    if Cp is None:
        Cp = CP_9

    return (
        Fraction(1, 2)
        * Fraction(rho)
        * Fraction(A)
        * Fraction(v) ** 3
        * Fraction(Cp)
    )


def limite_betz():
    """Límite de Betz: 16/27."""
    return Fraction(16, 27)


def velocidad_optima(v_entrada):
    """Velocidad óptima: v_opt = (2/3)·v_entrada."""
    return Fraction(2, 3) * Fraction(v_entrada)


def energia_eolica_anual(P, horas=8760, factor_capacidad=Fraction(3, 10)):
    """E = P · h · FC."""
    return Fraction(P) * Fraction(horas) * Fraction(factor_capacidad)


# ============================================================
# ENERGÍA HIDROELÉCTRICA
# ============================================================

def potencia_hidro(rho, g, Q, h, eficiencia=None):
    """
    Potencia hidroeléctrica.

        P = ρ · g · Q · h · η

    Args:
        rho (Fraction): Densidad del agua
        g (Fraction): Gravedad
        Q (Fraction): Caudal
        h (Fraction): Altura
        eficiencia (Fraction): Eficiencia

    Returns:
        Fraction: Potencia (W)
    """
    if eficiencia is None:
        eficiencia = EFICIENCIA_HIDRO_9

    return (
        Fraction(rho)
        * Fraction(g)
        * Fraction(Q)
        * Fraction(h)
        * Fraction(eficiencia)
    )


def energia_potencial_agua(m, g, h):
    """E = m·g·h."""
    return Fraction(m) * Fraction(g) * Fraction(h)


# ============================================================
# ENERGÍA MAREMOTRIZ Y GEOTÉRMICA
# ============================================================

def energia_mareomotriz(rho, A, h, g=None):
    """
    Energía mareomotriz.

        E = 0.5 · ρ · A · g · h²

    Args:
        rho (Fraction): Densidad del agua
        A (Fraction): Área del embalse
        h (Fraction): Altura de marea
        g (Fraction): Gravedad

    Returns:
        Fraction: Energía (J)
    """
    if g is None:
        g = G_9

    return (
        Fraction(1, 2)
        * Fraction(rho)
        * Fraction(A)
        * Fraction(g)
        * Fraction(h) ** 2
    )


def energia_geotermica(m, Cp, delta_T):
    """
    Energía geotérmica.

        E = m · Cp · ΔT
    """
    return Fraction(m) * Fraction(Cp) * Fraction(delta_T)


# ============================================================
# ENERGÍA NUCLEAR
# ============================================================

def energia_fision(masa, c=None):
    """
    Energía de fisión.

        E = m · c₉²
    """
    if c is None:
        c = C_9
    return Fraction(masa) * Fraction(c) ** 2


def energia_fusion(masa, c=None):
    """Energía de fusión: E = m·c₉²."""
    if c is None:
        c = C_9
    return Fraction(masa) * Fraction(c) ** 2


def energia_enlace_nuclear(delta_m, c=None):
    """Energía de enlace: E = Δm·c₉²."""
    if c is None:
        c = C_9
    return Fraction(delta_m) * Fraction(c) ** 2


# ============================================================
# ALMACENAMIENTO
# ============================================================

def energia_bateria(capacidad_Ah, voltaje):
    """E = C·V (Wh)."""
    return Fraction(capacidad_Ah) * Fraction(voltaje)


def energia_cinetica_volante(I, omega):
    """E = 0.5·I·ω²."""
    return Fraction(1, 2) * Fraction(I) * Fraction(omega) ** 2


def energia_potencial_gravitatoria(m, g, h):
    """E = m·g·h."""
    return Fraction(m) * Fraction(g) * Fraction(h)


def energia_compresion_aire_cuadrado(V, P1, P2, k=1):
    """
    Cuadrado de la energía de compresión de aire.

    En lugar de E = (P₂·V - P₁·V)/(γ - 1), devuelve E² con exponente entero.

    E² = (ΔP·V)² · φ₉^(2k)

    Args:
        V (Fraction): Volumen
        P1 (Fraction): Presión inicial
        P2 (Fraction): Presión final
        k (int): Exponente entero

    Returns:
        Fraction: E²
    """
    V = Fraction(V)
    P1 = Fraction(P1)
    P2 = Fraction(P2)

    delta_P = P2 - P1
    factor2 = PHI9 ** (2 * int(k))

    return (delta_P * V) ** 2 * factor2


# ============================================================
# CONSUMO Y EFICIENCIA
# ============================================================

def consumo_energetico(P, t):
    """E = P·t."""
    return Fraction(P) * Fraction(t)


def eficiencia_energetica(E_util, E_total):
    """η = E_util / E_total."""
    E_total = Fraction(E_total)
    if E_total == _CERO:
        raise ValueError("E_total no puede ser cero")
    return Fraction(E_util) / E_total


def ahorro_energetico(E_antes, E_despues):
    """Ahorro = (E_antes - E_despues) / E_antes."""
    E_antes = Fraction(E_antes)
    if E_antes == _CERO:
        raise ValueError("E_antes no puede ser cero")
    return (E_antes - Fraction(E_despues)) / E_antes


def huella_carbono(E, factor_emision=None):
    """
    Huella de carbono.

        CO₂ = E · factor
    """
    if factor_emision is None:
        factor_emision = FACTOR_EMISION_9
    return Fraction(E) * Fraction(factor_emision)


def retorno_energetico(E_producida, E_invertida):
    """
    EROI = E_producida / E_invertida.

    Si E_invertida = 0, devuelve None.
    """
    E_invertida = Fraction(E_invertida)
    if E_invertida == _CERO:
        return None
    return Fraction(E_producida) / E_invertida


# ============================================================
# CONSTANTES DE ENERGÍA
# ============================================================

def constantes_energia():
    """
    Diccionario con constantes de energía del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "C_9": {"valor": str(C_9), "descripcion": "Velocidad de la luz"},
        "G_9": {"valor": str(G_9), "descripcion": "Gravedad helicoidal"},
        "FACTOR_EMISION_9": {"valor": str(FACTOR_EMISION_9), "descripcion": "Factor de emisión CO₂"},
        "EFICIENCIA_SOLAR_9": {"valor": str(EFICIENCIA_SOLAR_9), "descripcion": "Eficiencia solar"},
        "CP_9": {"valor": str(CP_9), "descripcion": "Coeficiente de potencia eólico"},
        "EFICIENCIA_HIDRO_9": {"valor": str(EFICIENCIA_HIDRO_9), "descripcion": "Eficiencia hidroeléctrica"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "π helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "C_9", "G_9", "FACTOR_EMISION_9", "EFICIENCIA_SOLAR_9",
    "CP_9", "EFICIENCIA_HIDRO_9",
    # Solar
    "potencia_solar", "energia_solar_diaria",
    "angulo_solar_reticula", "irradiancia_cuadrado",
    # Eólica
    "potencia_eolica", "limite_betz",
    "velocidad_optima", "energia_eolica_anual",
    # Hidroeléctrica
    "potencia_hidro", "energia_potencial_agua",
    # Mareomotriz y geotérmica
    "energia_mareomotriz", "energia_geotermica",
    # Nuclear
    "energia_fision", "energia_fusion", "energia_enlace_nuclear",
    # Almacenamiento
    "energia_bateria", "energia_cinetica_volante",
    "energia_potencial_gravitatoria", "energia_compresion_aire_cuadrado",
    # Consumo
    "consumo_energetico", "eficiencia_energetica",
    "ahorro_energetico", "huella_carbono", "retorno_energetico",
    # Constantes
    "constantes_energia",
]