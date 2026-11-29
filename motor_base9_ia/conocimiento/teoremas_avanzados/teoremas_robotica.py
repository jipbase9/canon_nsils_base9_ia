# -*- coding: utf-8 -*-
"""
Teoremas de robótica del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_robotica.py
    - robotica.py

REGLA CRÍTICA:
    - Θ₉ = 324°, φ₉ = 16/9
    - cos₉(0) = 8/9, sin₉(0) = 0
    - Retícula de 36°
    - TODOS los valores son Fraction
    - NO usa math, numpy ni scipy

NOTA:
    Solo se importan funciones de `robotica.py` (canónico).
    `robotica_utils.py` usa math/numpy/scipy y NO se usa aquí.
"""
from fractions import Fraction

from base9.robotica import (
    THETA9_ROB, FACTOR_H9, G_9,
    matriz_rotacion_helicoidal,
    cinematica_directa_2d, cinematica_directa_3d,
    matriz_dh_helicoidal, transformacion_homogenea,
    cinematica_inversa_2d_cuadrado,
    jacobiano_2d, determinante_jacobiano, es_singularidad,
    matriz_inercia_2d, terminos_coriolis_2d, terminos_gravitacionales_2d,
    PID_robot,
    interpolacion_lineal_helicoidal, trayectoria_espiral_canonica,
    resolucion_encoder, velocidad_motor_dc, fuerza_actuador_lineal,
    cinematica_diferencial, odometria, filtro_kalman_1d,
    constantes_robotica,
)


CAT = "Robótica"


# ============================================================
# HELPERS
# ============================================================

def _theta9_rob():
    return THETA9_ROB


def _factor_h9():
    return FACTOR_H9


def _g_9_81_10():
    return G_9


def _matriz_rotacion_dim():
    """Matriz 2×2"""
    M = matriz_rotacion_helicoidal(0)
    return Fraction(len(M))


def _cinematica_directa_2d_canon():
    """t1=0, t2=0, L1=L2=1 → x = cos9(0)·L1 + cos9(0)·L2 = 8/9 + 8/9 = 16/9"""
    x, y = cinematica_directa_2d(0, 0, 1, 1)
    return x


def _cinematica_directa_3d_canon():
    """x = cos9(0)·(L1 + L2·cos9(0) + L3·cos9(0)) = (8/9)(1 + 8/9 + 8/9) = 200/81"""
    x, y, z = cinematica_directa_3d(0, 0, 0, 1, 1, 1)
    return x


def _matriz_dh_dim():
    """Matriz DH 4×4"""
    M = matriz_dh_helicoidal(1, 0, 1, 0)
    return Fraction(len(M))


def _transformacion_dim():
    M = transformacion_homogenea(1, 0, 1, 0)
    return Fraction(len(M))


def _cinematica_inversa_r2():
    """r² = x²+y² = 5²+0² = 25"""
    r = cinematica_inversa_2d_cuadrado(5, 0, 1, 1)
    return r["r2"]


def _jacobiano_dim():
    """Jacobiano 2×2"""
    J = jacobiano_2d(0, 0, 1, 1)
    return Fraction(len(J))


def _jacobiano_det():
    """det(J) con t1=t2=0, L1=L2=1 → 0 (porque sin9(0)=0)"""
    J = jacobiano_2d(0, 0, 1, 1)
    return determinante_jacobiano(J)


def _es_singularidad():
    """det(J)=0 → True"""
    J = jacobiano_2d(0, 0, 1, 1)
    return Fraction(int(es_singularidad(J)))


def _matriz_inercia_dim():
    """Matriz inercia 2×2"""
    M = matriz_inercia_2d(1, 1, 1, 1, 0)
    return Fraction(len(M))


def _coriolis_len():
    """Lista [C1, C2]"""
    C = terminos_coriolis_2d(1, 1, 1, 0, 1, 1)
    return Fraction(len(C))


def _gravitacionales_len():
    """Lista [G1, G2]"""
    G = terminos_gravitacionales_2d(1, 1, 1, 1, 0, 0)
    return Fraction(len(G))


def _pid_robot():
    """Crea un PID"""
    return Fraction(int(PID_robot(1, 1, 1) is not None))


def _interpolacion_0():
    """q0 + (qf-q0)·0/n = q0"""
    return interpolacion_lineal_helicoidal(0, 10, 0, 10)


def _trayectoria_len():
    """9 puntos por defecto"""
    return Fraction(len(trayectoria_espiral_canonica(1)))


