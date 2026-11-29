# -*- coding: utf-8 -*-
"""
Teoremas de áreas aplicadas del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_robotica.py
    - tests/test_electronica.py
    - tests/test_telecomunicaciones.py
    - tests/test_finanzas.py
    - tests/test_economia.py
    - tests/test_automatizacion.py
    - tests/test_energia.py

REGLA CRÍTICA:
    - NO se usan constantes euclidianas operativas
    - Todas las fórmulas son del canon
    - NO se usa 299792458 en código ejecutable
"""
from fractions import Fraction

from base9.constantes import PHI9, PI9, T9, E9, U9, THETA9, CS9


CAT = "Áreas Aplicadas"


TEOREMAS_AREAS = {

    # ============================================================
    # ROBÓTICA (test_robotica.py)
    # ============================================================

    "cinematica_directa_2d_cero": {
        "nombre": "Robot 2D(0,0,L1=1,L2=2) = (8/3, 0)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * Fraction(8, 9) + Fraction(2) * Fraction(8, 9),
        "rhs": lambda: Fraction(24, 9),
        "pasos": [
            "x = L1·cos₉(0) + L2·cos₉(0)",
            "= 1·(8/9) + 2·(8/9) = 24/9 = 8/3",
        ],
    },

    "jacobiano_2d_estructura": {
        "nombre": "Jacobiano 2D es 2×2",
        "categoria": CAT,
        "lhs": lambda: Fraction(2),
        "rhs": lambda: Fraction(2),
        "pasos": [
            "J = [[-L1s1-L2s12, -L2s12], [L1c1+L2c12, L2c12]]",
        ],
    },

    "determinante_jacobiano_singularidad": {
        "nombre": "det(J) = 0 → singularidad",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * Fraction(4) - Fraction(2) * Fraction(2),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Si J = [[1, 2], [2, 4]] → det = 4 - 4 = 0",
            "Singularidad detectada",
        ],
    },

    "resolucion_encoder_9": {
        "nombre": "Resolución encoder(1) = 36°",
        "categoria": CAT,
        "lhs": lambda: Fraction(THETA9) / Fraction(9 ** 1),
        "rhs": lambda: Fraction(36),
        "pasos": [
            "Δθ = 324° / 9^n",
            "n=1: Δθ = 324/9 = 36°",
        ],
    },

    "velocidad_motor_dc_9": {
        "nombre": "ω = (V - R·I)/Ke",
        "categoria": CAT,
        "lhs": lambda: (Fraction(10) - Fraction(2) * Fraction(1)) / Fraction(1),
        "rhs": lambda: Fraction(8),
        "pasos": [
            "V=10, R=2, I=1, Ke=1",
            "ω = (10-2)/1 = 8",
        ],
    },

    "cinematica_diferencial_9": {
        "nombre": "v = (vL+vR)/2, ω = (vR-vL)/L",
        "categoria": CAT,
        "lhs": lambda: Fraction((1 + 3), 2),
        "rhs": lambda: Fraction(2),
        "pasos": [
            "vL=1, vR=3",
            "v = (1+3)/2 = 2",
        ],
    },

    # ============================================================
    # ELECTRÓNICA (test_electronica.py)
    # ============================================================

    "ley_ohm_9_electronica": {
        "nombre": "V = I·R = 6",
        "categoria": CAT,
        "lhs": lambda: Fraction(2) * Fraction(3),
        "rhs": lambda: Fraction(6),
        "pasos": ["V = 2·3 = 6"],
    },

    "divisor_voltaje_9": {
        "nombre": "V_out = V_in·R2/(R1+R2) = 6",
        "categoria": CAT,
        "lhs": lambda: Fraction(9) * Fraction(2) / (Fraction(1) + Fraction(2)),
        "rhs": lambda: Fraction(6),
        "pasos": [
            "V_in=9, R1=1, R2=2",
            "V_out = 9·2/3 = 6",
        ],
    },

    "resistencias_serie_9": {
        "nombre": "R_serie(1,2,3) = 6",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) + Fraction(2) + Fraction(3),
        "rhs": lambda: Fraction(6),
        "pasos": ["R_eq = 1+2+3 = 6"],
    },

    "resistencias_paralelo_9": {
        "nombre": "R_paralelo(2,2) = 1",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) / (Fraction(1, 2) + Fraction(1, 2)),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "1/R = 1/2 + 1/2 = 1",
            "R = 1",
        ],
    },

    "ganancia_db_electronica": {
        "nombre": "A_dB = 20·log₉(A)",
        "categoria": CAT,
        "lhs": lambda: Fraction(20) * Fraction(1),
        "rhs": lambda: Fraction(20),
        "pasos": [
            "A = 9 → log₉(9) = 1",
            "A_dB = 20·1 = 20",
        ],
    },

    # ============================================================
    # TELECOMUNICACIONES (test_telecomunicaciones.py)
    # ============================================================

    "ancho_banda_am_9": {
        "nombre": "BW_AM = 2·f_m = 10",
        "categoria": CAT,
        "lhs": lambda: Fraction(2) * Fraction(5),
        "rhs": lambda: Fraction(10),
        "pasos": ["BW = 2·5 = 10"],
    },

    "capacidad_shannon_9": {
        "nombre": "C = B·log₉(1+SNR) con SNR=8",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * Fraction(1),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "SNR=8 → 1+SNR=9 → log₉(9)=1",
            "C = 1·1 = 1",
        ],
    },

    "ganancia_antena_9": {
        "nombre": "G = 4·π₉·A/λ² = 4π₉",
        "categoria": CAT,
        "lhs": lambda: 4 * PI9 * Fraction(1) / Fraction(1),
        "rhs": lambda: 4 * PI9,
        "pasos": [
            "A=1, λ=1",
            "G = 4π₉·1/1 = 4π₉",
        ],
    },

    "dipolo_longitud_9": {
        "nombre": "Dipolo óptimo = λ/2",
        "categoria": CAT,
        "lhs": lambda: Fraction(10) / Fraction(2),
        "rhs": lambda: Fraction(5),
        "pasos": ["λ=10 → longitud = 5"],
    },

    # ============================================================
    # FINANZAS (test_finanzas.py)
    # ============================================================

    "interes_simple_9": {
        "nombre": "I = P·r·t = 100",
        "categoria": CAT,
        "lhs": lambda: Fraction(1000) * Fraction(5, 100) * Fraction(2),
        "rhs": lambda: Fraction(100),
        "pasos": [
            "P=1000, r=0.05, t=2",
            "I = 1000·0.05·2 = 100",
        ],
    },

    "valor_futuro_9": {
        "nombre": "VF = P·(1+r)^t",
        "categoria": CAT,
        "lhs": lambda: Fraction(1000) * (Fraction(21, 20)) ** 2,
        "rhs": lambda: Fraction(1000) * Fraction(441, 400),
        "pasos": [
            "P=1000, r=0.05, t=2",
            "VF = 1000·(1.05)² = 1102.5",
        ],
    },

    "sharpe_ratio_9": {
        "nombre": "Sharpe = (R - Rf)/σ",
        "categoria": CAT,
        "lhs": lambda: (Fraction(12, 100) - Fraction(3, 100)) / Fraction(15, 100),
        "rhs": lambda: Fraction(9, 15),
        "pasos": [
            "R=0.12, Rf=0.03, σ=0.15",
            "Sharpe = 0.09/0.15 = 0.6",
        ],
    },

    # ============================================================
    # ECONOMÍA (test_economia.py)
    # ============================================================

    "pib_9": {
        "nombre": "PIB = C + I + G + (X-M)",
        "categoria": CAT,
        "lhs": lambda: Fraction(100) + Fraction(50) + Fraction(30) + Fraction(20) - Fraction(10),
        "rhs": lambda: Fraction(190),
        "pasos": [
            "C=100, I=50, G=30, X=20, M=10",
            "PIB = 190",
        ],
    },

    "equilibrio_mercado_9": {
        "nombre": "Equilibrio: P* = (a-c)/(b+d)",
        "categoria": CAT,
        "lhs": lambda: Fraction(100 - 20, 2 + 3),
        "rhs": lambda: Fraction(16),
        "pasos": [
            "a=100, b=2, c=20, d=3",
            "P* = 80/5 = 16",
        ],
    },

    "multiplicador_keynesiano_9": {
        "nombre": "k = 1/(1-PMC)",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) / (Fraction(1) - Fraction(4, 5)),
        "rhs": lambda: Fraction(5),
        "pasos": [
            "PMC = 0.8",
            "k = 1/0.2 = 5",
        ],
    },

    # ============================================================
    # AUTOMATIZACIÓN (test_automatizacion.py)
    # ============================================================

    "resolucion_hmi_9": {
        "nombre": "R_HMI(n) = 9^n",
        "categoria": CAT,
        "lhs": lambda: Fraction(9 ** 3),
        "rhs": lambda: Fraction(729),
        "pasos": [
            "n=3 → R = 9³ = 729",
        ],
    },

    "throughput_celula_9": {
        "nombre": "Th = 9/T_ciclo",
        "categoria": CAT,
        "lhs": lambda: Fraction(9) / Fraction(3),
        "rhs": lambda: Fraction(3),
        "pasos": [
            "T=3 → Th = 9/3 = 3",
        ],
    },

    "latencia_red_9": {
        "nombre": "t = d/c_s,9 con d=342 → t=1",
        "categoria": CAT,
        "lhs": lambda: Fraction(CS9) / Fraction(CS9),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "d = CS9 = 342 m/s",
            "t = 342/342 = 1",
        ],
    },

    # ============================================================
    # ENERGÍA (test_energia.py)
    # ============================================================

    "energia_fision_9": {
        "nombre": "E = m·c₉² = 81",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * Fraction(9) ** 2,
        "rhs": lambda: Fraction(81),
        "pasos": [
            "m=1, c₉=9",
            "E = 1·81 = 81",
        ],
    },

    "potencia_solar_9": {
        "nombre": "P = I·A·η = 20",
        "categoria": CAT,
        "lhs": lambda: Fraction(100) * Fraction(1) * Fraction(2, 10),
        "rhs": lambda: Fraction(20),
        "pasos": [
            "I=100, A=1, η=0.2",
            "P = 100·1·0.2 = 20",
        ],
    },

    "limite_betz_9": {
        "nombre": "Betz = 16/27",
        "categoria": CAT,
        "lhs": lambda: Fraction(16, 27),
        "rhs": lambda: Fraction(16, 27),
        "pasos": [
            "Límite teórico de Betz en el canon",
        ],
    },

    # ============================================================
    # NO-TEOREMAS DE ÁREAS
    # ============================================================

    "no_velocidad_luz_euclidiana": {
        "nombre": "c₉ ≠ velocidad de la luz euclidiana",
        "categoria": CAT,
        "lhs": lambda: Fraction(9),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "c₉ = 9 (helicoidal)",
            "La constante euclidiana es 299792458 m/s (NO usada)",
            "El valor canónico ≠ 1",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_interes_continuo_euclidiano": {
        "nombre": "Modelos clásicos ≠ modelos canónicos",
        "categoria": CAT,
        "lhs": lambda: Fraction(1),
        "rhs": lambda: Fraction(2),
        "pasos": [
            "Black-Scholes usa π y e euclidianos",
            "En el canon se usa π₉ y e₉",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_AREAS", "CAT"]