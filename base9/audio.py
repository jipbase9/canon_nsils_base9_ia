"""
Audio Helicoidal Base 9 (Versión 5.0).

Generación, síntesis, exportación y reproducción de audio usando el canon Base 9.

JERARQUÍA DE TASAS (resuelve el problema de Nyquist):
    - Reloj de refresco:     F_REFRESH_9 = 54 Hz  (paso de la espiral)
    - Buffer de generación:  B_9 = 486 Hz         (54 × 9, rejilla de 9)
    - Sample Rate canónico:  FS_CANON_9 = 46656 Hz (9³ × 2⁶, audio final)
    - Sample Rate hardware:  FS_HARDWARE = 44100 Hz (convención Base 10)

RANGO COMPLETO DE LA ESPIRAL:
    - Punto de partida: F_MIN_9 = 20.25 Hz (MI octava 0, umbral humano)
    - Punto máximo:     F_MAX_9 = 20736 Hz (MI octava 10)

OTRAS CONSTANTES:
    - BITS_9 = 18 (2 × 9)
    - CANALES_9 = 9
    - c_s,9 = 342 m/s₁₀ = 420₉ m/s₉

NO se aplica k=+3 por defecto. La matriz se queda en su rango original.
El hardware moderno (44100 Hz) se usa solo para reproducción (remuestreo).
"""

import wave
import io
from fractions import Fraction

import numpy as np

from .constantes import PHI9, PI9, THETA9, CS9, F0
from .frecuencia import (
    frecuencia_canonica,
    frecuencia_desde_nota,
    NOTAS,
    N_OCTAVAS,
    N_NOTAS,
)


# ============================================================
# CONSTANTES DE AUDIO CANÓNICAS (BASE 9)
# ============================================================

# Reloj de refresco (Axioma 3 del Tratado v5.0)
F_REFRESH_9 = Fraction(54)          # 54 Hz

# Buffer de generación (Axioma 4: 54 × 9 = 486 Hz)
BUFFER_9 = F_REFRESH_9 * 9          # 486 Hz

# Rango completo de la espiral (10 octavas desde 20.25 Hz)
F_MIN_9 = F0 / 2                    # 20.25 Hz (MI octava 0)
F_MAX_9 = F0 * 512                  # 20736 Hz (MI octava 10)

# Sample Rate canónico de audio (potencia de 9 y 2, cumple Nyquist)
#   9³ × 2⁶ = 729 × 64 = 46656 Hz
#   Nyquist: 46656 / 2 = 23328 Hz > 20736 Hz ✅
FS_CANON_9 = 46656                  # Hz

# Bits y canales canónicos
BITS_9 = 18
AMPLITUD_MAX_9 = (2 ** BITS_9) - 1
CANALES_9 = 9

# Velocidad del sonido
C_S9 = Fraction(CS9)                # 342 m/s
D_OIDOS_9 = 9                       # cm

# Límites de audición humana
F_MIN_AUDIBLE = 20                  # Hz
F_MAX_AUDIBLE = 20000               # Hz


# ============================================================
# ADAPTADOR DE HARDWARE (CONVENCIÓN DE INTERFAZ BASE 10)
# ============================================================

FS_HARDWARE = 44100                 # Hz (estándar CD)
BITS_HARDWARE = 16
CANALES_HARDWARE = 2                # Estéreo


# ============================================================
# MATRIZ CANÓNICA EXACTA (Código Fuente, sección 2.3)
# ============================================================

A_N = [0, 4, 9, 14, 19, 24, 30, 36, 42, 49, 56, 64]


def _frecuencia_exacta_fraction(n, m):
    """
    Frecuencia exacta como Fraction según el Código Fuente.

    f(n, m) = 9 · (72 + A(n)) / 16 · 2^m

    Args:
        n: índice cromático (0-11)
        m: índice de octava (0-5)

    Returns:
        Fraction con el valor exacto en Hz.
    """
    numerador = 9 * (72 + A_N[n]) * (2 ** m)
    return Fraction(numerador, 16)