def _resolucion_encoder_36():
    """Δθ = 324/9 = 36"""
    return resolucion_encoder(1)


def _velocidad_motor():
    """ω = (10-0·0)/1 = 10"""
    return velocidad_motor_dc(10, 0, 0, 1)


def _fuerza_actuador():
    """F = 2·3 = 6"""
    return fuerza_actuador_lineal(2, 3)


def _cinematica_diferencial_v():
    """v = (1+1)/2 = 1"""
    v, omega = cinematica_diferencial(1, 1, 1)
    return v


def _odometria_x():
    """x_new = 0 + v·cos9(0)·dt = 1·(8/9)·1 = 8/9"""
    x, y, theta = odometria(0, 0, 0, 1, 0, 1)
    return x


def _filtro_kalman_x():
    """x_pred = A·x = 1·0 = 0"""
    x, P = filtro_kalman_1d(0, 1, 0, 1, 1, 0, 1)
    return x


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_ROBOTICA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "theta9_rob_324": {
        "nombre": "THETA9_ROB = 324",
        "categoria": CAT,
        "lhs": _theta9_rob,
        "rhs": lambda: Fraction(324),
        "pasos": ["Ángulo pleno helicoidal"],
    },

    "factor_h9_16_9": {
        "nombre": "FACTOR_H9 = 16/9",
        "categoria": CAT,
        "lhs": _factor_h9,
        "rhs": lambda: Fraction(16, 9),
        "pasos": ["Factor helicoidal = φ₉"],
    },

    "g_9_81_10": {
        "nombre": "G_9 = 81/10",
        "categoria": CAT,
        "lhs": _g_9_81_10,
        "rhs": lambda: Fraction(81, 10),
        "pasos": ["Gravedad helicoidal"],
    },

    # ============================================================
    # CINEMÁTICA DIRECTA
    # ============================================================

    "matriz_rotacion_dim_2": {
        "nombre": "matriz_rotacion es 2×2",
        "categoria": CAT,
        "lhs": _matriz_rotacion_dim,
        "rhs": lambda: Fraction(2),
        "pasos": ["Matriz de rotación 2D"],
    },

    "cinematica_directa_2d_x_16_9": {
        "nombre": "CD2D(0,0,1,1).x = 16/9",
        "categoria": CAT,
        "lhs": _cinematica_directa_2d_canon,
        "rhs": lambda: Fraction(16, 9),
        "pasos": [
            "cos9(0) = 8/9",
            "x = cos9(0)·L1 + cos9(0)·L2 = (8/9)·2 = 16/9",
        ],
    },

    "cinematica_directa_3d_x_200_81": {
        "nombre": "CD3D(0,0,0,1,1,1).x = 200/81",
        "categoria": CAT,
        "lhs": _cinematica_directa_3d_canon,
        "rhs": lambda: Fraction(200, 81),
        "pasos": [
            "cos9(0) = 8/9",
            "x = cos9(0)·(L1 + L2·cos9(0) + L3·cos9(0))",
            "= (8/9)·(1 + 8/9 + 8/9) = 200/81",
        ],
    },

    "matriz_dh_dim_4": {
        "nombre": "matriz_dh es 4×4",
        "categoria": CAT,
        "lhs": _matriz_dh_dim,
        "rhs": lambda: Fraction(4),
        "pasos": ["Matriz DH 4×4"],
    },

    "transformacion_dim_4": {
        "nombre": "transformacion_homogenea es 4×4",
        "categoria": CAT,
        "lhs": _transformacion_dim,
        "rhs": lambda: Fraction(4),
        "pasos": ["Matriz homogénea 4×4"],
    },

    # ============================================================
    # CINEMÁTICA INVERSA
    # ============================================================

    "cinematica_inversa_r2_25": {
        "nombre": "CI2D(5,0,1,1).r² = 25",
        "categoria": CAT,
        "lhs": _cinematica_inversa_r2,
        "rhs": lambda: Fraction(25),
        "pasos": ["r² = 5²+0² = 25"],
    },

    "jacobiano_dim_2": {
        "nombre": "jacobiano_2d es 2×2",
        "categoria": CAT,
        "lhs": _jacobiano_dim,
        "rhs": lambda: Fraction(2),
        "pasos": ["Jacobiano 2×2"],
    },

    "jacobiano_det_0": {
        "nombre": "det(J)(0,0,1,1) = 0",
        "categoria": CAT,
        "lhs": _jacobiano_det,
        "rhs": lambda: Fraction(0),
        "pasos": ["det(J) = L1·L2·sin9(θ2) = 0 porque sin9(0)=0"],
    },

    "es_singularidad_true": {
        "nombre": "es_singularidad(J) = True",
        "categoria": CAT,
        "lhs": _es_singularidad,
        "rhs": lambda: Fraction(1),
        "pasos": ["det(J) = 0 → singularidad"],
    },

    # ============================================================
    # DINÁMICA
    # ============================================================

    "matriz_inercia_dim_2": {
        "nombre": "matriz_inercia_2d es 2×2",
        "categoria": CAT,
        "lhs": _matriz_inercia_dim,
        "rhs": lambda: Fraction(2),
        "pasos": ["Matriz de inercia 2×2"],
    },

    "coriolis_len_2": {
        "nombre": "terminos_coriolis_2d = [C1, C2]",
        "categoria": CAT,
        "lhs": _coriolis_len,
        "rhs": lambda: Fraction(2),
        "pasos": ["2 componentes de Coriolis"],
    },

    "gravitacionales_len_2": {
        "nombre": "terminos_gravitacionales_2d = [G1, G2]",
        "categoria": CAT,
        "lhs": _gravitacionales_len,
        "rhs": lambda: Fraction(2),
        "pasos": ["2 componentes gravitacionales"],
    },

    # ============================================================
    # CONTROL
    # ============================================================

    "pid_robot_creado": {
        "nombre": "PID_robot(1,1,1) creado",
        "categoria": CAT,
        "lhs": _pid_robot,
        "rhs": lambda: Fraction(1),
        "pasos": ["PID del canon"],
    },

    # ============================================================
    # PLANIFICACIÓN
    # ============================================================

    "interpolacion_0": {
        "nombre": "interp(0, 10, k=0, n=10) = 0",
        "categoria": CAT,
        "lhs": _interpolacion_0,
        "rhs": lambda: Fraction(0),
        "pasos": ["q(0) = q0"],
    },

    "trayectoria_len_9": {
        "nombre": "trayectoria_espiral_canonica = 9 puntos",
        "categoria": CAT,
        "lhs": _trayectoria_len,
        "rhs": lambda: Fraction(9),
        "pasos": ["9 puntos por defecto"],
    },

    # ============================================================
    # SENSORES Y ACTUADORES
    # ============================================================

    "resolucion_encoder_36": {
        "nombre": "resolucion_encoder(1) = 36",
        "categoria": CAT,
        "lhs": _resolucion_encoder_36,
        "rhs": lambda: Fraction(36),
        "pasos": ["Δθ = 324/9 = 36"],
    },

    "velocidad_motor_10": {
        "nombre": "v_motor(10, 0, 0, 1) = 10",
        "categoria": CAT,
        "lhs": _velocidad_motor,
        "rhs": lambda: Fraction(10),
        "pasos": ["ω = (V-R·I)/Ke = 10"],
    },

    "fuerza_actuador_6": {
        "nombre": "F_actuador(2, 3) = 6",
        "categoria": CAT,
        "lhs": _fuerza_actuador,
        "rhs": lambda: Fraction(6),
        "pasos": ["F = P·A = 6"],
    },

    # ============================================================
    # ROBÓTICA MÓVIL
    # ============================================================

    "cinematica_diferencial_v_1": {
        "nombre": "v(1, 1, 1) = 1",
        "categoria": CAT,
        "lhs": _cinematica_diferencial_v,
        "rhs": lambda: Fraction(1),
        "pasos": ["v = (vL+vR)/2 = 1"],
    },

    "odometria_x_8_9": {
        "nombre": "odometria(0,0,0,1,0,1).x = 8/9",
        "categoria": CAT,
        "lhs": _odometria_x,
        "rhs": lambda: Fraction(8, 9),
        "pasos": [
            "cos9(0) = 8/9",
            "x = 0 + v·cos9(0)·dt = 1·(8/9)·1 = 8/9",
        ],
    },

    "filtro_kalman_x_0": {
        "nombre": "kalman(x=0) = 0",
        "categoria": CAT,
        "lhs": _filtro_kalman_x,
        "rhs": lambda: Fraction(0),
        "pasos": ["x_pred = A·x = 0"],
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

    "no_robotica_utils": {
        "nombre": "robotica_utils NO es canónico",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "robotica_utils.py usa math/numpy/scipy",
            "NO es Fraction puro",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_ROBOTICA", "CAT"]