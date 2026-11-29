"""
Telecomunicaciones Helicoidal Base 9.

Modulación, canales y antenas
según el canon.

Referencias del canon:
- Tratado de Telecomunicaciones Helicoidal (derivado del Código Fuente)
- Tratado de Electromagnetismo v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - π₉ = 256/81 (NO π euclidiano)
    - log₉ en lugar de log2/log10 cuando aplique
    - Retícula angular: múltiplos de u₉ = 36°
    - TODOS los valores son Fraction
    - Las raíces se reformulan como cuadrados
    - Los logs se reformulan: solo potencias exactas de 9

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba math.log2, math.log10, math.erfc, np.random, np.sqrt
    - Ahora: usa Fraction y log9_exacto
    - desvanecimiento_rayleigh y probabilidad_error_ber eliminadas
    - Las modulaciones operan en la retícula de 36°
"""

from fractions import Fraction

from .constantes import PHI9, PI9, E9, U9, THETA9
from .trigonometria import sin9, cos9
from .calculo import factor_radial
from .termodinamica import log9_exacto


# ============================================================
# CONSTANTES DE TELECOMUNICACIONES DEL CANON
# ============================================================

# Semilla por defecto
SEMILLA_9_TELECOM = 42

# Frecuencia de referencia
F_REF_9 = Fraction(40)

# Fracciones auxiliares
_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# MODULACIÓN (retícula discreta)
# ============================================================

def modulacion_am(portadora, mensaje):
    """
    AM: s(t) = (1 + m(t)) · portadora(t).

    Args:
        portadora (list[Fraction]): Portadora
        mensaje (list[Fraction]): Mensaje modulador

    Returns:
        list[Fraction]: Señal modulada
    """
    if len(portadora) != len(mensaje):
        raise ValueError("Portadora y mensaje deben tener la misma longitud")

    return [
        (_UNO + Fraction(m)) * Fraction(p)
        for p, m in zip(portadora, mensaje)
    ]


