import wave
import io
import math
from fractions import Fraction

import numpy as np


# ============================================================
# CONSTANTES DEL CANON
# ============================================================

PHI9 = Fraction(16, 9)
PI9_F = Fraction(256, 81)
PI9 = float(PI9_F)
PI_REAL = math.pi
THETA9 = Fraction(324)
U9 = Fraction(36)
F0_F = Fraction(81, 2)
C_S9 = Fraction(342)
D_OIDOS_9 = 9
FS_9 = 486
FS_HARDWARE = 44100
F_MIN_HARDWARE = 20.0
F_MAX_HARDWARE = 20000.0
F_MAX_SEGURA = 11025.0
DECAIMIENTO_ARMONICO = 1.0 / float(PHI9)
ALPHA_FILTRO = 1.0 / float(PHI9)
INDICE_FM = float(PHI9)
DELAY_BASE_MS = 9.0
N_REFLEXIONES = 9
PREDELAY_MS = 81.0


# ============================================================
# MATRIZ CANÓNICA EXACTA
# ============================================================

A_N = [0, 4, 9, 14, 19, 24, 30, 36, 42, 49, 56, 64]
NOTAS = ["MI", "FA", "FA#", "SOL", "SOL#", "LA", "LA#", "SI", "DO", "DO#", "RE", "RE#"]
N_OCTAVAS = 6
N_NOTAS = 12
N_MATRIZ = 72


def _frecuencia_exacta_fraction(n, m):
    return Fraction(9 * (72 + A_N[n]) * (2 ** m), 16)


def _frecuencia_exacta_str(n, m):
    frac = _frecuencia_exacta_fraction(n, m)
    if frac.denominator == 1:
        return str(frac.numerator)
    decimales = 0
    d = frac.denominator
    while d > 1 and d % 2 == 0:
        d //= 2
        decimales += 1
    escala = 10 ** decimales
    valor = frac.numerator * escala // frac.denominator
    entero = valor // escala
    resto = valor % escala
    if resto == 0:
        return str(entero)
    return f"{entero}.{resto:0{decimales}d}"


def _frecuencia_exacta_float(n, m):
    return float(_frecuencia_exacta_fraction(n, m))


def matriz_canonica():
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
# OSCILADORES
# ============================================================

def _pi(usar_pi_real=False):
    return PI_REAL if usar_pi_real else PI9


def osc_seno(freq, duracion, fs=FS_HARDWARE, fase=0.0, usar_pi_real=False):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    return np.sin(2 * _pi(usar_pi_real) * freq * t + fase)


def osc_cuadrada(freq, duracion, fs=FS_HARDWARE, fase=0.0, duty=0.5, usar_pi_real=False):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    f_act = (freq * t + fase / (2 * _pi(usar_pi_real))) % 1.0
    return np.where(f_act < duty, 1.0, -1.0)


def osc_sierra(freq, duracion, fs=FS_HARDWARE, fase=0.0, usar_pi_real=False):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    f_act = (freq * t + fase / (2 * _pi(usar_pi_real))) % 1.0
    return 2.0 * f_act - 1.0


def osc_triangular(freq, duracion, fs=FS_HARDWARE, fase=0.0, usar_pi_real=False):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    f_act = (freq * t + fase / (2 * _pi(usar_pi_real))) % 1.0
    return 2.0 * np.abs(2.0 * f_act - 1.0) - 1.0


def osc_pulso(freq, duracion, fs=FS_HARDWARE, duty=0.25, usar_pi_real=False):
    return osc_cuadrada(freq, duracion, fs, duty=duty, usar_pi_real=usar_pi_real)


def osc_fm(freq, duracion, fs=FS_HARDWARE, ratio=None, indice=None, usar_pi_real=False):
    if ratio is None:
        ratio = float(PHI9)
    if indice is None:
        indice = INDICE_FM
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    p = _pi(usar_pi_real)
    return np.sin(2 * p * freq * t + indice * np.sin(2 * p * freq * ratio * t))


