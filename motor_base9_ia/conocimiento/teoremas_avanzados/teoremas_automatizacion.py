# -*- coding: utf-8 -*-
"""
Teoremas de automatización del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_automatizacion.py
    - automatizacion.py

REGLA CRÍTICA:
    - Θ₉ = 324°, φ₉ = 16/9, π₉ = 256/81
    - c_s,9 = 342 m/s
    - cos₉(0) = 8/9, sin₉(0) = 0
    - Resolución de sensores: 324/9^n
    - Niveles SCADA: 9, Zonas HMI: 9, GDL máximo: 9
    - TODOS los valores son Fraction
"""
from fractions import Fraction

from base9.automatizacion import (
    THETA9_AU, CERO_9,
    NIVELES_SCADA_9, ZONAS_HMI_9, GDL_MAX_9, ESTACIONES_9,
    resolucion_encoder, resolucion_potenciometro,
    respuesta_termopar, resistencia_rtd,
    sensor_presion, caudal,
    acondicionamiento_filtro_rc,
    ganancia_amplificador_instrumentacion,
    PLC_helicoidal, PID_helicoidal,
    sintonizacion_ziegler_nichols, control_difuso,
    velocidad_motor_dc, paso_motor_paso_a_paso,
    fuerza_cilindro, frecuencia_variador,
    latencia_red, ancho_banda_modbus,
    throughput_ethernet, tiempo_ciclo_scada,
    niveles_scada, resolucion_hmi, zonas_hmi,
    grados_libertad_max, estaciones_manufactura,
    throughput_celula,
    tecnologias_industria_4_0, tipos_dispositivos_iiot,
    gemelo_digital, latencia_iiot,
    ecuacion_diferencial_lazo, es_estable_helicoidal,
    matriz_pid_helicoidal,
)


CAT = "Automatización"


# ============================================================
# HELPERS
# ============================================================

def _theta9_au_324():
    return THETA9_AU


def _cero_9_1():
    return CERO_9


def _niveles_scada_9():
    return Fraction(NIVELES_SCADA_9)


def _zonas_hmi_9():
    return Fraction(ZONAS_HMI_9)


def _gdl_max_9():
    return Fraction(GDL_MAX_9)


def _estaciones_9():
    return Fraction(ESTACIONES_9)


def _resolucion_encoder_36():
    """Δθ = 324/9 = 36"""
    return resolucion_encoder(1)


def _resolucion_potenciometro_1_10():
    """ΔL = 1/9"""
    return resolucion_potenciometro(1, 1)


def _respuesta_termopar():
    """V = 1·(100-0) = 100"""
    return respuesta_termopar(1, 100, 0)


def _resistencia_rtd():
    """R = 100·(1+0) = 100"""
    return resistencia_rtd(100, 0, 0)


def _sensor_presion_5():
    """P = 10/2 = 5"""
    return sensor_presion(10, 2)


def _caudal_6():
    """Q = 2·3 = 6"""
    return caudal(2, 3)


def _acondicionamiento_canon():
    """f_c = 1/(2·π₉·R·C)"""
    return acondicionamiento_filtro_rc(1, 1)


def _ganancia_amplificador():
    """G = (1+2·1/1)·(1/1) = 3"""
    return ganancia_amplificador_instrumentacion(1, 1, 1)


def _plc_creado():
    """PLC creado correctamente"""
    plc = PLC_helicoidal()
    return Fraction(int(plc is not None))


def _pid_creado():
    """PID creado correctamente"""
    pid = PID_helicoidal(1, 1, 1)
    return Fraction(int(pid is not None))


def _ziegler_nichols_kp():
    """Kp = (3/5)·1 = 3/5"""
    Kp, Ki, Kd = sintonizacion_ziegler_nichols(1, 1)
    return Kp


def _control_difuso():
    """Control difuso con reglas simples"""
    conjuntos = lambda x: Fraction(1)
    reglas = [(1, 10)]
    return control_difuso(1, conjuntos, reglas)


def _velocidad_motor_10():
    """ω = (10-0·0)/1 = 10"""
    return velocidad_motor_dc(10, 0, 0, 1)


def _paso_motor_9():
    """Δθ = 324/9 = 36"""
    return paso_motor_paso_a_paso(9)


def _fuerza_cilindro_6():
    """F = 2·3 = 6"""
    return fuerza_cilindro(2, 3)


