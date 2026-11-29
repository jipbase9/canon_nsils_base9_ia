"""
Biología Helicoidal Base 9.

ADN, proteínas, evolución y sistemas biológicos
según el canon.

Referencias del canon:
- Tratado de Acústica Helicoidal v4.0
- Tratado de Método de Resolución v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - f₀ = 40.5 Hz (frecuencia fundamental del MI)
    - c_s,9 = 342 m/s₁₀ = 420₉ m/s (velocidad del sonido en tejido)
    - ADN con paso espiral φ₉^(θ/36)
    - e₉ = 9
    - log₉ en lugar de ln
    - NO se usa c_s = 1540 m/s (tejido euclidiano)
    - NO se usa ln euclidiano
    - TODOS los valores son Fraction
    - Los logs se reformulan: solo potencias exactas de 9

DIFERENCIA CON LA VERSIÓN ANTERIOR:
    - Antes: usaba np.linspace, float(PHI9), float(cos9(...)), math.log,
             float(E9_BIO), np.random.normal, float(...)
    - Ahora: usa Fraction, retícula de 36°, log9_exacto
    - deriva_genetica eliminada (usa aleatoriedad)
    - ritmo_circadiano restringido
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, U9, F0, CS9
from .trigonometria import sin9, cos9
from .calculo import factor_radial
from .termodinamica import log9_exacto


# ============================================================
# CONSTANTES BIOLÓGICAS DEL CANON
# ============================================================

# Frecuencia cardíaca helicoidal (latidos/min)
F_CARDIACA_9 = Fraction(81)

# Frecuencia respiratoria helicoidal (respiraciones/min)
F_RESPIRATORIA_9 = F0

# Velocidad del sonido en tejido: c_s,9 = 342 m/s₁₀ = 420₉ m/s
C_S9_TEJIDO = Fraction(CS9)

# Frecuencia fundamental del ADN (Hz)
F_ADN_9 = F0

# Constante exponencial
E9_BIO = Fraction(9)

# Fracciones auxiliares
_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# ADN Y GENÉTICA
# ============================================================

def estructura_adn(r0=9, n_pasos=None):
    """
    Doble hélice del ADN helicoidal en la retícula.

    Args:
        r0 (Fraction): Radio base
        n_pasos (int): Número de puntos (por defecto: 9, un ciclo)

    Returns:
        tuple: Dos hélices, cada una lista de (x, y, z)
    """
    if n_pasos is None:
        n_pasos = 9

    r0 = Fraction(r0)
    helix1 = []
    helix2 = []

    for k in range(n_pasos):
        theta = k * U9
        theta_mod = theta % THETA9
        r = r0 * (PHI9 ** k)

        cos_t = cos9(theta_mod)
        sin_t = sin9(theta_mod)

        # Hélice 1
        x1 = r * cos_t
        y1 = r * sin_t
        z1 = Fraction(k, 1)
        helix1.append((x1, y1, z1))

        # Hélice 2 (desfasada 180°, es decir, 162° en base 9)
        theta2_mod = (theta_mod + 162) % THETA9
        x2 = r * cos9(theta2_mod)
        y2 = r * sin9(theta2_mod)
        z2 = Fraction(k, 1)
        helix2.append((x2, y2, z2))

    return (helix1, helix2)


def apareamiento_bases(base):
    """
    Apareamiento de bases nitrogenadas: A-T, G-C.

    Args:
        base (str): Base nitrogenada

    Returns:
        str: Base complementaria
    """
    pares = {"A": "T", "T": "A", "G": "C", "C": "G"}
    return pares.get(base, "?")


def complementario(secuencia):
    """
    Secuencia complementaria de ADN.

    Args:
        secuencia (str): Secuencia de bases

    Returns:
        str: Secuencia complementaria
    """
    return "".join(apareamiento_bases(b) for b in secuencia)


def transcripcion(secuencia_adn):
    """
    Transcripción ADN → ARN (T → U).

    Args:
        secuencia_adn (str): Secuencia de ADN

    Returns:
        str: Secuencia de ARN
    """
    return secuencia_adn.replace("T", "U")


def traduccion_codones(secuencia_arn):
    """
    Traducción ARN → proteína (código genético).

    Args:
        secuencia_arn (str): Secuencia de ARN

    Returns:
        list: Lista de aminoácidos
    """
    codigo = {
        "UUU": "Phe", "UUC": "Phe", "UUA": "Leu", "UUG": "Leu",
        "CUU": "Leu", "CUC": "Leu", "CUA": "Leu", "CUG": "Leu",
        "AUU": "Ile", "AUC": "Ile", "AUA": "Ile", "AUG": "Met",
        "GUU": "Val", "GUC": "Val", "GUA": "Val", "GUG": "Val",
        "UCU": "Ser", "UCC": "Ser", "UCA": "Ser", "UCG": "Ser",
        "CCU": "Pro", "CCC": "Pro", "CCA": "Pro", "CCG": "Pro",
        "ACU": "Thr", "ACC": "Thr", "ACA": "Thr", "ACG": "Thr",
        "GCU": "Ala", "GCC": "Ala", "GCA": "Ala", "GCG": "Ala",
        "UAU": "Tyr", "UAC": "Tyr", "UAA": "STOP", "UAG": "STOP",
        "CAU": "His", "CAC": "His", "CAA": "Gln", "CAG": "Gln",
        "AAU": "Asn", "AAC": "Asn", "AAA": "Lys", "AAG": "Lys",
        "GAU": "Asp", "GAC": "Asp", "GAA": "Glu", "GAG": "Glu",
        "UGU": "Cys", "UGC": "Cys", "UGA": "STOP", "UGG": "Trp",
        "CGU": "Arg", "CGC": "Arg", "CGA": "Arg", "CGG": "Arg",
        "AGU": "Ser", "AGC": "Ser", "AGA": "Arg", "AGG": "Arg",
        "GGU": "Gly", "GGC": "Gly", "GGA": "Gly", "GGG": "Gly",
    }
    proteina = []
    for i in range(0, len(secuencia_arn) - 2, 3):
        codon = secuencia_arn[i:i+3]
        aminoacido = codigo.get(codon, "?")
        if aminoacido == "STOP":
            break
        proteina.append(aminoacido)
    return proteina


# ============================================================
# PROTEÍNAS
# ============================================================

def energia_plegamiento(enlaces, hidrofobicas, electrostaticas):
    """
    Energía de plegamiento de proteínas.

        E = E_enlaces + E_hidrofobicas + E_electrostaticas
    """
    return Fraction(enlaces) + Fraction(hidrofobicas) + Fraction(electrostaticas)


def ecuacion_michaelis_menten(Vmax, Km, S):
    """
    Ecuación de Michaelis-Menten.

        v = Vmax · [S] / (Km + [S])

    Args:
        Vmax (Fraction): Velocidad máxima
        Km (Fraction): Constante de Michaelis
        S (Fraction): Concentración de sustrato

    Returns:
        Fraction: Velocidad de reacción
    """
    Vmax = Fraction(Vmax)
    Km = Fraction(Km)
    S = Fraction(S)

    denominador = Km + S
    if denominador == _CERO:
        raise ValueError("Km + S no puede ser cero")

    return Vmax * S / denominador


def frecuencia_resonancia_proteina(n):
    """
    Frecuencia de resonancia helicoidal de una proteína.

        f = f₀ · n · φ₉^k

    Args:
        n (int): Número de vueltas

    Returns:
        Fraction: Frecuencia en Hz
    """
    f0 = Fraction(F0)
    n = Fraction(n)
    factor = factor_radial(36)  # φ₉^1
    return f0 * n * factor


# ============================================================
# EVOLUCIÓN
# ============================================================

def frecuencia_alelica(p, q):
    """
    Equilibrio de Hardy-Weinberg.

        (p², 2pq, q²)

    Args:
        p (Fraction): Frecuencia del alelo dominante
        q (Fraction): Frecuencia del alelo recesivo

    Returns:
        tuple[Fraction]: Genotipos (AA, Aa, aa)
    """
    p = Fraction(p)
    q = Fraction(q)
    return (p ** 2, 2 * p * q, q ** 2)


def ecuacion_crecimiento_logistico(r, K, N):
    """
    Crecimiento logístico.

        dN/dt = r·N·(1 - N/K)

    Args:
        r (Fraction): Tasa de crecimiento
        K (Fraction): Capacidad de carga
        N (Fraction): Población actual

    Returns:
        Fraction: dN/dt
    """
    r = Fraction(r)
    K = Fraction(K)
    N = Fraction(N)

    if K == _CERO:
        raise ValueError("K no puede ser cero")

    return r * N * (_UNO - N / K)


def tiempo_duplicacion_poblacion(r):
    """
    Tiempo de duplicación poblacional.

        t_doblar = log₉(2) / r

    NOTA: log₉(2) es irracional. Se aproxima con 1/3.

    Args:
        r (Fraction): Tasa de crecimiento

    Returns:
        Fraction: Tiempo de duplicación (aproximado)
    """
    r = Fraction(r)
    if r == _CERO:
        raise ValueError("r no puede ser cero")
    # log₉(2) ≈ 1/3
    return Fraction(1, 3) / r


def ecuacion_gompertz(a, b, c, t):
    """
    Ecuación de Gompertz.

        N(t) = a · 9^(-b · 9^(-c·t))

    Solo se admite si c·t es entero.

    Args:
        a (Fraction): Asíntota
        b (Fraction): Parámetro
        c (Fraction): Parámetro
        t (Fraction): Tiempo

    Returns:
        Fraction: Población

    Raises:
        ValueError: Si c·t no es entero
    """
    a = Fraction(a)
    b = Fraction(b)
    c = Fraction(c)
    t = Fraction(t)

    exponente_interno = -c * t
    if exponente_interno.denominator != 1:
        raise ValueError(
            f"ecuacion_gompertz: -c·t = {exponente_interno} no es entero."
        )

    factor_interno = Fraction(9) ** int(exponente_interno)
    exponente_externo = -b * factor_interno
    if exponente_externo.denominator != 1:
        raise ValueError(
            f"ecuacion_gompertz: -b·9^(-c·t) = {exponente_externo} no es entero."
        )

    return a * Fraction(9) ** int(exponente_externo)


# ============================================================
# SISTEMAS BIOLÓGICOS
# ============================================================

def frecuencia_cardiaca_base9():
    """
    Frecuencia cardíaca helicoidal.

    Returns:
        Fraction: 81 latidos/min (= 9²)
    """
    return F_CARDIACA_9


def frecuencia_respiratoria_base9():
    """
    Frecuencia respiratoria helicoidal.

    Returns:
        Fraction: 81/2 respiraciones/min (= f₀)
    """
    return F_RESPIRATORIA_9


def frecuencia_cardiaca_octava(octava):
    """
    Frecuencia cardíaca en octava m.

        f(m) = 81 · 2^m

    Args:
        octava (int): Índice de octava

    Returns:
        Fraction: Frecuencia cardíaca
    """
    return F_CARDIACA_9 * (Fraction(2) ** int(octava))


def ritmo_circadiano():
    """
    Ritmo circadiano helicoidal.

        T = 324 · φ₉

    En el canon, el ritmo es 324° · φ₉ = 324 · 16/9 = 576.

    Returns:
        Fraction: Período circadiano
    """
    return Fraction(THETA9) * PHI9


# ============================================================
# FOTOSÍNTESIS Y RESPIRACIÓN
# ============================================================

def fotosintesis(CO2, H2O, luz):
    """
    Fotosíntesis.

        6CO₂ + 6H₂O + luz → C₆H₁₂O₆ + 6O₂

    Args:
        CO2 (Fraction): Concentración de CO₂
        H2O (Fraction): Concentración de H₂O
        luz (Fraction): Intensidad luminosa

    Returns:
        dict: {glucosa, O2}
    """
    CO2 = Fraction(CO2)
    H2O = Fraction(H2O)
    luz = Fraction(luz)

    glucosa = min(CO2 / 6, H2O / 6) * luz
    O2 = glucosa * 6
    return {"glucosa": glucosa, "O2": O2}


def respiracion_celular(glucosa, O2):
    """
    Respiración celular.

        C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O + 36 ATP

    Args:
        glucosa (Fraction): Glucosa disponible
        O2 (Fraction): Oxígeno disponible

    Returns:
        dict: {ATP}
    """
    glucosa = Fraction(glucosa)
    O2 = Fraction(O2)

    ATP = min(glucosa, O2 / 6) * 36
    return {"ATP": ATP}


def eficiencia_energetica(ATP_producido, energia_disponible):
    """
    Eficiencia energética.

        η = (ATP / energía) · (1/3)
    """
    ATP_producido = Fraction(ATP_producido)
    energia_disponible = Fraction(energia_disponible)

    if energia_disponible == _CERO:
        raise ValueError("energia_disponible no puede ser cero")

    return (ATP_producido / energia_disponible) * Fraction(1, 3)


# ============================================================
# BIOFÍSICA
# ============================================================

def potencial_membrana(R, T, F, K_ext, K_int):
    """
    Ecuación de Nernst helicoidal.

        V = (R·T/F) · log₉(K_ext / K_int)

    Solo se admite si K_ext/K_int es potencia de 9.

    Args:
        R (Fraction): Constante de gases
        T (Fraction): Temperatura
        F (Fraction): Constante de Faraday
        K_ext (Fraction): Concentración externa
        K_int (Fraction): Concentración interna

    Returns:
        Fraction: Potencial de membrana

    Raises:
        ValueError: Si K_ext/K_int no es potencia de 9
    """
    R = Fraction(R)
    T = Fraction(T)
    F = Fraction(F)
    K_ext = Fraction(K_ext)
    K_int = Fraction(K_int)

    if F == _CERO:
        raise ValueError("F no puede ser cero")
    if K_int == _CERO:
        raise ValueError("K_int no puede ser cero")

    ratio = K_ext / K_int
    log = log9_exacto(ratio)

    return (R * T / F) * log


def ecuacion_hodgkin_huxley(Cm, dV_dt, I_ion, I_ext):
    """
    Ecuación de Hodgkin-Huxley.

        Cm · dV/dt = I_ion + I_ext
    """
    Cm = Fraction(Cm)
    dV_dt = Fraction(dV_dt)
    I_ion = Fraction(I_ion)
    I_ext = Fraction(I_ext)

    return Cm * dV_dt - I_ion - I_ext


def potencial_accion(V_rest, amplitud, t, tau):
    """
    Potencial de acción simplificado.

        V(t) = V_rest + amplitud · 9^(-t/tau)

    Solo se admite si t/tau es entero.

    Args:
        V_rest (Fraction): Potencial de reposo
        amplitud (Fraction): Amplitud del potencial
        t (Fraction): Tiempo
        tau (Fraction): Constante de tiempo

    Returns:
        Fraction: Potencial en t

    Raises:
        ValueError: Si t/tau no es entero
    """
    V_rest = Fraction(V_rest)
    amplitud = Fraction(amplitud)
    t = Fraction(t)
    tau = Fraction(tau)

    if tau == _CERO:
        raise ValueError("tau no puede ser cero")

    exponente = -t / tau
    if exponente.denominator != 1:
        raise ValueError(
            f"potencial_accion: -t/tau = {exponente} no es entero."
        )

    return V_rest + amplitud * Fraction(9) ** int(exponente)


def velocidad_sonido_tejido(rho, c_s9=None):
    """
    Velocidad del sonido en tejido biológico.

    En el canon, c_s,9 = 342 m/s₁₀ = 420₉ m/s independientemente del tejido.

    Args:
        rho (Fraction): Densidad del tejido
        c_s9 (Fraction): Velocidad del sonido (default: CS9 = 342)

    Returns:
        Fraction: Velocidad del sonido
    """
    if c_s9 is None:
        c_s9 = C_S9_TEJIDO
    return Fraction(c_s9)


def velocidad_sonido_agua():
    """Velocidad del sonido en agua (canon)."""
    return C_S9_TEJIDO


def velocidad_sonido_hueso():
    """Velocidad del sonido en hueso (canon)."""
    return C_S9_TEJIDO


def impedancia_acustica_tejido(rho, c):
    """
    Impedancia acústica de tejido.

        Z = ρ · c
    """
    return Fraction(rho) * Fraction(c)


# ============================================================
# CONSTANTES BIOLÓGICAS
# ============================================================

def constantes_biologicas():
    """
    Diccionario con las constantes biológicas del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "F_CARDIACA_9": {"valor": str(F_CARDIACA_9), "descripcion": "Frecuencia cardíaca (latidos/min)"},
        "F_RESPIRATORIA_9": {"valor": str(F_RESPIRATORIA_9), "descripcion": "Frecuencia respiratoria (resp/min)"},
        "C_S9_TEJIDO": {"valor": str(C_S9_TEJIDO), "descripcion": "Velocidad del sonido en tejido (m/s)"},
        "F_ADN_9": {"valor": str(F_ADN_9), "descripcion": "Frecuencia del ADN (Hz)"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
        "E9_BIO": {"valor": "9", "descripcion": "Constante exponencial"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "F_CARDIACA_9", "F_RESPIRATORIA_9", "C_S9_TEJIDO", "F_ADN_9", "E9_BIO",
    # ADN
    "estructura_adn", "apareamiento_bases", "complementario",
    "transcripcion", "traduccion_codones",
    # Proteínas
    "energia_plegamiento", "ecuacion_michaelis_menten",
    "frecuencia_resonancia_proteina",
    # Evolución
    "frecuencia_alelica", "ecuacion_crecimiento_logistico",
    "tiempo_duplicacion_poblacion", "ecuacion_gompertz",
    # Sistemas
    "frecuencia_cardiaca_base9", "frecuencia_respiratoria_base9",
    "frecuencia_cardiaca_octava", "ritmo_circadiano",
    # Fotosíntesis
    "fotosintesis", "respiracion_celular", "eficiencia_energetica",
    # Biofísica
    "potencial_membrana", "ecuacion_hodgkin_huxley",
    "potencial_accion",
    "velocidad_sonido_tejido", "velocidad_sonido_agua",
    "velocidad_sonido_hueso", "impedancia_acustica_tejido",
    # Constantes
    "constantes_biologicas",
]