def osc_ruido(duracion, fs=FS_HARDWARE, tipo="blanco"):
    n = int(fs * duracion)
    if tipo == "blanco":
        return np.random.uniform(-1, 1, n)
    blanco = np.random.uniform(-1, 1, n)
    rosa = np.zeros(n)
    for i in range(1, n):
        blanco[i] = 0.99886 * blanco[i] + 0.0555179 * blanco[i - 1]
        rosa[i] = blanco[i] * 3.5
    return np.clip(rosa, -1, 1)


def osc_aditiva(freq, duracion, fs=FS_HARDWARE, n_armonicos=9, usar_pi_real=False):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    p = _pi(usar_pi_real)
    senal = np.zeros(n)
    for k in range(1, n_armonicos + 1):
        amp = DECAIMIENTO_ARMONICO ** (k - 1)
        senal += amp * np.sin(2 * p * freq * k * t)
    mv = np.max(np.abs(senal))
    if mv > 0:
        senal /= mv
    return senal


FORMAS = {
    "seno": osc_seno,
    "cuadrada": osc_cuadrada,
    "sierra": osc_sierra,
    "triangular": osc_triangular,
    "pulso": osc_pulso,
    "fm": osc_fm,
    "ruido_blanco": lambda f, d, fs, **kw: osc_ruido(d, fs, "blanco"),
    "ruido_rosa": lambda f, d, fs, **kw: osc_ruido(d, fs, "rosa"),
    "aditiva": osc_aditiva,
}


def _generar_forma(forma, freq, duracion, fs, usar_pi_real=False):
    fn = FORMAS.get(forma, osc_seno)
    try:
        return fn(freq, duracion, fs, usar_pi_real=usar_pi_real)
    except TypeError:
        return fn(freq, duracion, fs)


# ============================================================
# ENVOLVENTES
# ============================================================

def _aplicar_envelope(muestras, fade_frac=0.05):
    n = len(muestras)
    if n < 10:
        return muestras
    fl = max(1, int(n * fade_frac))
    env = np.ones(n)
    env[:fl] = np.linspace(0, 1, fl)
    env[-fl:] = np.linspace(1, 0, fl)
    return muestras * env


def _aplicar_hann(muestras):
    return muestras * np.hanning(len(muestras))


def adsr(n_muestras, fs=FS_HARDWARE,
         attack_ms=9.0, decay_ms=81.0, sustain=0.5, release_ms=90.0):
    a = int(attack_ms * fs / 1000)
    d = int(decay_ms * fs / 1000)
    r = int(release_ms * fs / 1000)
    s = n_muestras - a - d - r
    if s < 0:
        total = a + d + r
        factor = n_muestras / max(total, 1)
        a = int(a * factor)
        d = int(d * factor)
        r = int(r * factor)
        s = max(0, n_muestras - a - d - r)
    env = np.zeros(n_muestras)
    idx = 0
    if a > 0:
        env[idx:idx + a] = np.linspace(0, 1, a)
        idx += a
    if d > 0:
        env[idx:idx + d] = np.linspace(1, sustain, d)
        idx += d
    if s > 0:
        env[idx:idx + s] = sustain
        idx += s
    if r > 0:
        env[idx:idx + r] = np.linspace(sustain, 0, r)
    return env


# ============================================================
# LFO
# ============================================================

def lfo(freq_lfo, duracion, fs=FS_HARDWARE, forma="seno", fase=0.0):
    n = int(fs * duracion)
    t = np.linspace(0, duracion, n, endpoint=False)
    fase_total = 2 * PI_REAL * freq_lfo * t + fase
    if forma == "seno":
        return np.sin(fase_total)
    elif forma == "triangular":
        return 2 * np.abs(2 * ((freq_lfo * t + fase / (2 * PI_REAL)) % 1.0) - 1) - 1
    elif forma == "cuadrada":
        return np.where(np.sin(fase_total) >= 0, 1.0, -1.0)
    elif forma == "sierra":
        return 2 * ((freq_lfo * t + fase / (2 * PI_REAL)) % 1.0) - 1
    raise ValueError(f"LFO: {forma}")