def _frecuencia_variador_2():
    """f_out = 1·(1+1/1) = 2"""
    return frecuencia_variador(1, 1, 1)


def _latencia_red():
    """t = 1/342"""
    return latencia_red(1)


def _ancho_banda_modbus():
    """BW = 1·1 = 1"""
    return ancho_banda_modbus(1, 1)


def _throughput_ethernet():
    """η = 1/(1+9) = 1/10"""
    return throughput_ethernet(1)


def _tiempo_ciclo_scada():
    """T = 1·1 = 1"""
    return tiempo_ciclo_scada(1, 1)


def _niveles_scada_len():
    """9 niveles"""
    return Fraction(len(niveles_scada()))


def _resolucion_hmi():
    """R = 9^1 = 9"""
    return Fraction(resolucion_hmi(1))


def _zonas_hmi_len():
    """9 zonas"""
    return Fraction(len(zonas_hmi()))


def _gdl_max():
    """9 grados de libertad"""
    return Fraction(grados_libertad_max())


def _estaciones_manufactura_len():
    """9 estaciones"""
    return Fraction(len(estaciones_manufactura()))


def _throughput_celula():
    """Th = 9/1 = 9"""
    return throughput_celula(1)


def _tecnologias_len():
    """9 tecnologías"""
    return Fraction(len(tecnologias_industria_4_0()))


def _dispositivos_len():
    """9 dispositivos"""
    return Fraction(len(tipos_dispositivos_iiot()))


def _gemelo_digital():
    """GD = 1+1 = 2"""
    return Fraction(gemelo_digital(1, 1))


def _latencia_iiot():
    """t = 1/342"""
    return latencia_iiot(1)


def _ecuacion_diferencial():
    """y(0) = y0·cos9(0) = 1·(8/9) = 8/9"""
    return ecuacion_diferencial_lazo(1, 0, 0)


def _es_estable():
    """Coeficientes [1, 1] → estable"""
    return Fraction(int(es_estable_helicoidal([1, 1])))


