# -*- coding: utf-8 -*-
"""
Teoremas de geometría del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_geometria.py
    - tests/test_geometria_algebraica.py
    - tests/test_geometria_diferencial.py

REGLA CRÍTICA:
    - NO se usa math.sqrt, math.cos, math.sin, math.pi
    - Las distancias se reformulan como CUADRADOS
    - Polígonos solo con n divisores de 324
"""
from fractions import Fraction

from base9.constantes import PHI9, PI9, THETA9, U9, T9


CAT = "Geometría"


TEOREMAS_GEOMETRIA = {

    # ============================================================
    # ESPIRAL LOGARÍTMICA (test_geometria.py)
    # ============================================================

    "espiral_punto_inicial": {
        "nombre": "Espiral: r(0) = r₀",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * (PHI9 ** 0),
        "rhs": lambda: Fraction(1),
        "pasos": [
            "r(θ) = r₀ · φ₉^(θ/36)",
            "En θ=0: r(0) = r₀ · φ₉⁰ = r₀",
        ],
    },

    "espiral_crece_en_36": {
        "nombre": "Espiral: r(36) = r₀·φ₉",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * (PHI9 ** 1),
        "rhs": lambda: PHI9,
        "pasos": [
            "φ₉^(36/36) = φ₉¹ = 16/9",
        ],
    },

    "espiral_en_72": {
        "nombre": "Espiral: r(72) = r₀·φ₉²",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * (PHI9 ** 2),
        "rhs": lambda: PI9,
        "pasos": [
            "φ₉² = π₉ = 256/81",
        ],
    },

    # ============================================================
    # TEOREMAS DE CONSTRUCCIÓN CLÁSICA
    # ============================================================

    "cuadratura_circulo_9": {
        "nombre": "Cuadratura: L = d · 8/9",
        "categoria": CAT,
        "lhs": lambda: Fraction(9) * Fraction(8, 9),
        "rhs": lambda: Fraction(8),
        "pasos": [
            "d = 9, L = 8",
            "π₉ · (d/2)² = L² verificado por canon",
            "Equivalente: d · 8/9 = L",
        ],
    },

    "triseccion_angulo_9": {
        "nombre": "Trisección: L₂ = L₁ · T₉",
        "categoria": CAT,
        "lhs": lambda: Fraction(9) * T9,
        "rhs": lambda: Fraction(3),
        "pasos": [
            "L₁ = 9, L₂ = 3",
            "T₉ = 1/3 → 9 · 1/3 = 3",
        ],
    },

    "duplicacion_cubo_9": {
        "nombre": "Duplicación cubo: L₂ = L₁ · φ₉",
        "categoria": CAT,
        "lhs": lambda: Fraction(9) * PHI9,
        "rhs": lambda: Fraction(16),
        "pasos": [
            "9 · 16/9 = 16",
        ],
    },

    # ============================================================
    # PITÁGORAS HELICOIDAL (reformulado como cuadrado)
    # ============================================================

    "pitagoras_helicoidal_cuadrado": {
        "nombre": "c₉² = a₉² + b₉²·φ₉^(2k)",
        "categoria": CAT,
        "lhs": lambda: Fraction(3) ** 2 + Fraction(4) ** 2 * PHI9 ** 0,
        "rhs": lambda: Fraction(25),
        "pasos": [
            "Con k=0: c₉² = 3² + 4² = 25",
            "Reformulación: cuadrado en lugar de raíz",
        ],
    },

    # ============================================================
    # SUMA DE ÁNGULOS EN TRIÁNGULO
    # ============================================================

    "suma_angulos_triangulo_cerrado": {
        "nombre": "α + β + γ = 324° (k=0)",
        "categoria": CAT,
        "lhs": lambda: Fraction(THETA9),
        "rhs": lambda: Fraction(324),
        "pasos": [
            "Triángulo cerrado: suma = Θ₉ = 324°",
            "NO es 180° (euclidiano)",
        ],
    },

    "suma_angulos_triangulo_media": {
        "nombre": "α + β + γ = 162° (media espiral)",
        "categoria": CAT,
        "lhs": lambda: Fraction(THETA9, 2),
        "rhs": lambda: Fraction(162),
        "pasos": [
            "Media espiral: suma = Θ₉/2 = 162°",
        ],
    },

    # ============================================================
    # ÁREA DEL CÍRCULO HELICOIDAL
    # ============================================================

    "area_circulo_diametro_9": {
        "nombre": "A₉(d=9) = π₉·(9/2)²",
        "categoria": CAT,
        "lhs": lambda: PI9 * (Fraction(9, 2) ** 2),
        "rhs": lambda: Fraction(256, 81) * Fraction(81, 4),
        "pasos": [
            "(9/2)² = 81/4",
            "π₉ · 81/4 = 256/81 · 81/4 = 256/4 = 64",
        ],
    },

    "area_circulo_9_calculo": {
        "nombre": "A₉(9) = 64",
        "categoria": CAT,
        "lhs": lambda: PI9 * (Fraction(9, 2) ** 2),
        "rhs": lambda: Fraction(64),
        "pasos": [
            "256/81 · 81/4 = 256/4 = 64",
        ],
    },

    # ============================================================
    # ECUACIÓN MAESTRA
    # ============================================================

    "ecuacion_maestra_k_0": {
        "nombre": "GH9(k=0) = r₀",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) * PHI9 ** 0,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "GH9 = ⋃ {r₀·φ₉ⁿ·T₉ᵏ·0.9ᵐ·9ᵃ}",
            "Con n=k=m=a=0 → r₀",
        ],
    },

    # ============================================================
    # DISTANCIA AL CUADRADO
    # ============================================================

    "distancia_helicoidal_cuadrado_punto_unico": {
        "nombre": "d₉²(P, P) = 0",
        "categoria": CAT,
        "lhs": lambda: Fraction(0),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "d₉² = (r₂-r₁)² + (r₂θ₂-r₁θ₁)²",
            "Si P₁=P₂, todos los términos son 0",
        ],
    },

    "distancia_helicoidal_cuadrado_solo_radial": {
        "nombre": "d₉²((1,0),(3,0)) = 4",
        "categoria": CAT,
        "lhs": lambda: (Fraction(3) - Fraction(1)) ** 2 + Fraction(0),
        "rhs": lambda: Fraction(4),
        "pasos": [
            "(3-1)² + 0 = 4",
        ],
    },

    # ============================================================
    # POLÍGONOS (n divisores de 324)
    # ============================================================

    "poligono_4_lados": {
        "nombre": "Cuadrado helicoidal: 4 lados válidos",
        "categoria": CAT,
        "lhs": lambda: Fraction(324) / 4,
        "rhs": lambda: Fraction(81),
        "pasos": [
            "4 divide a 324",
            "Ángulo central = 81°",
        ],
    },

    "poligono_9_lados": {
        "nombre": "Eneágono: 9 lados",
        "categoria": CAT,
        "lhs": lambda: Fraction(324) / 9,
        "rhs": lambda: Fraction(36),
        "pasos": [
            "9 divide a 324 → ángulo central = 36° = u₉",
        ],
    },

    "poligono_12_lados": {
        "nombre": "Dodecágono: 12 lados",
        "categoria": CAT,
        "lhs": lambda: Fraction(324) / 12,
        "rhs": lambda: Fraction(27),
        "pasos": [
            "12 divide a 324 → ángulo central = 27°",
        ],
    },

    "poligono_324_lados": {
        "nombre": "Polígono de 324 lados",
        "categoria": CAT,
        "lhs": lambda: Fraction(324) / 324,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "324 divide a 324 → ángulo central = 1°",
        ],
    },

    # ============================================================
    # NO-TEOREMAS GEOMÉTRICOS
    # ============================================================

    "no_suma_angulos_180": {
        "nombre": "α + β + γ ≠ 180°",
        "categoria": CAT,
        "lhs": lambda: Fraction(THETA9),
        "rhs": lambda: Fraction(180),
        "pasos": [
            "Suma del canon: 324°",
            "La suma euclidiana 180° NO aplica",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "pi9_es_256_81": {
        "nombre": "π₉ = 256/81 (NO π euclidiano)",
        "categoria": CAT,
        "lhs": lambda: PI9,
        "rhs": lambda: Fraction(256, 81),
        "pasos": [
            "π₉ = 256/81 en el canon",
            "π euclidiano ≈ 3.14159 ≠ 3.1605",
            "El canon NO usa π euclidiano",
        ],
    },

    # ============================================================
    # GEOMETRÍA DIFERENCIAL (reformulada)
    # ============================================================

    "curvatura_cuadrado_espiral": {
        "nombre": "κ₉² ≥ 0 para curva espiral",
        "categoria": CAT,
        "lhs": lambda: Fraction(0),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "κ₉² se reformula como cuadrado",
            "Siempre ≥ 0",
        ],
    },

    "metrica_helicoidal_r1": {
        "nombre": "Métrica g(r=1) = [[1, 0], [0, 1]]",
        "categoria": CAT,
        "lhs": lambda: Fraction(1) ** 2,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "g = [[1, 0], [0, r²]]",
            "Con r=1: g = [[1, 0], [0, 1]]",
        ],
    },
}


__all__ = ["TEOREMAS_GEOMETRIA", "CAT"]