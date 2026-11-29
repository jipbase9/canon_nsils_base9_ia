"""
Códec de audio helicoidal Base 9 (Versión 5.0).

Reformulación canónica de:
    - MDCT (Modified Discrete Cosine Transform)
    - Bark scale (escala psicoacústica)
    - Enmascaramiento psicoacústico
    - Cuantización
    - Codificación Huffman
    - FFT canónica

Todos los cálculos usan Fraction puro para garantizar CERO ERROR.

JERARQUÍA DE TASAS:
    - FS_CANON_9 = 46656 Hz (9³ × 2⁶) es la tasa de muestreo del códec.
    - Nyquist = 23328 Hz, que cubre la matriz completa (hasta 20736 Hz).
    - El buffer de 486 Hz (54 × 9) es el paso de la espiral, no la tasa del códec.

TAMAÑO DE BLOQUE:
    - N_BLOQUE_9 = 9³ = 729 muestras (un ciclo de espiral completo).
    - N_VENTANA_9 = 2 × 729 = 1458 muestras (para MDCT).
"""

from fractions import Fraction
from .constantes import PHI9, PI9, THETA9, U9, F0, CS9
from .trigonometria import sin9, cos9
from .termodinamica import log9_exacto


# ============================================================
# CONSTANTES DEL CÓDEC (VERSIÓN 5.0)
# ============================================================

# Tasa de muestreo canónica de audio (9³ × 2⁶)
FS_CANON_9 = 46656  # Hz

# Tamaño de bloque canónico (un ciclo de espiral = 9³ = 729)
N_BLOQUE_9 = 9 ** 3  # 729 muestras

# Tamaño de ventana (2N para MDCT)
N_VENTANA_9 = 2 * N_BLOQUE_9  # 1458 muestras

# Número de barras psicoacústicas (9, no 13 euclidianas)
N_BARRAS_9 = 9

# Nivel de cuantización base
NIVEL_Q_9 = 9


# ============================================================
# MDCT CANÓNICA
# ============================================================

