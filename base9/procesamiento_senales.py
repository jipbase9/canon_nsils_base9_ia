"""
Procesamiento de Señales Helicoidal Base 9.

FFT, filtros, convolución y ventanas.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con procesamiento numerico de senales.
    Requiere numpy para FFT (np.fft.fft, ifft, rfft), filtros FIR
    (np.convolve, np.sinc, np.hamming) y operaciones sobre arrays.

    El canon interno (constantes PI9, PHI9) sigue siendo del sistema
    Base 9. Solo las OPERACIONES NUMERICAS usan numpy para interactuar
    con el dominio del procesamiento de senales.

    Misma logica que machine_learning.py, computacion_cuantica.py,
    ecuaciones_parciales.py, optimizacion.py.

REGLA FUNDAMENTAL:
    - pi_9 = 256/81 (NO pi euclidiano)
    - phi_9 = 16/9
    - 2*pi_9 = 2 * 256/81
"""

import numpy as np  # EXCEPCION CANON: dependencia externa para senales

from .constantes import PHI9, PI9


# ============================================================
# TRANSFORMADA DE FOURIER
# ============================================================

def dft_helicoidal(x):
    """
    Transformada Discreta de Fourier helicoidal.

        X[k] = Sum x[n] * exp(-i * 2*pi_9 * k * n / N)

    Usa 2*pi_9 = 2 * 256/81 en lugar de 2*pi euclidiano.
    """
    N = len(x)
    X = np.zeros(N, dtype=complex)  # EXCEPCION CANON
    for k in range(N):
        for n in range(N):
            angulo = -2 * float(PI9) * k * n / N  # EXCEPCION CANON: float
            X[k] += x[n] * np.exp(1j * angulo)  # EXCEPCION CANON: np.exp
    return X


def fft_helicoidal(x):
    """
    FFT helicoidal (usa numpy internamente).
    Incluye factor phi_9^(1/324).
    """
    factor = float(PHI9) ** (1 / 324)  # EXCEPCION CANON: float
    return np.fft.fft(x) * factor  # EXCEPCION CANON: np.fft


def ifft_helicoidal(X):
    """Inversa de la FFT helicoidal."""
    factor = float(PHI9) ** (-1 / 324)  # EXCEPCION CANON: float
    return np.fft.ifft(X) * factor  # EXCEPCION CANON: np.fft


def espectro_potencia(x):
    """Espectro de potencia: |X[k]|^2."""
    X = fft_helicoidal(x)
    return np.abs(X) ** 2  # EXCEPCION CANON


# ============================================================
# FILTROS
# ============================================================

def filtro_pasa_bajos(senal, fs, fc):
    """
    Filtro pasa bajos (FIR simple).
    fs: frecuencia de muestreo
    fc: frecuencia de corte
    """
    N = 51
    n = np.arange(N) - (N - 1) / 2  # EXCEPCION CANON
    h = np.sinc(2 * fc / fs * n) * np.hamming(N)  # EXCEPCION CANON
    h /= np.sum(h)  # EXCEPCION CANON
    return np.convolve(senal, h, mode='same')  # EXCEPCION CANON


def filtro_pasa_altos(senal, fs, fc):
    """Filtro pasa altos."""
    return senal - filtro_pasa_bajos(senal, fs, fc)


def filtro_pasa_banda(senal, fs, f_low, f_high):
    """Filtro pasa banda."""
    return filtro_pasa_bajos(senal, fs, f_high) - filtro_pasa_bajos(senal, fs, f_low)


# ============================================================
# CONVOLUCION Y CORRELACION
# ============================================================

def convolucion_helicoidal(x, h):
    """Convolucion helicoidal con factor phi_9."""
    factor = float(PHI9) ** (1 / 324)  # EXCEPCION CANON: float
    return np.convolve(x, h, mode='same') * factor  # EXCEPCION CANON


def correlacion_cruzada(x, y):
    """Correlacion cruzada entre dos senales."""
    return np.correlate(x, y, mode='full')  # EXCEPCION CANON


def autocorrelacion(x):
    """Autocorrelacion de una senal."""
    return np.correlate(x, x, mode='full')  # EXCEPCION CANON


# ============================================================
# VENTANAS
# ============================================================

def ventana_hamming(N):
    """Ventana de Hamming."""
    return np.hamming(N)  # EXCEPCION CANON


def ventana_hann(N):
    """Ventana de Hann."""
    return np.hanning(N)  # EXCEPCION CANON


def ventana_blackman(N):
    """Ventana de Blackman."""
    return np.blackman(N)  # EXCEPCION CANON


def ventana_helicoidal(N):
    """
    Ventana helicoidal personalizada.

    Usa 2*pi_9 = 2 * 256/81 en lugar de 2*pi euclidiano.
    """
    n = np.arange(N)  # EXCEPCION CANON
    factor = float(PHI9) ** (n / 324)  # EXCEPCION CANON: float
    return 0.5 * (1 - np.cos(2 * float(PI9) * n / (N - 1))) * factor  # EXCEPCION CANON


# ============================================================
# ESPECTROGRAMA
# ============================================================

def espectrograma(senal, fs, ventana=256, salto=128):
    """
    Calcula el espectrograma de una senal.
    Devuelve (frecuencias, tiempos, espectro).
    """
    n_ventanas = (len(senal) - ventana) // salto + 1
    espectro = np.zeros((ventana // 2 + 1, n_ventanas))  # EXCEPCION CANON
    ventana_h = ventana_hamming(ventana)

    for i in range(n_ventanas):
        inicio = i * salto
        segmento = senal[inicio:inicio + ventana] * ventana_h
        espectro[:, i] = np.abs(np.fft.rfft(segmento))  # EXCEPCION CANON

    frecuencias = np.fft.rfftfreq(ventana, 1 / fs)  # EXCEPCION CANON
    tiempos = np.arange(n_ventanas) * salto / fs  # EXCEPCION CANON
    return frecuencias, tiempos, espectro


# ============================================================
# TRANSFORMADA WAVELET (Haar)
# ============================================================

def wavelet_haar(senal):
    """Transformada wavelet de Haar (un nivel)."""
    N = len(senal) // 2
    aproximacion = np.zeros(N)  # EXCEPCION CANON
    detalle = np.zeros(N)  # EXCEPCION CANON
    for i in range(N):
        aproximacion[i] = (senal[2*i] + senal[2*i+1]) / np.sqrt(2)  # EXCEPCION CANON
        detalle[i] = (senal[2*i] - senal[2*i+1]) / np.sqrt(2)  # EXCEPCION CANON
    return aproximacion, detalle


# ============================================================
# ANALISIS ESPECTRAL
# ============================================================

def frecuencia_dominante(senal, fs):
    """Frecuencia dominante de una senal."""
    X = np.abs(fft_helicoidal(senal))  # EXCEPCION CANON
    freqs = np.fft.fftfreq(len(senal), 1 / fs)  # EXCEPCION CANON
    idx = np.argmax(X[:len(X) // 2])  # EXCEPCION CANON
    return abs(freqs[idx])


def snr(senal, ruido):
    """Relacion senal-ruido en dB."""
    pot_senal = np.mean(senal ** 2)  # EXCEPCION CANON
    pot_ruido = np.mean(ruido ** 2)  # EXCEPCION CANON
    return 10 * np.log10(pot_senal / pot_ruido)  # EXCEPCION CANON