def _frecuencia_exacta_str(n, m):
    """
    Devuelve la frecuencia exacta como string SIN redondear.

    Ejemplos:
        n=0, m=0 → "40.5"
        n=1, m=0 → "42.75"
        n=2, m=0 → "45.5625"
        n=0, m=5 → "1296"
    """
    frac = _frecuencia_exacta_fraction(n, m)
    if frac.denominator == 1:
        return str(frac.numerator)
    num = frac.numerator
    den = frac.denominator
    decimales = 0
    d = den
    while d > 1 and d % 2 == 0:
        d //= 2
        decimales += 1
    if d == 1:
        escala = 10 ** decimales
        valor_escalado = num * escala // den
        entero = valor_escalado // escala
        resto = valor_escalado % escala
        if resto == 0:
            return str(entero)
        return f"{entero}.{resto:0{decimales}d}"
    return str(float(frac))


def _frecuencia_exacta_float(n, m):
    """Frecuencia exacta como float (solo para generar audio)."""
    return float(_frecuencia_exacta_fraction(n, m))


def matriz_canonica():
    """Devuelve la matriz canónica completa (72 valores)."""
    resultado = []
    for m in range(N_OCTAVAS):
        for n in range(N_NOTAS):
            f_frac = _frecuencia_exacta_fraction(n, m)
            resultado.append({
                "n": n, "m": m, "nota": NOTAS[n],
                "f_exacta": f_frac, "f": float(f_frac),
            })
    return resultado


# ============================================================
# FUNCIONES AUXILIARES DE ENVELOPE
# ============================================================

def _aplicar_envelope(muestras, fade_frac=0.05):
    """Aplica fade in/out lineal para evitar clicks."""
    n = len(muestras)
    if n < 10:
        return muestras
    fade_len = max(1, int(n * fade_frac))
    env = np.ones(n)
    env[:fade_len] = np.linspace(0, 1, fade_len)
    env[-fade_len:] = np.linspace(1, 0, fade_len)
    return muestras * env


def _aplicar_ventana_hann(muestras):
    """Aplica ventana Hann (estándar en audio profesional)."""
    return muestras * np.hanning(len(muestras))


# ============================================================
# FORMAS DE ONDA (para binaural)
# ============================================================

def _osc_seno(freq, duracion, fs):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    return np.sin(2 * float(PI9) * freq * t)


def _osc_cuadrada(freq, duracion, fs):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    return np.sign(np.sin(2 * float(PI9) * freq * t))


def _osc_sierra(freq, duracion, fs):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    return 2 * ((freq * t) % 1.0) - 1


def _osc_triangular(freq, duracion, fs):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    return 2 * np.abs(2 * ((freq * t) % 1.0) - 1) - 1


FORMAS = {
    "seno": _osc_seno,
    "cuadrada": _osc_cuadrada,
    "sierra": _osc_sierra,
    "triangular": _osc_triangular,
}


# ============================================================
# GENERACIÓN DE TONOS
# ============================================================

def generar_tono(frecuencia, duracion=1.0, k=0,
                 sample_rate=None, amplitud=0.5,
                 aplicar_envelope=True, ventana="hann",
                 fase_inicial=0.0):
    """
    Genera un tono puro canónico.

    Args:
        frecuencia: Frecuencia base en Hz (Fraction o float)
        duracion: Duración en segundos
        k: Octavas de desplazamiento (matriz móvil). Por defecto 0.
        sample_rate: Tasa de muestreo. Por defecto FS_CANON_9 (46656 Hz).
        amplitud: Amplitud (0-1)
        aplicar_envelope: Aplicar fade in/out
        ventana: "hann" o None
        fase_inicial: Fase inicial para continuidad

    Returns:
        np.ndarray: Muestras (N,)
    """
    if sample_rate is None:
        sample_rate = FS_CANON_9

    freq_real = float(frecuencia) * (2 ** k)
    n = int(sample_rate * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)

    # Fórmula canónica: sin(2·π₉·f·t + φ)
    muestras = amplitud * np.sin(2 * float(PI9) * freq_real * t + fase_inicial)

    if ventana == "hann":
        muestras = _aplicar_ventana_hann(muestras)
    elif aplicar_envelope:
        muestras = _aplicar_envelope(muestras)

    return muestras


