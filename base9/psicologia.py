"""
Psicología Helicoidal Base 9.
Modelos cognitivos, aprendizaje y conducta.
"""

import numpy as np


# ============================================================
# APRENDIZAJE
# ============================================================

def condicionamiento_clasico(estimulo, respuesta, n_repeticiones):
    """
    Condicionamiento clásico (Pavlov).
    Fuerza = 1 - e^(-n/tau)
    """
    tau = 9
    return 1 - np.exp(-n_repeticiones / tau)


def condicionamiento_operante(recompensa, castigo):
    """
    Condicionamiento operante.
    Fuerza = recompensa - castigo
    """
    return recompensa - castigo


def curva_aprendizaje(n_ensayos, tasa=0.1, maximo=1.0):
    """
    Curva de aprendizaje: y = max · (1 - e^(-tasa·n)).
    """
    return maximo * (1 - np.exp(-tasa * n_ensayos))


def ley_practica(n_ensayos, a=1.0, b=-0.5):
    """
    Ley de práctica: T = a · n^b.
    """
    return a * n_ensayos ** b


def olvido_ebbinghaus(t, S=1.0):
    """
    Curva de olvido: R = e^(-t/S).
    """
    return np.exp(-t / S)


# ============================================================
# MEMORIA
# ============================================================

def capacidad_memoria_corto_plazo():
    """Capacidad de la memoria de corto plazo: 9 items."""
    return 9


def chunking(elementos, tamano_chunk):
    """
    Agrupamiento (chunking).
    """
    return [elementos[i:i+tamano_chunk] for i in range(0, len(elementos), tamano_chunk)]


def curva_posicion_serial(n_items):
    """
    Curva de posición serial.
    Devuelve los pesos de recuerdo por posición.
    """
    posiciones = np.arange(n_items)
    # Efecto de primacía y recencia
    primacia = np.exp(-posiciones / 3)
    recencia = np.exp(-(n_items - 1 - posiciones) / 2)
    return primacia + recencia


# ============================================================
# COGNICIÓN
# ============================================================

def tiempo_reaccion_ley_hick(n_opciones):
    """
    Ley de Hick: TR = a + b·log2(n+1).
    """
    a, b = 0.2, 0.15
    return a + b * np.log2(n_opciones + 1)


def ley_stevens(estimulo, k=1.0, alpha=0.5):
    """
    Ley de Stevens: S = k · I^alpha.
    """
    return k * estimulo ** alpha


def ley_weber_fechner(estimulo, k=1.0, S0=1.0):
    """
    Ley de Weber-Fechner: S = k · ln(I/I0).
    """
    return k * np.log(estimulo / S0)


def umbral_diferencial(estimulo, k=0.1):
    """
    Umbral diferencial: ΔI = k · I.
    """
    return k * estimulo


# ============================================================
# CONDUCTA
# ============================================================

def modelo_rescorla_wagner(V, alpha, R, lambda_):
    """
    Modelo de Rescorla-Wagner.
    ΔV = α·β·(λ - ΣV)
    """
    beta = 1.0
    return alpha * beta * (lambda_ - V)


def utilidad_esperada(probabilidades, utilidades):
    """
    Utilidad esperada: E[U] = Σ p_i · U_i.
    """
    return sum(p * u for p, u in zip(probabilidades, utilidades))


def aversion_riesgo(utilidad, riqueza, alpha=0.5):
    """
    Función de utilidad con aversión al riesgo.
    U = W^alpha
    """
    return riqueza ** alpha


def teoria_prospectos(ganancia, perdida, lambda_=2.25):
    """
    Teoría de prospectos (Kahneman-Tversky).
    Las pérdidas pesan más que las ganancias.
    """
    return ganancia - lambda_ * perdida


# ============================================================
# EMOCIONES
# ============================================================

def modelo_circumplejo(valencia, activacion):
    """
    Modelo circumplejo de emociones (Russell).
    """
    if valencia > 0 and activacion > 0:
        return "alegría"
    elif valencia > 0 and activacion <= 0:
        return "calma"
    elif valencia <= 0 and activacion > 0:
        return "ansiedad"
    else:
        return "tristeza"


def intensidad_emocional(valencia, activacion):
    """
    Intensidad = √(valencia² + activacion²).
    """
    return np.sqrt(valencia ** 2 + activacion ** 2)


# ============================================================
# PERSONALIDAD
# ============================================================

def big_five(apertura, responsabilidad, extraversion, amabilidad, neuroticismo):
    """
    Modelo Big Five (OCEAN).
    """
    return {
        "apertura": apertura,
        "responsabilidad": responsabilidad,
        "extraversion": extraversion,
        "amabilidad": amabilidad,
        "neuroticismo": neuroticismo,
    }


def mbti(e, i, s, n, t, f, j, p):
    """
    Modelo MBTI simplificado.
    """
    tipo = ""
    tipo += "E" if e > i else "I"
    tipo += "S" if s > n else "N"
    tipo += "T" if t > f else "F"
    tipo += "J" if j > p else "P"
    return tipo