def aplicar_lfo_am(senal, freq_lfo=0.09, profundidad=0.18, fs=FS_HARDWARE, forma="seno"):
    l = lfo(freq_lfo, len(senal) / fs, fs, forma)
    return senal * (1 - profundidad / 2 + profundidad / 2 * l)


def aplicar_lfo_fm(senal, freq_lfo=0.09, profundidad=0.09, fs=FS_HARDWARE, forma="seno"):
    l = lfo(freq_lfo, len(senal) / fs, fs, forma)
    return senal * (1 + profundidad * l)


def aplicar_lfo_pan(senal_est, freq_lfo=0.09, profundidad=0.5, fs=FS_HARDWARE, forma="seno"):
    n = senal_est.shape[0]
    l = lfo(freq_lfo, n / fs, fs, forma)
    g_l = 1 - profundidad * np.maximum(0, l)
    g_r = 1 - profundidad * np.maximum(0, -l)
    out = senal_est.copy()
    out[:, 0] *= g_l
    out[:, 1] *= g_r
    return out


# ============================================================
# FILTROS
# ============================================================

def filtro_pasa_bajos(senal, alpha=None, cutoff_hz=None, fs=FS_HARDWARE):
    if cutoff_hz is not None:
        dt = 1.0 / fs
        rc = 1.0 / (2 * PI_REAL * cutoff_hz)
        alpha = dt / (rc + dt)
    elif alpha is None:
        alpha = ALPHA_FILTRO
    salida = np.zeros_like(senal)
    salida[0] = senal[0] * alpha
    for i in range(1, len(senal)):
        salida[i] = alpha * senal[i] + (1 - alpha) * salida[i - 1]
    return salida


def filtro_pasa_altos(senal, alpha=None, cutoff_hz=None, fs=FS_HARDWARE):
    return senal - filtro_pasa_bajos(senal, alpha, cutoff_hz, fs)


def filtro_resonante(senal, freq, q=None, fs=FS_HARDWARE):
    if q is None:
        q = float(PHI9)
    w0 = 2 * PI_REAL * freq / fs
    alpha = np.sin(w0) / (2 * q)
    cos_w0 = np.cos(w0)
    b0 = alpha
    b1 = 0
    b2 = -alpha
    a0 = 1 + alpha
    a1 = -2 * cos_w0
    a2 = 1 - alpha
    b0 /= a0
    b1 /= a0
    b2 /= a0
    a1 /= a0
    a2 /= a0
    salida = np.zeros_like(senal)
    x1 = x2 = y1 = y2 = 0.0
    for i in range(len(senal)):
        x0 = senal[i]
        y0 = b0 * x0 + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        salida[i] = y0
        x2, x1 = x1, x0
        y2, y1 = y1, y0
    return salida


# ============================================================
# EFECTOS
# ============================================================

def delay_canonico(senal, delay_ms=90.0, feedback=0.5, mezcla=0.3, fs=FS_HARDWARE):
    n = len(senal)
    d = int(delay_ms * fs / 1000)
    buffer = np.zeros(n + d)
    for i in range(n):
        buffer[i] += senal[i]
        if i + d < len(buffer):
            buffer[i + d] += buffer[i] * feedback
    return (1 - mezcla) * senal + mezcla * buffer[:n]


def delay_binaural(senal_est, delay_l_ms=90.0, delay_r_ms=99.0,
                   feedback=0.5, mezcla=0.3, fs=FS_HARDWARE):
    izq = delay_canonico(senal_est[:, 0], delay_l_ms, feedback, mezcla, fs)
    der = delay_canonico(senal_est[:, 1], delay_r_ms, feedback, mezcla, fs)
    return np.column_stack((izq, der))