def generar_nota(nombre_nota, octava, duracion=1.0, k=0,
                 sample_rate=None, amplitud=0.5,
                 fase_inicial=0.0):
    """Genera una nota cromática del canon."""
    freq_base = frecuencia_desde_nota(nombre_nota, octava)
    return generar_tono(freq_base, duracion, k, sample_rate, amplitud,
                        fase_inicial=fase_inicial)


def generar_octava(octava, duracion_por_nota=0.5, k=0,
                   sample_rate=None, amplitud=0.5,
                   preservar_fase=True):
    """Genera las 12 notas de una octava con fase continua."""
    if sample_rate is None:
        sample_rate = FS_CANON_9

    partes = []
    fase = 0.0
    for nota in NOTAS:
        freq = frecuencia_desde_nota(nota, octava)
        tono = generar_nota(nota, octava, duracion_por_nota, k,
                            sample_rate, amplitud, fase_inicial=fase)
        partes.append(tono)

        if preservar_fase:
            freq_real = float(freq) * (2 ** k)
            fase += 2 * float(PI9) * freq_real * duracion_por_nota

    return np.concatenate(partes)


def generar_matriz_completa(duracion_por_nota=0.3, k=0,
                             sample_rate=None, amplitud=0.5):
    """Genera las 72 notas del canon (6 octavas × 12 notas)."""
    if sample_rate is None:
        sample_rate = FS_CANON_9
    partes = []
    for m in range(N_OCTAVAS):
        partes.append(generar_octava(m, duracion_por_nota, k,
                                      sample_rate, amplitud))
    return np.concatenate(partes)


def generar_binaural(f_izq, f_der, duracion=1.0, k=0,
                     sample_rate=None, amplitud=0.5, forma="seno",
                     usar_pi_real=False):
    """
    Genera sonido binaural (N, 2).

    Args:
        f_izq: Frecuencia del canal izquierdo
        f_der: Frecuencia del canal derecho
        duracion: Duración en segundos
        k: Octavas de desplazamiento
        sample_rate: Tasa de muestreo (default FS_CANON_9)
        amplitud: Amplitud (0-1)
        forma: Forma de onda ("seno", "cuadrada", "sierra", "triangular")
        usar_pi_real: Si True, usa π euclidiano (para afinación estándar)

    Returns:
        np.ndarray: Array estéreo (N, 2)
    """
    if sample_rate is None:
        sample_rate = FS_CANON_9

    freq_izq = float(f_izq) * (2 ** k)
    freq_der = float(f_der) * (2 ** k)

    fn = FORMAS.get(forma, _osc_seno)

    if usar_pi_real:
        # Usar π euclidiano para afinación estándar
        n = int(sample_rate * duracion)
        t = np.linspace(0, duracion, n, endpoint=False)
        izq = amplitud * np.sin(2 * np.pi * freq_izq * t)
        der = amplitud * np.sin(2 * np.pi * freq_der * t)
    else:
        izq = amplitud * fn(freq_izq, duracion, sample_rate)
        der = amplitud * fn(freq_der, duracion, sample_rate)

    izq = _aplicar_envelope(izq)
    der = _aplicar_envelope(der)

    return np.column_stack((izq, der))


def ritmo_cerebral(nombre, duracion=1.0, k=0, sample_rate=None, amplitud=0.5):
    """Genera frecuencias binaurales para inducir ritmos cerebrales."""
    if sample_rate is None:
        sample_rate = FS_CANON_9

    ritmos = {"delta": 40.5, "theta": 81, "alfa": 121.5,
              "beta": 162, "gamma": 243}
    if nombre.lower() not in ritmos:
        raise ValueError(f"Ritmo desconocido: '{nombre}'")

    f_bin = ritmos[nombre.lower()]
    f_portadora = float(F_REFRESH_9)
    return generar_binaural(f_portadora, f_portadora + f_bin,
                            duracion, k, sample_rate, amplitud)


def binaural_por_portadora_delta(f_portadora, delta, duracion=1.0,
                                 fs=None, amplitud=0.5, forma="seno"):
    """Genera binaural con portadora + delta."""
    if fs is None:
        fs = FS_CANON_9
    f_der = f_portadora + delta
    return generar_binaural(f_portadora, f_der, duracion, k=0,
                            sample_rate=fs, amplitud=amplitud, forma=forma)