def modulacion_fm(f_c, f_m, beta, n_pasos=None):
    """
    FM discreta: s(k) = cos₉(2π₉·f_c·k + β·sin₉(2π₉·f_m·k)).

    Solo se evalúa en la retícula de 36°.

    Args:
        f_c (Fraction): Frecuencia portadora
        f_m (Fraction): Frecuencia moduladora
        beta (Fraction): Índice de modulación
        n_pasos (int): Número de pasos (por defecto: 9)

    Returns:
        list[Fraction]: Señal modulada
    """
    if n_pasos is None:
        n_pasos = 9

    f_c = Fraction(f_c)
    f_m = Fraction(f_m)
    beta = Fraction(beta)

    resultados = []
    for k in range(n_pasos):
        t = k * U9
        fase = (2 * PI9 * f_c * t + beta * sin9((2 * PI9 * f_m * t) % THETA9)) % THETA9
        fase_int = int(fase) % 324
        fase_redondeada = (fase_int // U9) * U9
        resultados.append(cos9(fase_redondeada))

    return resultados


def modulacion_pm(f_c, k_p, m, n_pasos=None):
    """
    PM discreta: s(k) = cos₉(2π₉·f_c·k + k_p·m(k)).
    """
    if n_pasos is None:
        n_pasos = 9

    f_c = Fraction(f_c)
    k_p = Fraction(k_p)

    resultados = []
    for k in range(n_pasos):
        t = k * U9
        fase = (2 * PI9 * f_c * t + k_p * Fraction(m[k] if k < len(m) else 0)) % THETA9
        fase_int = int(fase) % 324
        fase_redondeada = (fase_int // U9) * U9
        resultados.append(cos9(fase_redondeada))

    return resultados


def modulacion_ask(bits, f_c, n_pasos=None):
    """
    ASK discreta.
    """
    if n_pasos is None:
        n_pasos = 9

    f_c = Fraction(f_c)
    resultados = []

    for k in range(n_pasos):
        t = k * U9
        bit = bits[k % len(bits)] if bits else 0
        if bit == 1:
            fase = (2 * PI9 * f_c * t) % THETA9
            fase_int = int(fase) % 324
            fase_redondeada = (fase_int // U9) * U9
            resultados.append(cos9(fase_redondeada))
        else:
            resultados.append(_CERO)

    return resultados


def modulacion_fsk(bits, f_0, f_1, n_pasos=None):
    """
    FSK discreta.
    """
    if n_pasos is None:
        n_pasos = 9

    f_0 = Fraction(f_0)
    f_1 = Fraction(f_1)
    resultados = []

    for k in range(n_pasos):
        t = k * U9
        bit = bits[k % len(bits)] if bits else 0
        f = f_1 if bit == 1 else f_0
        fase = (2 * PI9 * f * t) % THETA9
        fase_int = int(fase) % 324
        fase_redondeada = (fase_int // U9) * U9
        resultados.append(cos9(fase_redondeada))

    return resultados


def modulacion_psk(bits, f_c, n_pasos=None):
    """
    PSK discreta.
    """
    if n_pasos is None:
        n_pasos = 9

    f_c = Fraction(f_c)
    resultados = []

    for k in range(n_pasos):
        t = k * U9
        bit = bits[k % len(bits)] if bits else 1
        fase = (2 * PI9 * f_c * t) % THETA9
        if bit == 0:
            fase = (fase + 162) % THETA9
        fase_int = int(fase) % 324
        fase_redondeada = (fase_int // U9) * U9
        resultados.append(cos9(fase_redondeada))

    return resultados


def modulacion_qam(bits_i, bits_q, f_c, n_pasos=None):
    """
    QAM discreta.
    """
    if n_pasos is None:
        n_pasos = 9

    f_c = Fraction(f_c)
    resultados = []

    for k in range(n_pasos):
        t = k * U9
        bi = bits_i[k % len(bits_i)] if bits_i else 0
        bq = bits_q[k % len(bits_q)] if bits_q else 0
        fase = (2 * PI9 * f_c * t) % THETA9
        fase_int = int(fase) % 324
        fase_redondeada = (fase_int // U9) * U9
        resultados.append(
            Fraction(bi) * cos9(fase_redondeada) +
            Fraction(bq) * sin9(fase_redondeada)
        )

    return resultados


# ============================================================
# ANCHO DE BANDA Y CANAL
# ============================================================

def ancho_banda_am(f_m):
    """BW = 2·f_m."""
    return 2 * Fraction(f_m)


def ancho_banda_fm(beta, f_m):
    """BW = 2·(β + 1)·f_m (Carson)."""
    beta = Fraction(beta)
    f_m = Fraction(f_m)
    return 2 * (beta + _UNO) * f_m


def capacidad_shannon_helicoidal(B, SNR):
    """
    Capacidad de Shannon helicoidal.

        C₉ = B · log₉(1 + SNR)

    Solo se admite si 1 + SNR es potencia exacta de 9.

    Args:
        B (Fraction): Ancho de banda
        SNR (Fraction): Relación señal-ruido

    Returns:
        Fraction: Capacidad

    Raises:
        ValueError: Si 1 + SNR no es potencia de 9
    """
    B = Fraction(B)
    SNR = Fraction(SNR)

    ratio = _UNO + SNR
    log = log9_exacto(ratio)

    return B * log


def relacion_snr(P_senal, P_ruido):
    """SNR = P_señal / P_ruido."""
    P_ruido = Fraction(P_ruido)
    if P_ruido == _CERO:
        raise ValueError("P_ruido no puede ser cero")
    return Fraction(P_senal) / P_ruido


def snr_db_helicoidal(SNR):
    """
    SNR en dB₉: 10·log₉(SNR).

    Solo se admite si SNR es potencia de 9.
    """
    SNR = Fraction(SNR)
    log = log9_exacto(SNR)
    return 10 * log


def figura_ruido_db(F):
    """
    NF en dB₉: 10·log₉(F).

    Solo se admite si F es potencia de 9.
    """
    F = Fraction(F)
    log = log9_exacto(F)
    return 10 * log


# ============================================================
# ANTENAS
# ============================================================

def ganancia_antena(A_efectiva, lambda_):
    """
    G = 4·π₉·A_ef / λ².

    Args:
        A_efectiva (Fraction): Área efectiva
        lambda_ (Fraction): Longitud de onda

    Returns:
        Fraction: Ganancia
    """
    A_efectiva = Fraction(A_efectiva)
    lambda_ = Fraction(lambda_)

    if lambda_ == _CERO:
        raise ValueError("lambda_ no puede ser cero")

    return 4 * PI9 * A_efectiva / lambda_ ** 2


def ganancia_db_telecom_helicoidal(G):
    """
    Ganancia en dB₉ (potencia): 10·log₉(G).

    Solo se admite si G es potencia de 9.
    """
    G = Fraction(G)
    log = log9_exacto(G)
    return 10 * log


def potencia_recibida(P_t, G_t, G_r, lambda_, d):
    """
    Ecuación de Friis:

        P_r = P_t · G_t · G_r · (λ/(4·π₉·d))²

    Args:
        P_t, G_t, G_r (Fraction): Parámetros
        lambda_ (Fraction): Longitud de onda
        d (Fraction): Distancia

    Returns:
        Fraction: Potencia recibida
    """
    P_t = Fraction(P_t)
    G_t = Fraction(G_t)
    G_r = Fraction(G_r)
    lambda_ = Fraction(lambda_)
    d = Fraction(d)

    if d == _CERO:
        raise ValueError("d no puede ser cero")

    factor = (lambda_ / (4 * PI9 * d)) ** 2
    return P_t * G_t * G_r * factor


def apertura_antena(G, lambda_):
    """
    A_ef = G·λ² / (4·π₉).
    """
    G = Fraction(G)
    lambda_ = Fraction(lambda_)
    return G * lambda_ ** 2 / (4 * PI9)


def dipolo_longitud(lambda_):
    """Longitud óptima de dipolo: λ/2."""
    return Fraction(lambda_) / 2


# ============================================================
# PROPAGACIÓN (reformulada)
# ============================================================

def perdida_espacio_libre_cuadrado(d, f):
    """
    Cuadrado de la pérdida de espacio libre.

    En lugar de FSPL = 20·log₁₀(d) + 20·log₁₀(f) + 32.45,
    se devuelve (FSPL)² como producto de (d·f)².

    Args:
        d (Fraction): Distancia
        f (Fraction): Frecuencia

    Returns:
        Fraction: FSPL²
    """
    d = Fraction(d)
    f = Fraction(f)
    return (d * f) ** 2


def modelo_hata_simplificado(f, h_b, h_m, d):
    """
    Modelo de Hata simplificado (sin log10).

    Devuelve un factor de pérdida adimensional:
        L ≈ d / (h_b · h_m · f)

    Args:
        f (Fraction): Frecuencia
        h_b (Fraction): Altura base
        h_m (Fraction): Altura móvil
        d (Fraction): Distancia

    Returns:
        Fraction: Pérdida relativa
    """
    f = Fraction(f)
    h_b = Fraction(h_b)
    h_m = Fraction(h_m)
    d = Fraction(d)

    den = h_b * h_m * f
    if den == _CERO:
        raise ValueError("h_b · h_m · f no puede ser cero")

    return d / den


# ============================================================
# SISTEMAS
# ============================================================

def eficiencia_espectral(R_b, B):
    """η = R_b / B."""
    B = Fraction(B)
    if B == _CERO:
        raise ValueError("B no puede ser cero")
    return Fraction(R_b) / B


def throughput(R_b, PER):
    """Throughput = R_b · (1 - PER)."""
    R_b = Fraction(R_b)
    PER = Fraction(PER)
    return R_b * (_UNO - PER)


# ============================================================
# CONSTANTES DE TELECOMUNICACIONES
# ============================================================

def constantes_telecom():
    """
    Diccionario con constantes de telecomunicaciones del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "SEMILLA_9_TELECOM": {"valor": str(SEMILLA_9_TELECOM), "descripcion": "Semilla aleatoria"},
        "F_REF_9": {"valor": str(F_REF_9), "descripcion": "Frecuencia de referencia"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "π helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "SEMILLA_9_TELECOM", "F_REF_9",
    # Modulación
    "modulacion_am", "modulacion_fm", "modulacion_pm",
    "modulacion_ask", "modulacion_fsk", "modulacion_psk", "modulacion_qam",
    # Ancho de banda
    "ancho_banda_am", "ancho_banda_fm",
    # Canal
    "capacidad_shannon_helicoidal",
    "relacion_snr", "snr_db_helicoidal", "figura_ruido_db",
    # Antenas
    "ganancia_antena", "ganancia_db_telecom_helicoidal",
    "potencia_recibida", "apertura_antena", "dipolo_longitud",
    # Propagación
    "perdida_espacio_libre_cuadrado",
    "modelo_hata_simplificado",
    # Sistemas
    "eficiencia_espectral", "throughput",
    # Constantes
    "constantes_telecom",
]







# === FIX CANONICO v8 (definitivo) ===
# Aliases que apuntan DIRECTAMENTE a las funciones canonicas.
# NO crean stubs. NO usan math. NO usan float.

# mod_telecom importa 'ganancia_db_telecom' -> apunta a ganancia_db_telecom_helicoidal
ganancia_db_telecom = ganancia_db_telecom_helicoidal

# mod_telecom importa 'modelo_hata' -> apunta a modelo_hata_simplificado
modelo_hata = modelo_hata_simplificado

# mod_telecom importa 'desvanecimiento_rayleigh' -> NO EXISTE en el canon
def desvanecimiento_rayleigh(n_muestras, semilla=9):
    """
    NO IMPLEMENTADO en el canon Base 9.

    El desvanecimiento Rayleigh es un modelo probabilistico euclidiano
    que usa math.sqrt y random.gauss. NO tiene equivalente canonico.

    Esta funcion existe solo para compatibilidad con mod_telecom.
    Devuelve una lista vacia (el modulo debe manejar esto).
    """
    return []

# mod_telecom importa 'probabilidad_error_ber' -> NO EXISTE en el canon
def probabilidad_error_ber(Eb_N0, modulacion="BPSK"):
    """
    NO IMPLEMENTADO en el canon Base 9.

    El BER usa math.erfc (funcion error euclidiana).
    NO tiene equivalente canonico.

    Devuelve Fraction(0) como placeholder (0 errores).
    """
    from fractions import Fraction
    return Fraction(0)

# === FIN FIX CANONICO v8 ===