def _matriz_pid_dim():
    """Matriz 2×2"""
    M = matriz_pid_helicoidal(1, 1, 1, 1)
    return Fraction(len(M))


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_AUTOMATIZACION = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "theta9_au_324": {
        "nombre": "THETA9_AU = 324",
        "categoria": CAT,
        "lhs": _theta9_au_324,
        "rhs": lambda: Fraction(324),
        "pasos": ["Ángulo pleno helicoidal"],
    },

    "cero_9_1": {
        "nombre": "CERO_9 = 1",
        "categoria": CAT,
        "lhs": _cero_9_1,
        "rhs": lambda: Fraction(1),
        "pasos": ["Cero helicoidal"],
    },

    "niveles_scada_9": {
        "nombre": "NIVELES_SCADA_9 = 9",
        "categoria": CAT,
        "lhs": _niveles_scada_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 niveles SCADA"],
    },

    "zonas_hmi_9": {
        "nombre": "ZONAS_HMI_9 = 9",
        "categoria": CAT,
        "lhs": _zonas_hmi_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 zonas HMI"],
    },

    "gdl_max_9": {
        "nombre": "GDL_MAX_9 = 9",
        "categoria": CAT,
        "lhs": _gdl_max_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 grados de libertad"],
    },

    "estaciones_9": {
        "nombre": "ESTACIONES_9 = 9",
        "categoria": CAT,
        "lhs": _estaciones_9,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 estaciones"],
    },

    # ============================================================
    # SENSORES
    # ============================================================

    "resolucion_encoder_36": {
        "nombre": "resolucion_encoder(1) = 36",
        "categoria": CAT,
        "lhs": _resolucion_encoder_36,
        "rhs": lambda: Fraction(36),
        "pasos": ["Δθ = 324/9 = 36"],
    },

    "resolucion_potenciometro_1_9": {
        "nombre": "resolucion_potenciometro(1, 1) = 1/9",
        "categoria": CAT,
        "lhs": _resolucion_potenciometro_1_10,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["ΔL = 1/9"],
    },

    "respuesta_termopar_100": {
        "nombre": "V_termopar(1, 100, 0) = 100",
        "categoria": CAT,
        "lhs": _respuesta_termopar,
        "rhs": lambda: Fraction(100),
        "pasos": ["V = α·(T1-T2) = 100"],
    },

    "resistencia_rtd_100": {
        "nombre": "R_rtd(100, 0, 0) = 100",
        "categoria": CAT,
        "lhs": _resistencia_rtd,
        "rhs": lambda: Fraction(100),
        "pasos": ["R = 100·(1+0·0) = 100"],
    },

    "sensor_presion_5": {
        "nombre": "P(10, 2) = 5",
        "categoria": CAT,
        "lhs": _sensor_presion_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["P = F/A = 10/2 = 5"],
    },

    "caudal_6": {
        "nombre": "Q(2, 3) = 6",
        "categoria": CAT,
        "lhs": _caudal_6,
        "rhs": lambda: Fraction(6),
        "pasos": ["Q = A·v = 6"],
    },

    "acondicionamiento_canon": {
        "nombre": "f_c = 1/(2·π₉)",
        "categoria": CAT,
        "lhs": _acondicionamiento_canon,
        "rhs": lambda: Fraction(1) / (2 * Fraction(256, 81)),
        "pasos": ["f_c = 1/(2·π₉) = 81/512"],
    },

    "ganancia_amplificador_3": {
        "nombre": "G_amp(1,1,1) = 3",
        "categoria": CAT,
        "lhs": _ganancia_amplificador,
        "rhs": lambda: Fraction(3),
        "pasos": ["G = (1+2)·1 = 3"],
    },

    # ============================================================
    # CONTROLADORES
    # ============================================================

    "plc_creado": {
        "nombre": "PLC_helicoidal() creado",
        "categoria": CAT,
        "lhs": _plc_creado,
        "rhs": lambda: Fraction(1),
        "pasos": ["PLC del canon"],
    },

    "pid_creado": {
        "nombre": "PID_helicoidal(1,1,1) creado",
        "categoria": CAT,
        "lhs": _pid_creado,
        "rhs": lambda: Fraction(1),
        "pasos": ["PID del canon"],
    },

    "ziegler_nichols_kp_3_5": {
        "nombre": "Kp(1, 1) = 3/5",
        "categoria": CAT,
        "lhs": _ziegler_nichols_kp,
        "rhs": lambda: Fraction(3, 5),
        "pasos": ["Kp = (3/5)·Ku = 3/5"],
    },

    "control_difuso_10": {
        "nombre": "control_difuso simple = 10",
        "categoria": CAT,
        "lhs": _control_difuso,
        "rhs": lambda: Fraction(10),
        "pasos": ["Control difuso con reglas simples"],
    },

    # ============================================================
    # ACTUADORES
    # ============================================================

    "velocidad_motor_10": {
        "nombre": "v_motor(10, 0, 0, 1) = 10",
        "categoria": CAT,
        "lhs": _velocidad_motor_10,
        "rhs": lambda: Fraction(10),
        "pasos": ["ω = (V-R·I)/Ke = 10"],
    },

    "paso_motor_36": {
        "nombre": "paso_motor(9) = 36",
        "categoria": CAT,
        "lhs": _paso_motor_9,
        "rhs": lambda: Fraction(36),
        "pasos": ["Δθ = 324/9 = 36"],
    },

    "fuerza_cilindro_6": {
        "nombre": "F_cilindro(2, 3) = 6",
        "categoria": CAT,
        "lhs": _fuerza_cilindro_6,
        "rhs": lambda: Fraction(6),
        "pasos": ["F = P·A = 6"],
    },

    "frecuencia_variador_2": {
        "nombre": "f_variador(1,1,1) = 2",
        "categoria": CAT,
        "lhs": _frecuencia_variador_2,
        "rhs": lambda: Fraction(2),
        "pasos": ["f_out = 1·(1+1) = 2"],
    },

    # ============================================================
    # REDES
    # ============================================================

    "latencia_red_canon": {
        "nombre": "latencia_red(1) = 1/342",
        "categoria": CAT,
        "lhs": _latencia_red,
        "rhs": lambda: Fraction(1, 342),
        "pasos": ["t = d/c_s,9 = 1/342"],
    },

    "ancho_banda_modbus_1": {
        "nombre": "BW_modbus(1, 1) = 1",
        "categoria": CAT,
        "lhs": _ancho_banda_modbus,
        "rhs": lambda: Fraction(1),
        "pasos": ["BW = n·f = 1"],
    },

    "throughput_ethernet_1_10": {
        "nombre": "η_ethernet(1) = 1/10",
        "categoria": CAT,
        "lhs": _throughput_ethernet,
        "rhs": lambda: Fraction(1, 10),
        "pasos": ["η = 1/(1+9) = 1/10"],
    },

    "tiempo_ciclo_scada_1": {
        "nombre": "T_ciclo(1, 1) = 1",
        "categoria": CAT,
        "lhs": _tiempo_ciclo_scada,
        "rhs": lambda: Fraction(1),
        "pasos": ["T = 1·1 = 1"],
    },

    # ============================================================
    # SCADA Y HMI
    # ============================================================

    "niveles_scada_len_9": {
        "nombre": "niveles_scada() = 9 elementos",
        "categoria": CAT,
        "lhs": _niveles_scada_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 niveles SCADA"],
    },

    "resolucion_hmi_9": {
        "nombre": "resolucion_hmi(1) = 9",
        "categoria": CAT,
        "lhs": _resolucion_hmi,
        "rhs": lambda: Fraction(9),
        "pasos": ["R = 9^1 = 9"],
    },

    "zonas_hmi_len_9": {
        "nombre": "zonas_hmi() = 9 elementos",
        "categoria": CAT,
        "lhs": _zonas_hmi_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 zonas HMI"],
    },

    # ============================================================
    # ROBÓTICA INDUSTRIAL
    # ============================================================

    "gdl_max_9_valor": {
        "nombre": "grados_libertad_max() = 9",
        "categoria": CAT,
        "lhs": _gdl_max,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 GDL"],
    },

    "estaciones_manufactura_len_9": {
        "nombre": "estaciones_manufactura() = 9",
        "categoria": CAT,
        "lhs": _estaciones_manufactura_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 estaciones"],
    },

    "throughput_celula_9": {
        "nombre": "throughput_celula(1) = 9",
        "categoria": CAT,
        "lhs": _throughput_celula,
        "rhs": lambda: Fraction(9),
        "pasos": ["Th = 9/T_ciclo = 9"],
    },

    # ============================================================
    # INDUSTRIA 4.0
    # ============================================================

    "tecnologias_len_9": {
        "nombre": "tecnologias_industria_4_0() = 9",
        "categoria": CAT,
        "lhs": _tecnologias_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 tecnologías"],
    },

    "dispositivos_len_9": {
        "nombre": "tipos_dispositivos_iiot() = 9",
        "categoria": CAT,
        "lhs": _dispositivos_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 dispositivos"],
    },

    "gemelo_digital_2": {
        "nombre": "gemelo_digital(1, 1) = 2",
        "categoria": CAT,
        "lhs": _gemelo_digital,
        "rhs": lambda: Fraction(2),
        "pasos": ["GD = 1+1 = 2"],
    },

    "latencia_iiot_canon": {
        "nombre": "latencia_iiot(1) = 1/342",
        "categoria": CAT,
        "lhs": _latencia_iiot,
        "rhs": lambda: Fraction(1, 342),
        "pasos": ["t = 1/342"],
    },

    # ============================================================
    # ECUACIÓN DIFERENCIAL Y ESTABILIDAD
    # ============================================================

    "ecuacion_diferencial_8_9": {
        "nombre": "y(0) = 8/9",
        "categoria": CAT,
        "lhs": _ecuacion_diferencial,
        "rhs": lambda: Fraction(8, 9),
        "pasos": [
            "cos9(0) = 8/9",
            "y(0) = y0·cos9(0) = 1·(8/9) = 8/9",
        ],
    },

    "es_estable_true": {
        "nombre": "es_estable([1,1]) = True",
        "categoria": CAT,
        "lhs": _es_estable,
        "rhs": lambda: Fraction(1),
        "pasos": ["Coeficientes mismo signo"],
    },

    "matriz_pid_dim_2": {
        "nombre": "matriz_pid es 2×2",
        "categoria": CAT,
        "lhs": _matriz_pid_dim,
        "rhs": lambda: Fraction(2),
        "pasos": ["Matriz 2×2"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_360_grados_calculo": {
        "nombre": "Retícula de cálculo ≠ 360°",
        "categoria": CAT,
        "lhs": lambda: Fraction(36),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa retícula de 36° para CÁLCULOS",
            "NO usa 360° euclidiano",
            "Nota: 360 SÍ puede aparecer en strings o referencias",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_cero_absoluto": {
        "nombre": "CERO_9 ≠ 0",
        "categoria": CAT,
        "lhs": _cero_9_1,
        "rhs": lambda: Fraction(0),
        "pasos": [
            "El canon usa CERO_9 = 1",
            "NO usa cero absoluto",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_AUTOMATIZACION", "CAT"]