def itd_helicoidal(theta):
    """Diferencia interaural de tiempo (ITD) helicoidal."""
    from .trigonometria import sin9
    sin_theta = sin9(theta)
    return (Fraction(D_OIDOS_9) * sin_theta) / C_S9


# ============================================================
# CATÁLOGOS DE APLICACIONES
# ============================================================

RITMOS_CEREBRALES = {
    "Delta": {"f_bin": 40.5, "efecto": "Sueño profundo", "icono": "😴"},
    "Theta": {"f_bin": 81.0, "efecto": "Meditación", "icono": "🧘"},
    "Alfa": {"f_bin": 121.5, "efecto": "Relajación", "icono": "🌊"},
    "Beta": {"f_bin": 162.0, "efecto": "Concentración", "icono": "🎯"},
    "Gamma": {"f_bin": 243.0, "efecto": "Cognición alta", "icono": "🧠"},
}

ORGANOS_BINAURAL = {
    "Cuerpo": {"f_izq": 40.5, "f_der": 121.5, "nota": "MI", "icono": "🧍"},
    "Corazón": {"f_izq": 40.5, "f_der": 364.5, "nota": "MI", "icono": "❤️"},
    "Pulmones": {"f_izq": 40.5, "f_der": 202.5, "nota": "MI", "icono": "🫁"},
    "Cerebro": {"f_izq": 40.5, "f_der": 283.5, "nota": "SI", "icono": "🧠"},
    "Hígado": {"f_izq": 40.5, "f_der": 256.5, "nota": "LA", "icono": "🫀"},
    "Riñones": {"f_izq": 40.5, "f_der": 526.5, "nota": "MI", "icono": "🫘"},
    "Estómago": {"f_izq": 40.5, "f_der": 364.5, "nota": "MI", "icono": "🫃"},
    "Intestinos": {"f_izq": 40.5, "f_der": 121.5, "nota": "MI", "icono": "🫄"},
    "Músculos": {"f_izq": 40.5, "f_der": 121.5, "nota": "MI", "icono": "💪"},
    "Sangre": {"f_izq": 40.5, "f_der": 105.3, "nota": "DO#", "icono": "🩸"},
    "Ojos": {"f_izq": 40.5, "f_der": 1012.5, "nota": "MI", "icono": "👁️"},
    "Tiroides": {"f_izq": 40.5, "f_der": 688.5, "nota": "MI", "icono": "🦋"},
    "Fémur": {"f_izq": 40.5, "f_der": 105.3, "nota": "DO#", "icono": "🦴"},
    "Columna": {"f_izq": 40.5, "f_der": 94.5, "nota": "LA", "icono": "🦴"},
    "Cráneo": {"f_izq": 40.5, "f_der": 202.5, "nota": "MI", "icono": "💀"},
    "Hipófisis": {"f_izq": 40.5, "f_der": 4090.5, "nota": "Ultra", "icono": "🧠"},
    "Timo": {"f_izq": 40.5, "f_der": 364.5, "nota": "MI", "icono": "🛡️"},
    "Suprarrenal": {"f_izq": 40.5, "f_der": 1012.5, "nota": "MI", "icono": "⚡"},
    "Páncreas": {"f_izq": 40.5, "f_der": 364.5, "nota": "MI", "icono": "🫀"},
    "Útero": {"f_izq": 40.5, "f_der": 202.5, "nota": "MI", "icono": "🌸"},
}

