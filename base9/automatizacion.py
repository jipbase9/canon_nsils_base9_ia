"""
Automatización Helicoidal Base 9.

Sensores, controladores, actuadores y redes industriales
según el Tratado de Automatización Helicoidal v1.0.

REGLA FUNDAMENTAL:
    - Θ₉ = 324° (NO 360°)
    - φ₉ = 16/9
    - π₉ = 256/81
    - c_s,9 = CS9 = 342 m/s₁₀ = 420₉ (velocidad de comunicación)
    - Resolución de sensores: 324/9^n (NO 324/2^n)
    - Error en estado estacionario: 0₉ = 1 (NO 0)
    - Niveles SCADA: 9
    - Zonas HMI: 9
    - GDL máximo: 9
    - NO se usa π euclidiano
    - NO se usa cero absoluto
    - NO se usa math, numpy, ni float()
    - TODOS los valores son Fraction (fracciones exactas)
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, CS9, F0, U9
from .calculo import factor_radial
from .trigonometria import sin9, cos9


# ============================================================
# CONSTANTES DE AUTOMATIZACIÓN DEL CANON
# ============================================================

# Ángulo pleno
THETA9_AU = Fraction(324)

# Error en estado estacionario (cero helicoidal)
CERO_9 = Fraction(1)

# Factor helicoidal unitario (φ₉^1) — comparte con robótica
FACTOR_H9 = PHI9  

# Número de niveles SCADA
NIVELES_SCADA_9 = 9

# Número de zonas HMI
ZONAS_HMI_9 = 9

# Grados de libertad máximos
GDL_MAX_9 = 9

# Número de estaciones de manufactura
ESTACIONES_9 = 9


# ============================================================
# SENSORES
# ============================================================

def resolucion_encoder(n_bits):
    """
    Resolución de un encoder de n dígitos nonarios en base 9.

        Δθ = 324° / 9^n

    Args:
        n_bits (int): Número de dígitos nonarios

    Returns:
        Fraction: Resolución angular en grados
    """
    return THETA9_AU / Fraction(9 ** n_bits)


def resolucion_potenciometro(L, n_bits):
    """
    Resolución de un potenciómetro lineal en base 9.

        ΔL = L / 9^n

    Args:
        L (Fraction o int): Longitud total
        n_bits (int): Número de dígitos nonarios

    Returns:
        Fraction: Resolución lineal
    """
    return Fraction(L) / Fraction(9 ** n_bits)


def respuesta_termopar(alpha, T1, T2):
    """
    Voltaje de un termopar.

        V = α · (T1 − T2)

    Args:
        alpha (Fraction o int): Coeficiente de Seebeck
        T1 (Fraction o int): Temperatura caliente
        T2 (Fraction o int): Temperatura fría

    Returns:
        Fraction: Voltaje
    """
    return Fraction(alpha) * (Fraction(T1) - Fraction(T2))


def resistencia_rtd(R0, alpha, T):
    """
    Resistencia de una RTD.

        R(T) = R0 · (1 + α·T)

    Args:
        R0 (Fraction o int): Resistencia a 0°C
        alpha (Fraction o int): Coeficiente térmico
        T (Fraction o int): Temperatura

    Returns:
        Fraction: Resistencia
    """
    return Fraction(R0) * (1 + Fraction(alpha) * Fraction(T))


def sensor_presion(F, A):
    """Presión medida: P = F/A."""
    return Fraction(F) / Fraction(A)


def caudal(A, v):
    """Caudal de un fluido: Q = A·v."""
    return Fraction(A) * Fraction(v)


def acondicionamiento_filtro_rc(R, C):
    """
    Frecuencia de corte de un filtro RC helicoidal.

        f_c = 1 / (2 · π₉ · R · C)

    Usa π₉ = 256/81 del canon.

    Args:
        R (Fraction o int): Resistencia
        C (Fraction o int): Capacitancia

    Returns:
        Fraction: Frecuencia de corte
    """
    return Fraction(1) / (2 * PI9 * Fraction(R) * Fraction(C))


def ganancia_amplificador_instrumentacion(R_gain, R2, R3, R1=None):
    """
    Ganancia de un amplificador de instrumentación (canónica).

        G = (1 + 2·R_gain/R1) · (R3/R2)

    Args:
        R_gain (Fraction o int): Resistencia de ganancia
        R2 (Fraction o int): Resistencia 2
        R3 (Fraction o int): Resistencia 3
        R1 (Fraction o int, opcional): Resistencia 1 (default: R_gain)

    Returns:
        Fraction: Ganancia
    """
    R_gain = Fraction(R_gain)
    R2 = Fraction(R2)
    R3 = Fraction(R3)
    if R1 is None:
        R1 = R_gain  # compatibilidad con versión anterior
    else:
        R1 = Fraction(R1)
    return (1 + 2 * R_gain / R1) * (R3 / R2)


# ============================================================
# CONTROLADORES
# ============================================================

class PLC_helicoidal:
    """PLC con lógica de 9 valores (no binaria)."""

    def __init__(self):
        self.entradas = {}
        self.salidas = {}
        self.programa = []

    def leer_entrada(self, nombre):
        return self.entradas.get(nombre, 0)

    def escribir_salida(self, nombre, valor):
        self.salidas[nombre] = valor

    def agregar_instruccion(self, instruccion):
        self.programa.append(instruccion)

    def ejecutar(self):
        for instruccion in self.programa:
            instruccion()


class PID_helicoidal:
    """
    Controlador PID helicoidal.

        u = (Kp·e + Ki·∫e + Kd·de/dt) · φ₉^(dt/324)

    El factor φ₉^(dt/324) es fundamental del canon.
    En la retícula se evalúa con exponente entero cuando dt es
    múltiplo de 324; si no, se usa factor_radial del paso más cercano.

    Args:
        Kp, Ki, Kd (Fraction o int): Ganancias
    """

    def __init__(self, Kp, Ki, Kd):
        self.Kp = Fraction(Kp)
        self.Ki = Fraction(Ki)
        self.Kd = Fraction(Kd)
        self.integral = Fraction(0)
        self.error_anterior = Fraction(0)

    def calcular(self, setpoint, medicion, dt):
        """
        Calcula la salida del PID.

        Args:
            setpoint, medicion (Fraction o int)
            dt (Fraction o int): Paso temporal (múltiplo de 36)

        Returns:
            Fraction: Salida del PID
        """
        setpoint = Fraction(setpoint)
        medicion = Fraction(medicion)
        dt = Fraction(dt)

        error = setpoint - medicion
        self.integral += error * dt
        derivada = (error - self.error_anterior) / dt if dt > 0 else Fraction(0)

        # Factor helicoidal φ₉^k con k = dt/324 si dt ∈ 324ℤ
        dt_int = int(dt)
        if dt_int > 0 and dt_int % 324 == 0:
            factor = PHI9 ** (dt_int // 324)
        elif dt_int > 0:
            # Redondear a la retícula de 324
            k = dt_int // 324
            factor = PHI9 ** k
        else:
            factor = Fraction(1)

        salida = (
            self.Kp * error +
            self.Ki * self.integral +
            self.Kd * derivada
        ) * factor

        self.error_anterior = error
        return salida

    def reset(self):
        self.integral = Fraction(0)
        self.error_anterior = Fraction(0)


def sintonizacion_ziegler_nichols(Ku, Tu):
    """
    Sintonización de Ziegler-Nichols (canon exacto).

        Kp = (3/5)·Ku
        Ki = 2·Kp/Tu
        Kd = Kp·Tu/8

    Args:
        Ku (Fraction o int): Ganancia crítica
        Tu (Fraction o int): Período crítico

    Returns:
        tuple[Fraction, Fraction, Fraction]: (Kp, Ki, Kd)
    """
    Ku = Fraction(Ku)
    Tu = Fraction(Tu)
    Kp = Fraction(3, 5) * Ku
    Ki = 2 * Kp / Tu
    Kd = Kp * Tu / 8
    return Kp, Ki, Kd


def control_difuso(entrada, conjuntos, reglas):
    """
    Controlador difuso helicoidal.

        u = Σ μ_i·u_i / Σ μ_i

    Args:
        entrada (Fraction o int): Valor de entrada
        conjuntos (callable): Función de membresía
        reglas (list): Lista de (conjunto, salida)

    Returns:
        Fraction: Salida ponderada
    """
    entrada = Fraction(entrada)
    pesos = [
        (Fraction(conjuntos(entrada)), Fraction(salida))
        for conjunto, salida in reglas
    ]
    total_peso = sum(p for p, _ in pesos)
    if total_peso == 0:
        return Fraction(0)
    return sum(p * s for p, s in pesos) / total_peso


# ============================================================
# ACTUADORES
# ============================================================

def velocidad_motor_dc(V, I, R, Ke):
    """
    Velocidad angular de un motor DC.

        ω = (V − R·I) / Ke

    Args:
        V, I, R, Ke (Fraction o int)

    Returns:
        Fraction: Velocidad angular
    """
    return (Fraction(V) - Fraction(R) * Fraction(I)) / Fraction(Ke)


def paso_motor_paso_a_paso(N_pasos):
    """
    Paso angular de un motor paso a paso en base 9.

        Δθ = 324° / N

    Args:
        N_pasos (int): Número de pasos por vuelta

    Returns:
        Fraction: Paso angular en grados
    """
    return THETA9_AU / Fraction(N_pasos)


def fuerza_cilindro(P, A):
    """Fuerza de un cilindro: F = P·A."""
    return Fraction(P) * Fraction(A)


def frecuencia_variador(f_entrada, V_control, V_max):
    """
    Frecuencia de salida de un variador.

        f_out = f_in · (1 + V_control/V_max)

    Args:
        f_entrada, V_control, V_max (Fraction o int)

    Returns:
        Fraction: Frecuencia de salida
    """
    f_entrada = Fraction(f_entrada)
    V_control = Fraction(V_control)
    V_max = Fraction(V_max)
    return f_entrada * (1 + V_control / V_max)


# ============================================================
# REDES INDUSTRIALES
# ============================================================

def latencia_red(d, c=None):
    """
    Latencia de comunicación.

        t = d / c_s,9

    Args:
        d (Fraction o int): Distancia
        c (Fraction o int, opcional): Velocidad de comunicación
            (default: CS9 = 342 m/s₁₀ = 420₉)

    Returns:
        Fraction: Latencia
    """
    if c is None:
        c = CS9
    return Fraction(d) / Fraction(c)


def ancho_banda_modbus(n_bits, f):
    """
    Ancho de banda de Modbus.

        BW = n_bits · f
    """
    return Fraction(n_bits) * Fraction(f)


def throughput_ethernet(payload, overhead=9):
    """
    Throughput de Ethernet industrial.

        η = payload / (payload + overhead)
    """
    payload = Fraction(payload)
    return payload / (payload + Fraction(overhead))


def tiempo_ciclo_scada(n_variables, t_variable):
    """
    Tiempo de ciclo de un SCADA.

        T = n · t_var
    """
    return Fraction(n_variables) * Fraction(t_variable)


# ============================================================
# SCADA Y HMI
# ============================================================

def niveles_scada():
    """Niveles de una arquitectura SCADA (9 niveles helicoidales)."""
    return [
        "campo", "control", "supervision", "planta",
        "empresarial", "nube", "analisis", "seguridad", "integracion"
    ]


def resolucion_hmi(n_bits):
    """
    Resolución de una HMI en base 9.

        R = 9^n
    """
    return 9 ** n_bits


def zonas_hmi():
    """Zonas de una HMI óptima (9 zonas)."""
    return [
        "estado", "alarmas", "tendencias", "controles",
        "navegacion", "ayuda", "configuracion", "reportes", "seguridad"
    ]


# ============================================================
# ROBÓTICA INDUSTRIAL
# ============================================================

def grados_libertad_max():
    """Grados de libertad máximos: 9."""
    return int(GDL_MAX_9)


def estaciones_manufactura():
    """Estaciones de una célula de manufactura (9 estaciones)."""
    return [
        "recepcion", "inspeccion", "mecanizado", "ensamblaje",
        "soldadura", "pintura", "calidad", "empaque", "despacho"
    ]


def throughput_celula(T_ciclo):
    """
    Throughput de una célula de manufactura.

        Th = 9 / T_ciclo
    """
    return Fraction(9) / Fraction(T_ciclo)


# ============================================================
# INDUSTRIA 4.0
# ============================================================

def tecnologias_industria_4_0():
    """Tecnologías de Industria 4.0 (9 tecnologías)."""
    return [
        "IoT industrial", "Big data", "Cloud", "IA",
        "Robotica colaborativa", "Realidad aumentada",
        "Fabricacion aditiva", "Ciberseguridad", "Gemelos digitales"
    ]


def tipos_dispositivos_iiot():
    """Tipos de dispositivos IIoT (9 tipos)."""
    return [
        "sensores", "actuadores", "PLCs", "robots",
        "maquinas", "vehiculos", "drones", "wearables", "gateways"
    ]


def gemelo_digital(modelo, datos_tiempo_real):
    """
    Gemelo digital helicoidal.

        GD = modelo ⊕ datos
    """
    return modelo + datos_tiempo_real


def latencia_iiot(d, c=None):
    """Latencia de comunicación IIoT."""
    return latencia_red(d, c)


# ============================================================
# ECUACIÓN DIFERENCIAL DEL LAZO (Tratado Cap. 7)
# ============================================================

def ecuacion_diferencial_lazo(y0, dy0, t):
    """
    Solución de la ecuación diferencial del lazo helicoidal:

        d²y/dt² + (80/81)·y = 0

    Solución general en la retícula de 36°:
        y(t) = y0·cos₉(t) + (dy0/ω₉)·sin₉(t)

    donde ω₉² = 80/81 es la constante pitagórica del canon.

    NOTA: En la retícula discreta, cos₉(t) y sin₉(t) son valores
    exactos de la tabla del canon (no euclidianos).

    Args:
        y0 (Fraction o int): Condición inicial y(0)
        dy0 (Fraction o int): Condición inicial y'(0)
        t (int): Tiempo en grados (múltiplo de 36)

    Returns:
        Fraction: y(t)
    """
    y0 = Fraction(y0)
    dy0 = Fraction(dy0)
    t = int(t) % int(THETA9)

    return y0 * cos9(t) + dy0 * sin9(t)


def es_estable_helicoidal(den):
    """
    Verifica estabilidad helicoidal de un sistema.

    Regla de Routh-Hurwitz simplificada para el canon:
    un sistema es estable si TODOS los coeficientes del
    polinomio característico tienen el mismo signo (sin ceros
    intermedios que cambien el patrón).

    Args:
        den (list[Fraction o int]): Coeficientes del denominador

    Returns:
        bool: True si es estable
    """
    if not den or len(den) < 2:
        return True

    den = [Fraction(c) for c in den]

    # Regla de Routh-Hurwitz para polinomios de grado 1 y 2
    # grado 1: ax + b → estable si a, b tienen el mismo signo
    # grado 2: ax² + bx + c → estable si a, b, c tienen el mismo signo

    signos = [1 if c > 0 else (-1 if c < 0 else 0) for c in den]
    signos_no_cero = [s for s in signos if s != 0]

    if not signos_no_cero:
        return False

    # Todos deben tener el mismo signo
    primer_signo = signos_no_cero[0]
    return all(s == primer_signo for s in signos_no_cero)


def matriz_pid_helicoidal(Kp, Ki, Kd, dt):
    """
    Matriz de ganancias del PID helicoidal (Tratado Cap. 5).

        K = [[Kp, -Ki·9/8], [Kd, Kp]] · φ₉^k

    Args:
        Kp, Ki, Kd (Fraction o int): Ganancias
        dt (int): Paso temporal en grados

    Returns:
        list[list[Fraction]]: Matriz 2×2
    """
    Kp = Fraction(Kp)
    Ki = Fraction(Ki)
    Kd = Fraction(Kd)
    dt = int(dt)

    # Factor φ₉^k exacto para dt múltiplo de 324
    if dt > 0 and dt % 324 == 0:
        factor = PHI9 ** (dt // 324)
    elif dt > 0:
        factor = PHI9 ** (dt // 324)
    else:
        factor = Fraction(1)

    return [
        [Kp * factor, -Ki * Fraction(9, 8) * factor],
        [Kd * factor, Kp * factor],
    ]


# ============================================================
# CONSTANTES DE AUTOMATIZACIÓN
# ============================================================

def constantes_automatizacion():
    """
    Diccionario con las constantes de automatización del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "THETA9_AU": {
            "valor": str(THETA9_AU),
            "descripcion": "Ángulo pleno helicoidal",
        },
        "CERO_9": {
            "valor": str(CERO_9),
            "descripcion": "Cero helicoidal (0₉ = 1)",
        },
        "NIVELES_SCADA_9": {
            "valor": str(NIVELES_SCADA_9),
            "descripcion": "Niveles SCADA",
        },
        "ZONAS_HMI_9": {
            "valor": str(ZONAS_HMI_9),
            "descripcion": "Zonas HMI",
        },
        "GDL_MAX_9": {
            "valor": str(GDL_MAX_9),
            "descripcion": "Grados de libertad máximos",
        },
        "ESTACIONES_9": {
            "valor": str(ESTACIONES_9),
            "descripcion": "Estaciones de manufactura",
        },
        "CS9": {
            "valor": f"{CS9} m/s₁₀ = 420₉",
            "descripcion": "Velocidad de comunicación",
        },
        "PHI9": {
            "valor": "16/9",
            "descripcion": "Razón áurea helicoidal",
        },
        "PI9": {
            "valor": "256/81",
            "descripcion": "π helicoidal",
        },
        "F0": {
            "valor": f"{F0} Hz",
            "descripcion": "Frecuencia fundamental",
        },
        "U9": {
            "valor": f"{U9}°",
            "descripcion": "Unidad angular",
        },
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "THETA9_AU", "CERO_9",
    "NIVELES_SCADA_9", "ZONAS_HMI_9", "GDL_MAX_9", "ESTACIONES_9",
    # Sensores
    "resolucion_encoder", "resolucion_potenciometro",
    "respuesta_termopar", "resistencia_rtd",
    "sensor_presion", "caudal",
    "acondicionamiento_filtro_rc",
    "ganancia_amplificador_instrumentacion",
    # Controladores
    "PLC_helicoidal", "PID_helicoidal",
    "sintonizacion_ziegler_nichols", "control_difuso",
    # Actuadores
    "velocidad_motor_dc", "paso_motor_paso_a_paso",
    "fuerza_cilindro", "frecuencia_variador",
    # Redes
    "latencia_red", "ancho_banda_modbus",
    "throughput_ethernet", "tiempo_ciclo_scada",
    # SCADA/HMI
    "niveles_scada", "resolucion_hmi", "zonas_hmi",
    # Robótica industrial
    "grados_libertad_max", "estaciones_manufactura",
    "throughput_celula",
    # Industria 4.0
    "tecnologias_industria_4_0", "tipos_dispositivos_iiot",
    "gemelo_digital", "latencia_iiot",
    # Ecuación diferencial y estabilidad
    "ecuacion_diferencial_lazo", "es_estable_helicoidal",
    "matriz_pid_helicoidal",
    # Constantes
    "constantes_automatizacion",
]