def chorus(senal, freq_lfo=0.09, profundidad_ms=9.0, mezcla=0.5, fs=FS_HARDWARE):
    n = len(senal)
    salida = np.zeros(n, dtype=np.float64)
    l = lfo(freq_lfo, n / fs, fs)
    dm = (profundidad_ms * fs / 1000) * (1 + l) / 2
    dm = dm.astype(int)
    for i in range(n):
        if i - dm[i] >= 0:
            salida[i] = senal[i - dm[i]]
    return (1 - mezcla) * senal + mezcla * salida


def flanger(senal, freq_lfo=0.09, profundidad_ms=2.0, mezcla=0.5, fs=FS_HARDWARE):
    n = len(senal)
    salida = np.zeros(n, dtype=np.float64)
    l = lfo(freq_lfo, n / fs, fs)
    dm = (profundidad_ms * fs / 1000) * (1 + l) / 2
    dm = dm.astype(int)
    for i in range(n):
        if i - dm[i] >= 0:
            salida[i] = senal[i - dm[i]]
    return (1 - mezcla) * senal + mezcla * salida


def aplicar_reverb(audio, fs=FS_HARDWARE, mezcla=0.25):
    audio = np.asarray(audio, dtype=np.float64)
    if audio.ndim == 2:
        izq = _reverb_mono(audio[:, 0], fs, 0)
        der = _reverb_mono(audio[:, 1], fs, 1)
        return np.column_stack((
            audio[:, 0] * (1 - mezcla) + izq * mezcla,
            audio[:, 1] * (1 - mezcla) + der * mezcla,
        ))
    rev = _reverb_mono(audio, fs, 0)
    return audio * (1 - mezcla) + rev * mezcla


def _reverb_mono(senal, fs, ancho=0):
    n = len(senal)
    salida = np.zeros(n, dtype=np.float64)
    pre = int(PREDELAY_MS * fs / 1000)
    if pre < n:
        salida[pre:] += senal[:n - pre] * 0.5
    for i in range(N_REFLEXIONES):
        d_ms = DELAY_BASE_MS * (float(PHI9) ** i)
        gan = (1.0 / float(PHI9)) ** i
        offset = (ancho * 9) * (i % 2)
        d = int(d_ms * fs / 1000) + offset + pre
        if d < n:
            salida[d:] += senal[:n - d] * gan
    return salida


# ============================================================
# GENERACIÓN
# ============================================================

def generar_tono(frecuencia, duracion=1.0, sample_rate=None, amplitud=0.5,
                 aplicar_envelope=True, ventana="hann", fase_inicial=0.0,
                 forma="seno", usar_pi_real=False,
                 usar_adsr=False, adsr_kwargs=None, filtro=None,
                 usar_lfo_am=False, usar_lfo_fm=False,
                 lfo_freq=0.09, lfo_profundidad=0.18,
                 usar_delay=False, delay_ms=90.0,
                 delay_feedback=0.5, delay_mezcla=0.3,
                 usar_chorus=False, usar_flanger=False):
    if sample_rate is None:
        sample_rate = FS_HARDWARE

    freq = float(frecuencia)

    muestras = _generar_forma(forma, freq, duracion, sample_rate, usar_pi_real)
    muestras = amplitud * muestras

    if usar_adsr:
        kwargs = adsr_kwargs or {"attack_ms": 9.0, "decay_ms": 81.0,
                                 "sustain": 0.5, "release_ms": 90.0}
        muestras = muestras * adsr(len(muestras), sample_rate, **kwargs)
    elif ventana == "hann" and aplicar_envelope:
        muestras = _aplicar_hann(muestras)
    elif aplicar_envelope:
        muestras = _aplicar_envelope(muestras)

    if filtro == "pasa_bajos":
        muestras = filtro_pasa_bajos(muestras, fs=sample_rate)
    elif filtro == "pasa_altos":
        muestras = filtro_pasa_altos(muestras, fs=sample_rate)
    elif filtro == "resonante":
        muestras = filtro_resonante(muestras, freq, fs=sample_rate)

    if usar_lfo_am:
        muestras = aplicar_lfo_am(muestras, lfo_freq, lfo_profundidad, sample_rate)
    if usar_lfo_fm:
        muestras = aplicar_lfo_fm(muestras, lfo_freq, lfo_profundidad, sample_rate)
    if usar_delay:
        muestras = delay_canonico(muestras, delay_ms, delay_feedback,
                                  delay_mezcla, sample_rate)
    if usar_chorus:
        muestras = chorus(muestras, fs=sample_rate)
    if usar_flanger:
        muestras = flanger(muestras, fs=sample_rate)

    return muestras