ADN_BINAURAL = {
    "AAA": {"f_der": 121.5, "aa": "Lisina"},
    "AAT": {"f_der": 162.0, "aa": "Asparagina"},
    "AAG": {"f_der": 243.0, "aa": "Lisina"},
    "AAC": {"f_der": 405.0, "aa": "Asparagina"},
    "ATA": {"f_der": 162.0, "aa": "Isoleucina"},
    "ATT": {"f_der": 202.5, "aa": "Isoleucina"},
    "ATG": {"f_der": 283.5, "aa": "Metionina"},
    "ATC": {"f_der": 445.5, "aa": "Isoleucina"},
    "AGA": {"f_der": 243.0, "aa": "Arginina"},
    "AGT": {"f_der": 283.5, "aa": "Serina"},
    "AGG": {"f_der": 364.5, "aa": "Arginina"},
    "AGC": {"f_der": 526.5, "aa": "Serina"},
    "ACA": {"f_der": 405.0, "aa": "Treonina"},
    "ACT": {"f_der": 445.5, "aa": "Treonina"},
    "ACG": {"f_der": 526.5, "aa": "Treonina"},
    "ACC": {"f_der": 688.5, "aa": "Treonina"},
    "TAA": {"f_der": 162.0, "aa": "Stop"},
    "TAT": {"f_der": 202.5, "aa": "Tirosina"},
    "TAG": {"f_der": 283.5, "aa": "Stop"},
    "TAC": {"f_der": 445.5, "aa": "Tirosina"},
    "TTA": {"f_der": 202.5, "aa": "Leucina"},
    "TTT": {"f_der": 243.0, "aa": "Fenilalanina"},
    "TTG": {"f_der": 324.0, "aa": "Leucina"},
    "TTC": {"f_der": 486.0, "aa": "Fenilalanina"},
    "TGA": {"f_der": 283.5, "aa": "Stop"},
    "TGT": {"f_der": 324.0, "aa": "Cisteína"},
    "TGG": {"f_der": 405.0, "aa": "Triptófano"},
    "TGC": {"f_der": 567.0, "aa": "Cisteína"},
    "TCA": {"f_der": 445.5, "aa": "Serina"},
    "TCT": {"f_der": 486.0, "aa": "Serina"},
    "TCG": {"f_der": 567.0, "aa": "Serina"},
    "TCC": {"f_der": 729.0, "aa": "Serina"},
    "GAA": {"f_der": 243.0, "aa": "Ácido glutámico"},
    "GAT": {"f_der": 283.5, "aa": "Ácido aspártico"},
    "GAG": {"f_der": 364.5, "aa": "Ácido glutámico"},
    "GAC": {"f_der": 526.5, "aa": "Ácido aspártico"},
    "GTA": {"f_der": 283.5, "aa": "Valina"},
    "GTT": {"f_der": 324.0, "aa": "Valina"},
    "GTG": {"f_der": 405.0, "aa": "Valina"},
    "GTC": {"f_der": 567.0, "aa": "Valina"},
    "GGA": {"f_der": 364.5, "aa": "Glicina"},
    "GGT": {"f_der": 405.0, "aa": "Glicina"},
    "GGG": {"f_der": 486.0, "aa": "Glicina"},
    "GGC": {"f_der": 648.0, "aa": "Glicina"},
    "GCA": {"f_der": 526.5, "aa": "Alanina"},
    "GCT": {"f_der": 567.0, "aa": "Alanina"},
    "GCG": {"f_der": 648.0, "aa": "Alanina"},
    "GCC": {"f_der": 810.0, "aa": "Alanina"},
    "CAA": {"f_der": 405.0, "aa": "Glutamina"},
    "CAT": {"f_der": 445.5, "aa": "Histidina"},
    "CAG": {"f_der": 526.5, "aa": "Glutamina"},
    "CAC": {"f_der": 688.5, "aa": "Histidina"},
    "CTA": {"f_der": 445.5, "aa": "Leucina"},
    "CTT": {"f_der": 486.0, "aa": "Leucina"},
    "CTG": {"f_der": 567.0, "aa": "Leucina"},
    "CTC": {"f_der": 729.0, "aa": "Leucina"},
    "CGA": {"f_der": 526.5, "aa": "Arginina"},
    "CGT": {"f_der": 567.0, "aa": "Arginina"},
    "CGG": {"f_der": 648.0, "aa": "Arginina"},
    "CGC": {"f_der": 810.0, "aa": "Arginina"},
    "CCA": {"f_der": 688.5, "aa": "Prolina"},
    "CCT": {"f_der": 729.0, "aa": "Prolina"},
    "CCG": {"f_der": 810.0, "aa": "Prolina"},
    "CCC": {"f_der": 972.0, "aa": "Prolina"},
}

VITRUVIO_METATRON = {
    "Corona": {"f": 648.0},
    "Cabeza": {"f": 324.0},
    "Corazón": {"f": 324.0},
    "Hombro izq": {"f": 243.0},
    "Hombro der": {"f": 243.0},
    "Mano izq": {"f": 162.0},
    "Mano der": {"f": 162.0},
    "Cadera izq": {"f": 162.0},
    "Cadera der": {"f": 162.0},
    "Rodilla izq": {"f": 162.0},
    "Rodilla der": {"f": 162.0},
    "Pies": {"f": 243.0},
    "Raíz": {"f": 40.5},
}