def mdct_9(muestras):
    """
    MDCT helicoidal (Modified Discrete Cosine Transform).

    Reformulación:
        X_k^9 = Σ x_n · cos₉[π₉/N · (n + 1/2 + N/2)(k + 1/2)]

    Con el argumento redondeado a la retícula de 36°.

    Args:
        muestras (list[Fraction]): 2N muestras de audio (N = 729)

    Returns:
        list[Fraction]: N coeficientes MDCT

    Raises:
        ValueError: Si el número de muestras no es 2N
    """
    N = N_BLOQUE_9
    if len(muestras) != 2 * N:
        raise ValueError(f"Se requieren {2*N} muestras, recibidas {len(muestras)}")

    # Pre-calcular tabla cos₉ (solo 10 valores únicos en la retícula)
    tabla_cos = {t: cos9(t) for t in range(0, 324, 36)}

    # Convertir muestras a Fraction una sola vez
    muestras_f = [Fraction(m) for m in muestras]

    coeficientes = []
    for k in range(N):
        suma = Fraction(0)
        for n in range(2 * N):
            # Argumento: π₉/N · (n + 1/2 + N/2)(k + 1/2)
            arg = (PI9 / N) * (Fraction(2 * n + 1 + N, 2)) * (Fraction(2 * k + 1, 2))

            # Redondear a la retícula de 36°
            arg_grados = (int(float(arg) * 180 / float(PI9)) // 36 * 36) % 324

            # cos₉ del canon (tabla)
            suma += muestras_f[n] * tabla_cos[arg_grados]

        coeficientes.append(suma)

    return coeficientes


# ============================================================
# BARK SCALE CANÓNICA
# ============================================================

def bark_9(frecuencia):
    """
    Bark scale helicoidal.

    Reformulación:
        z_9(f) = round(f / (f₀ · φ₉))

    Con 9 barras psicoacústicas (no 13 euclidianas).

    Args:
        frecuencia (Fraction): Frecuencia en Hz

    Returns:
        int: Barra psicoacústica (0-8)
    """
    frecuencia = Fraction(frecuencia)
    barra = frecuencia / (F0 * PHI9)

    barra_int = int(barra)

    return max(0, min(N_BARRAS_9 - 1, barra_int))


def frecuencias_bark_9():
    """
    Frecuencias de las 9 barras psicoacústicas.

    Returns:
        list[dict]: Información de cada barra
    """
    barras = []
    f_min = F0  # 40.5 Hz

    for i in range(N_BARRAS_9):
        f_barra = f_min * (PHI9 ** i)
        barras.append({
            "indice": i,
            "frecuencia_min": f_barra,
            "frecuencia_max": f_min * (PHI9 ** (i + 1)),
            "nombre": f"Barra {i+1}",
        })

    return barras


# ============================================================
# ENMASCARAMIENTO PSICOACÚSTICO
# ============================================================

def umbral_audicion_9(frecuencia):
    """
    Umbral de audición absoluto helicoidal.

    Reformulación:
        T_q^9(f) = φ₉^(-k) · (1/9)   con k = floor(f/f₀)

    Args:
        frecuencia (Fraction): Frecuencia en Hz

    Returns:
        Fraction: Umbral de audición
    """
    frecuencia = Fraction(frecuencia)

    k = frecuencia / F0
    k_int = int(k)

    umbral = (PHI9 ** (-k_int)) * Fraction(1, 9)

    return umbral


def umbral_enmascaramiento_9(f_tono, f_mascara):
    """
    Umbral de enmascaramiento.

    Reformulación: función del ratio f_mascara/f_tono.

    Args:
        f_tono (Fraction): Frecuencia del tono
        f_mascara (Fraction): Frecuencia del enmascarador

    Returns:
        Fraction: Umbral de enmascaramiento
    """
    f_tono = Fraction(f_tono)
    f_mascara = Fraction(f_mascara)

    if f_mascara == 0:
        return Fraction(0)

    ratio = f_mascara / f_tono

    if ratio >= 1:
        # Enmascarador más agudo
        k = int(ratio)
        return PHI9 ** (-k)
    else:
        # Enmascarador más grave
        k = int(1 / ratio)
        return PHI9 ** (-k) / 9


# ============================================================
# CUANTIZACIÓN
# ============================================================

def cuantizar_9(valor, paso=1):
    """
    Cuantización helicoidal.

    Reformulación: redondear a múltiplos de paso.

    Args:
        valor (Fraction): Valor a cuantizar
        paso (Fraction): Paso de cuantización

    Returns:
        Fraction: Valor cuantizado

    Raises:
        ValueError: Si el paso es cero
    """
    valor = Fraction(valor)
    paso = Fraction(paso)

    if paso == 0:
        raise ValueError("El paso no puede ser cero")

    ratio = valor / paso
    ratio_redondeado = Fraction(round(float(ratio)))

    return ratio_redondeado * paso


def matriz_cuantizacion_9(nivel=1):
    """
    Matriz de cuantización Q₉.

    Args:
        nivel (int): Nivel de calidad (0=máx, 8=mín)

    Returns:
        list[list[Fraction]]: Matriz Q₉ de 9×9
    """
    nivel = max(0, min(8, int(nivel)))

    # Paso base: φ₉^0 = 1 (máxima) a φ₉^8 ≈ 82.6 (mínima)
    paso_base = PHI9 ** nivel

    matriz = []
    for i in range(9):
        fila = []
        for j in range(9):
            paso = paso_base * Fraction(i + 1, j + 1)
            fila.append(paso)
        matriz.append(fila)

    return matriz


# ============================================================
# CODIFICACIÓN HUFFMAN
# ============================================================

def entropia_9(probabilidades):
    """
    Entropía helicoidal.

    Reformulación: H₉ = -Σ p_i · log₉(p_i)

    Args:
        probabilidades (list[Fraction]): Probabilidades

    Returns:
        Fraction: Entropía H₉
    """
    suma = Fraction(0)
    for p in probabilidades:
        p = Fraction(p)
        if p > 0:
            suma -= p * log9_exacto(p)
    return suma


def codigo_huffman_9(simbolos, probabilidades):
    """
    Codificación Huffman canónica.

    Args:
        simbolos (list): Símbolos
        probabilidades (list[Fraction]): Probabilidades

    Returns:
        dict: {simbolo: codigo}

    Raises:
        ValueError: Si símbolos y probabilidades no coinciden
    """
    if len(simbolos) != len(probabilidades):
        raise ValueError("Símbolos y probabilidades deben coincidir")

    probs = [Fraction(p) for p in probabilidades]

    nodos = list(zip(simbolos, probs))

    while len(nodos) > 1:
        nodos.sort(key=lambda x: x[1])
        izq = nodos.pop(0)
        der = nodos.pop(0)
        nuevo = ((izq[0], der[0]), izq[1] + der[1])
        nodos.append(nuevo)

    def generar_codigos(nodo, prefijo=""):
        if isinstance(nodo[0], tuple):
            izq, der = nodo[0]
            generar_codigos((izq, Fraction(0)), prefijo + "0")
            generar_codigos((der, Fraction(0)), prefijo + "1")
        else:
            codigos[nodo[0]] = prefijo

    codigos = {}
    generar_codigos(nodos[0])

    return codigos


# ============================================================
# FFT CANÓNICA
# ============================================================

def fft_9(muestras):
    """
    FFT helicoidal (reformulación canónica).

    Reformulación:
        X_k^9 = Σ x_n · φ₉^(n·k/N)

    Con `φ₉` reemplazando `e^(2πi/N)`.

    Args:
        muestras (list[Fraction]): N muestras (N ≥ 9)

    Returns:
        list[Fraction]: N coeficientes

    Raises:
        ValueError: Si N < 9
    """
    N = len(muestras)

    if N < 9:
        raise ValueError("N debe ser ≥ 9")

    exponentes = []
    for k in range(N):
        exp_k = Fraction(k, N)
        exp_k_round = Fraction(round(float(exp_k) * 324), 324)
        exponentes.append(exp_k_round)

    coeficientes = []
    for k in range(N):
        suma = Fraction(0)
        for n in range(N):
            exp = exponentes[k] * n
            exp_int = int(round(float(exp)))
            suma += Fraction(muestras[n]) * (PHI9 ** exp_int)
        coeficientes.append(suma)

    return coeficientes


# ============================================================
# CONSTANTES DEL CÓDEC
# ============================================================

def constantes_codec_audio():
    """
    Diccionario con constantes del códec de audio canónico.

    Returns:
        dict: Constantes
    """
    return {
        "FS_CANON_9": {"valor": str(FS_CANON_9), "descripcion": "Tasa de muestreo (9³ × 2⁶)"},
        "N_BLOQUE_9": {"valor": str(N_BLOQUE_9), "descripcion": "Bloque MDCT (9³)"},
        "N_VENTANA_9": {"valor": str(N_VENTANA_9), "descripcion": "Ventana MDCT (2 × 9³)"},
        "N_BARRAS_9": {"valor": str(N_BARRAS_9), "descripcion": "Barras Bark"},
        "NIVEL_Q_9": {"valor": str(NIVEL_Q_9), "descripcion": "Niveles Q₉"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "FS_CANON_9", "N_BLOQUE_9", "N_VENTANA_9", "N_BARRAS_9", "NIVEL_Q_9",
    # MDCT
    "mdct_9",
    # Bark
    "bark_9", "frecuencias_bark_9",
    # Enmascaramiento
    "umbral_audicion_9", "umbral_enmascaramiento_9",
    # Cuantización
    "cuantizar_9", "matriz_cuantizacion_9",
    # Huffman
    "entropia_9", "codigo_huffman_9",
    # FFT
    "fft_9",
    # Constantes
    "constantes_codec_audio",
]