def generar_binaural(f_izq, f_der, duracion=1.0, sample_rate=None, amplitud=0.5,
                     forma="seno", usar_pi_real=False,
                     usar_adsr=False, adsr_kwargs=None, filtro=None,
                     usar_lfo_am=False, usar_lfo_fm=False, usar_lfo_pan=False,
                     lfo_freq=0.09, lfo_profundidad=0.18,
                     usar_delay=False, delay_ms=90.0,
                     delay_feedback=0.5, delay_mezcla=0.3,
                     delay_l_ms=None, delay_r_ms=None,
                     usar_chorus=False, usar_flanger=False,
                     usar_reverb=False, reverb_mezcla=0.25):
    if sample_rate is None:
        sample_rate = FS_HARDWARE

    izq = generar_tono(f_izq, duracion, sample_rate, amplitud,
                       forma=forma, usar_pi_real=usar_pi_real,
                       usar_adsr=usar_adsr, adsr_kwargs=adsr_kwargs,
                       filtro=filtro,
                       usar_lfo_am=usar_lfo_am, usar_lfo_fm=usar_lfo_fm,
                       lfo_freq=lfo_freq, lfo_profundidad=lfo_profundidad,
                       usar_chorus=usar_chorus, usar_flanger=usar_flanger)
    der = generar_tono(f_der, duracion, sample_rate, amplitud,
                       forma=forma, usar_pi_real=usar_pi_real,
                       usar_adsr=usar_adsr, adsr_kwargs=adsr_kwargs,
                       filtro=filtro,
                       usar_lfo_am=usar_lfo_am, usar_lfo_fm=usar_lfo_fm,
                       lfo_freq=lfo_freq, lfo_profundidad=lfo_profundidad,
                       usar_chorus=usar_chorus, usar_flanger=usar_flanger)
    est = np.column_stack((izq, der))

    if usar_lfo_pan:
        est = aplicar_lfo_pan(est, lfo_freq, lfo_profundidad, sample_rate)

    if usar_delay:
        d_l = delay_l_ms if delay_l_ms is not None else delay_ms
        d_r = delay_r_ms if delay_r_ms is not None else delay_ms + 9.0
        est = delay_binaural(est, d_l, d_r, delay_feedback, delay_mezcla, sample_rate)

    if usar_reverb:
        est = aplicar_reverb(est, sample_rate, reverb_mezcla)

    return est


def binaural_por_portadora_delta(f_portadora, delta, duracion=1.0,
                                 sample_rate=None, amplitud=0.5, **kwargs):
    f_izq = float(f_portadora)
    f_der = f_izq + float(delta)
    return generar_binaural(f_izq, f_der, duracion, sample_rate, amplitud, **kwargs)


def ritmo_cerebral(nombre, duracion=1.0, sample_rate=None, amplitud=0.5,
                   forma="seno", usar_pi_real=False, f_portadora=None, **kwargs):
    ritmos = {"delta": 40.5, "theta": 81.0, "alfa": 121.5,
              "beta": 162.0, "gamma": 243.0}
    if nombre.lower() not in ritmos:
        raise ValueError(f"Ritmo: {nombre}")
    f_bin = ritmos[nombre.lower()]
    if f_portadora is None:
        f_portadora = 40.5
    f_izq = float(f_portadora)
    f_der = f_izq + f_bin
    return generar_binaural(f_izq, f_der, duracion, sample_rate, amplitud,
                            forma=forma, usar_pi_real=usar_pi_real, **kwargs)