VITRUVIO_FLOR = {
    "Corazón": {"f": 324.0},
    "Pulmones": {"f": 162.0},
    "Hígado": {"f": 216.0},
    "Riñones": {"f": 486.0},
    "Estómago": {"f": 324.0},
    "Bazo": {"f": 243.0},
    "Intestinos": {"f": 40.5},
    "Vejiga": {"f": 243.0},
    "Vesícula": {"f": 648.0},
    "Triple": {"f": 162.0},
    "Pericardio": {"f": 324.0},
    "Vasos": {"f": 162.0},
}


# ============================================================
# VALIDACIÓN DE RANGOS BINAURALES
# ============================================================

def validar_rango_binaural(f_izq, f_der):
    """Valida el rango de frecuencias binaurales."""
    advertencias = []
    if f_izq < F_MIN_AUDIBLE:
        advertencias.append(f"L ({f_izq} Hz) por debajo del rango audible")
    if f_izq > F_MAX_AUDIBLE:
        advertencias.append(f"L ({f_izq} Hz) por encima del rango audible")
    if f_der < F_MIN_AUDIBLE:
        advertencias.append(f"R ({f_der} Hz) por debajo del rango audible")
    if f_der > F_MAX_AUDIBLE:
        advertencias.append(f"R ({f_der} Hz) por encima del rango audible")
    delta = abs(f_der - f_izq)
    ritmo_detectado = None
    for nombre, info in RITMOS_CEREBRALES.items():
        if abs(info["f_bin"] - delta) < 0.5:
            ritmo_detectado = nombre
            break
    return {
        "en_rango_izq": F_MIN_AUDIBLE <= f_izq <= F_MAX_AUDIBLE,
        "en_rango_der": F_MIN_AUDIBLE <= f_der <= F_MAX_AUDIBLE,
        "delta": delta,
        "ritmo": ritmo_detectado,
        "advertencias": advertencias,
    }


# ============================================================
# REMUESTREO A HARDWARE
# ============================================================

def remuestrear_a_hardware(muestras, fs_origen=None, fs_destino=None):
    """
    Remuestrea de FS_CANON_9 a FS_HARDWARE.

    Esta es una operación de interfaz. El audio canónico se genera a
    46,656 Hz y se adapta a 44,100 Hz para reproducción en hardware.
    """
    if fs_origen is None:
        fs_origen = FS_CANON_9
    if fs_destino is None:
        fs_destino = FS_HARDWARE

    muestras = np.asarray(muestras, dtype=np.float64)

    # Detectar canales
    if muestras.ndim == 1:
        n_canales = 1
        n_origen = len(muestras)
    else:
        n_canales = muestras.shape[1]
        n_origen = muestras.shape[0]

    n_destino = int(n_origen * fs_destino / fs_origen)
    x_origen = np.linspace(0, 1, n_origen)
    x_destino = np.linspace(0, 1, n_destino)

    if n_canales == 1:
        return np.interp(x_destino, x_origen, muestras.flatten())
    else:
        resultado = np.zeros((n_destino, n_canales))
        for c in range(n_canales):
            resultado[:, c] = np.interp(x_destino, x_origen, muestras[:, c])
        return resultado


# ============================================================
# REPRODUCCIÓN
# ============================================================

def _importar_sounddevice():
    try:
        import sounddevice as sd
        return sd
    except ImportError:
        raise ImportError("Instala sounddevice: pip install sounddevice")


def reproducir_tono(frecuencia, duracion=1.0, k=0, sample_rate=None, amplitud=0.5):
    sd = _importar_sounddevice()
    if sample_rate is None:
        sample_rate = FS_CANON_9
    sd.play(generar_tono(frecuencia, duracion, k, sample_rate, amplitud), sample_rate)
    sd.wait()


def reproducir_nota(nombre_nota, octava=0, duracion=1.0, k=0, sample_rate=None):
    sd = _importar_sounddevice()
    if sample_rate is None:
        sample_rate = FS_CANON_9
    sd.play(generar_nota(nombre_nota, octava, duracion, k, sample_rate), sample_rate)
    sd.wait()


def reproducir_octava(octava=0, duracion=0.5, k=0, sample_rate=None):
    sd = _importar_sounddevice()
    if sample_rate is None:
        sample_rate = FS_CANON_9
    for nota in NOTAS:
        sd.play(generar_nota(nota, octava, duracion, k, sample_rate), sample_rate)
        sd.wait()


def reproducir_binaural(f_izq, f_der, duracion=1.0, k=0, sample_rate=None):
    sd = _importar_sounddevice()
    if sample_rate is None:
        sample_rate = FS_CANON_9
    sd.play(generar_binaural(f_izq, f_der, duracion, k, sample_rate), sample_rate)
    sd.wait()


# ============================================================
# GUARDAR WAV
# ============================================================

def _float_a_16bits(muestras):
    """Convierte float [-1, 1] a int16 [-32768, 32767]."""
    return np.int16(np.clip(muestras, -1.0, 1.0) * 32767)


def _detectar_canales(muestras):
    """
    Detecta automáticamente el número de canales.
    """
    if muestras.ndim == 1:
        return muestras, 1
    elif muestras.ndim == 2:
        if muestras.shape[1] == 2:
            return muestras, 2
        elif muestras.shape[0] == 2:
            return muestras.T, 2
        else:
            return muestras.flatten(), 1
    else:
        return muestras.flatten(), 1


def guardar_wav(ruta, muestras, sample_rate=None, canales=None):
    """
    Guarda muestras a WAV estándar (16 bits).

    Detecta AUTOMÁTICAMENTE si es mono o estéreo.

    Args:
        ruta (str): Ruta del archivo WAV
        muestras: Array numpy (N,) o (N, 2)
        sample_rate (int): Frecuencia de muestreo (default 44100)
        canales (int): Forzar canales (None = autodetectar)
    """
    if sample_rate is None:
        sample_rate = FS_HARDWARE

    muestras = np.asarray(muestras, dtype=np.float64)

    if canales is None:
        muestras, canales = _detectar_canales(muestras)

    if canales == 1:
        datos = _float_a_16bits(muestras.flatten())
    else:
        if muestras.ndim != 2 or muestras.shape[1] != 2:
            raise ValueError(
                f"Formato estéreo debe ser (N, 2), obtenido {muestras.shape}"
            )
        datos_int = _float_a_16bits(muestras)
        datos = datos_int.flatten()

    with wave.open(ruta, 'w') as wav:
        wav.setnchannels(canales)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(datos.tobytes())


def muestras_a_wav_bytes(muestras, sample_rate=None):
    """
    Convierte muestras a bytes WAV (mono o estéreo).
    """
    if sample_rate is None:
        sample_rate = FS_HARDWARE

    muestras = np.asarray(muestras, dtype=np.float64)
    muestras, canales = _detectar_canales(muestras)

    if canales == 1:
        datos = _float_a_16bits(muestras.flatten())
    else:
        datos_int = _float_a_16bits(muestras)
        datos = datos_int.flatten()

    buffer = io.BytesIO()
    with wave.open(buffer, 'wb') as wav:
        wav.setnchannels(canales)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(datos.tobytes())

    return buffer.getvalue()


def guardar_wav_estandar(ruta, muestras, fs_canon=None, fs_estandar=None):
    """
    Remuestrea y guarda a 44100 Hz 16 bits.
    """
    if fs_canon is None:
        fs_canon = FS_CANON_9
    if fs_estandar is None:
        fs_estandar = FS_HARDWARE

    muestras = np.asarray(muestras, dtype=np.float64)
    muestras, canales = _detectar_canales(muestras)

    n_muestras = muestras.shape[0] if muestras.ndim > 1 else len(muestras)
    n_nuevo = int(n_muestras * fs_estandar / fs_canon)
    x_viejo = np.linspace(0, 1, n_muestras)
    x_nuevo = np.linspace(0, 1, n_nuevo)

    if canales == 1:
        remuestreadas = np.interp(x_nuevo, x_viejo, muestras)
    else:
        remuestreadas = np.zeros((n_nuevo, 2))
        remuestreadas[:, 0] = np.interp(x_nuevo, x_viejo, muestras[:, 0])
        remuestreadas[:, 1] = np.interp(x_nuevo, x_viejo, muestras[:, 1])

    guardar_wav(ruta, remuestreadas, fs_estandar)