def validar_rango_binaural(f_izq, f_der):
    advertencias = []
    if f_izq < F_MIN_HARDWARE:
        advertencias.append(f"L ({f_izq} Hz) por debajo del rango audible")
    if f_izq > F_MAX_HARDWARE:
        advertencias.append(f"L ({f_izq} Hz) por encima del rango audible")
    if f_der < F_MIN_HARDWARE:
        advertencias.append(f"R ({f_der} Hz) por debajo del rango audible")
    if f_der > F_MAX_HARDWARE:
        advertencias.append(f"R ({f_der} Hz) por encima del rango audible")
    if f_der > F_MAX_SEGURA or f_izq > F_MAX_SEGURA:
        advertencias.append(f"Frecuencia > {F_MAX_SEGURA} Hz (riesgo aliasing)")
    delta = abs(f_der - f_izq)
    ritmo_detectado = None
    for nombre, info in RITMOS_CEREBRALES.items():
        if abs(info["f_bin"] - delta) < 0.5:
            ritmo_detectado = nombre
            break
    return {
        "en_rango_izq": F_MIN_HARDWARE <= f_izq <= F_MAX_HARDWARE,
        "en_rango_der": F_MIN_HARDWARE <= f_der <= F_MAX_HARDWARE,
        "delta": delta,
        "ritmo": ritmo_detectado,
        "advertencias": advertencias,
    }


# ============================================================
# CATÁLOGO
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
# EXPORTACIÓN WAV
# ============================================================

def _float_a_16bits(muestras):
    return np.int16(np.clip(muestras, -1.0, 1.0) * 32767)


def _detectar_canales(muestras):
    if muestras.ndim == 1:
        return muestras, 1
    elif muestras.ndim == 2:
        if muestras.shape[1] == 2:
            return muestras, 2
        elif muestras.shape[0] == 2:
            return muestras.T, 2
        return muestras.flatten(), 1
    return muestras.flatten(), 1


def guardar_wav(ruta, muestras, sample_rate=None):
    if sample_rate is None:
        sample_rate = FS_HARDWARE
    muestras = np.asarray(muestras, dtype=np.float64)
    muestras, canales = _detectar_canales(muestras)
    datos = _float_a_16bits(muestras) if canales == 1 \
        else _float_a_16bits(muestras).flatten()
    with wave.open(ruta, 'w') as wav:
        wav.setnchannels(canales)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(datos.tobytes())


def muestras_a_wav_bytes(muestras, sample_rate=None):
    if sample_rate is None:
        sample_rate = FS_HARDWARE
    muestras = np.asarray(muestras, dtype=np.float64)
    muestras, canales = _detectar_canales(muestras)
    datos = _float_a_16bits(muestras) if canales == 1 \
        else _float_a_16bits(muestras).flatten()
    buffer = io.BytesIO()
    with wave.open(buffer, 'wb') as wav:
        wav.setnchannels(canales)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(datos.tobytes())
    return buffer.getvalue()


__all__ = [
    "PHI9", "PI9", "PI_REAL", "THETA9", "U9", "F0_F", "C_S9",
    "D_OIDOS_9", "FS_9", "FS_HARDWARE",
    "F_MIN_HARDWARE", "F_MAX_HARDWARE", "F_MAX_SEGURA",
    "NOTAS", "N_OCTAVAS", "N_NOTAS", "N_MATRIZ",
    "FORMAS",
    "generar_tono", "generar_binaural", "binaural_por_portadora_delta",
    "ritmo_cerebral", "validar_rango_binaural",
    "RITMOS_CEREBRALES", "ORGANOS_BINAURAL", "ADN_BINAURAL",
    "VITRUVIO_METATRON", "VITRUVIO_FLOR",
    "guardar_wav", "muestras_a_wav_bytes",
    "_frecuencia_exacta_fraction", "_frecuencia_exacta_str",
    "_frecuencia_exacta_float", "matriz_canonica",
]