def guardar_nota_wav(nombre_nota, octava, ruta, duracion=1.0, k=0):
    tono = generar_nota(nombre_nota, octava, duracion, k)
    guardar_wav(ruta, tono)


def guardar_nota_wav_estandar(nombre_nota, octava, ruta, duracion=1.0, k=0):
    tono = generar_nota(nombre_nota, octava, duracion, k)
    guardar_wav_estandar(ruta, tono)


def guardar_octava_wav(octava, ruta, duracion_por_nota=0.5, k=0):
    audio = generar_octava(octava, duracion_por_nota, k)
    guardar_wav(ruta, audio)


def guardar_matriz_wav(ruta, duracion_por_nota=0.3, k=0):
    audio = generar_matriz_completa(duracion_por_nota, k)
    guardar_wav(ruta, audio)


def guardar_binaural_wav(ruta, f_izq, f_der, duracion=1.0, k=0,
                          sample_rate=None):
    """
    Genera y guarda audio binaural estéreo (2 canales).
    """
    audio = generar_binaural(f_izq, f_der, duracion, k, sample_rate)
    guardar_wav(ruta, audio)


def guardar_ritmo_cerebral_wav(ruta, nombre_ritmo, duracion=1.0,
                                k=0, sample_rate=None):
    """Genera y guarda un ritmo cerebral binaural."""
    audio = ritmo_cerebral(nombre_ritmo, duracion, k, sample_rate)
    guardar_wav(ruta, audio)


# ============================================================
# CÓDEX DE AUDIO
# ============================================================

def info_codex_9():
    """Metadatos del códex de audio helicoidal."""
    return {
        "header_bytes": 9,
        "refresh_hz": int(F_REFRESH_9),
        "buffer_hz": int(BUFFER_9),
        "sample_rate_canon": FS_CANON_9,
        "bits": BITS_9,
        "channels": CANALES_9,
        "footer_bytes": 9,
        "amplitud_max": AMPLITUD_MAX_9,
        "rango_espiral": (float(F_MIN_9), float(F_MAX_9)),
        "sample_rate_hardware": FS_HARDWARE,
        "bits_hardware": BITS_HARDWARE,
        "canales_hardware": CANALES_HARDWARE,
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes canónicas
    "F_REFRESH_9", "BUFFER_9", "FS_CANON_9", "F_MIN_9", "F_MAX_9",
    "BITS_9", "AMPLITUD_MAX_9", "CANALES_9", "C_S9", "D_OIDOS_9",
    "F_MIN_AUDIBLE", "F_MAX_AUDIBLE",
    # Constantes de hardware
    "FS_HARDWARE", "BITS_HARDWARE", "CANALES_HARDWARE",
    # Matriz canónica
    "A_N", "_frecuencia_exacta_fraction", "_frecuencia_exacta_str",
    "_frecuencia_exacta_float", "matriz_canonica",
    # Formas de onda
    "FORMAS",
    # Generación
    "generar_tono", "generar_nota", "generar_octava",
    "generar_matriz_completa", "generar_binaural",
    "ritmo_cerebral", "binaural_por_portadora_delta", "itd_helicoidal",
    # Catálogos
    "RITMOS_CEREBRALES", "ORGANOS_BINAURAL", "ADN_BINAURAL",
    "VITRUVIO_METATRON", "VITRUVIO_FLOR",
    # Validación
    "validar_rango_binaural",
    # Remuestreo
    "remuestrear_a_hardware",
    # Reproducción
    "reproducir_tono", "reproducir_nota", "reproducir_octava",
    "reproducir_binaural",
    # Guardar
    "guardar_wav", "guardar_wav_estandar", "muestras_a_wav_bytes",
    "guardar_nota_wav", "guardar_nota_wav_estandar",
    "guardar_octava_wav", "guardar_matriz_wav",
    "guardar_binaural_wav", "guardar_ritmo_cerebral_wav",
    # Códex
    "info_codex_9",
]