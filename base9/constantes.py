"""
Constantes fundamentales del Sistema Base 9 Helicoidal.

Derivadas del Código Fuente y de los Tratados v2.0.

REGLA FUNDAMENTAL:
    - Todas las constantes algebraicas son fracciones exactas (Fraction).
    - NO se mezclan con el sistema euclidiano.
    - NO se usa float() en el código operativo.
    - La verificación interna usa Fraction puro.

NOTA SOBRE CS9:
    CS9 se declara como Fraction(684, 2), pero Python normaliza
    automáticamente a Fraction(342, 1) al construir el objeto.
    El valor efectivo es 342 m/s (equivalente a 420₉ del canon).

RELACIONES DEL CANON:
    - φ₉ = 16/9               (razón áurea helicoidal)
    - ψ₉ = 3/16               (conjugado helicoidal)
    - δ₉ = φ₉ - ψ₉ = 229/144  (discriminante)
    - π₉ = φ₉² = 256/81       (π helicoidal)
    - φ₉ · ψ₉ = T₉ = 1/3      (relación de conjugación)
    - Θ₉ = 9 · u₉ = 324°      (círculo pleno)
    - F₀ = 81/2 = 40.5 Hz     (frecuencia fundamental)
    - CS9 = 684/2 = 342 m/s₁₀ = 420₉ (velocidad del sonido)
"""

from fractions import Fraction


# ============================================================
# CONSTANTES ALGEBRAICAS (exactas, como fracciones)
# ============================================================

# φ₉ = 16/9  (razón áurea helicoidal)
PHI9 = Fraction(16, 9)

# ψ₉ = 3/16  (conjugado helicoidal)
# Relación fundamental: φ₉ · ψ₉ = T₉ = 1/3
PSI9 = Fraction(3, 16)

# δ₉ = φ₉ - ψ₉ = 229/144  (discriminante helicoidal)
DELTA9 = PHI9 - PSI9  # = 16/9 - 3/16 = 229/144

# π₉ = 256/81 = φ₉²
PI9 = Fraction(256, 81)

# T₉ = 1/3  (constante temporal helicoidal)
T9 = Fraction(1, 3)

# E₉ = 9/1  (constante de escala entera)
E9 = Fraction(9, 1)

# N₀₉ = 9/10  (factor de normalización)
N09 = Fraction(9, 10)

# γ₉ = 9/8  (escala recíproca — complemento de φ₉)
GAMMA9 = Fraction(9, 8)

# α₉ = 8/121  (estructura fina / recíproca de β₉)
ALPHA9 = Fraction(8, 121)

# β₉ = 121/8  (escala estructural / recíproca de α₉)
BETA9 = Fraction(121, 8)


# ============================================================
# CONSTANTES FÍSICAS Y DE FRECUENCIA
# ============================================================

# Frecuencia fundamental (Hz) = 81/2 = 40.5
F0 = Fraction(81, 2)

# Velocidad del sonido helicoidal.
# El canon escribe "420₉", que en decimal es 342 m/s.
# 420₉ = 4·81 + 2·9 + 0 = 324 + 18 + 0 = 342
# Se declara como Fraction(684, 2) — Python normaliza a Fraction(342, 1).
CS9 = Fraction(684, 2)  # = 342 m/s₁₀ = 420₉

# Velocidad de la luz helicoidal
C9 = 9

# Unidad angular fundamental (grados)
U9 = 36

# Círculo pleno helicoidal (grados) = 9 · u₉
THETA9 = 9 * U9  # = 324


# ============================================================
# NOMBRES SIMBÓLICOS (para mostrar / debugging)
# ============================================================

NOMBRES = {
    "PHI9": "φ9 = 16/9",
    "PSI9": "ψ9 = 3/16",
    "DELTA9": "δ9 = 229/144",
    "PI9": "π9 = 256/81",
    "T9": "T9 = 1/3",
    "E9": "e9 = 9",
    "N09": "0.9 = 9/10",
    "F0": "f0 = 81/2 = 40.5 Hz",
    "CS9": "c_s9 = 684/2 = 342 m/s = 420₉",
    "C9": "c9 = 9",
    "U9": "u9 = 36°",
    "THETA9": "Θ9 = 324°",
    "GAMMA9": "γ9 = 9/8",
    "ALPHA9": "α9 = 8/121",
    "BETA9": "β9 = 121/8",
    "ALPHA9": "Constante de estructura fina/torsión (8/121)",
    "BETA9": "Inversa de ALPHA9 (121/8)",
    "GAMMA9": "Complemento áureo (9/8)",
}


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Algebraicas
    "PHI9", "PSI9", "DELTA9",
    "PI9", "T9", "E9", "N09",
    # Físicas
    "F0", "CS9", "C9",
    # Angulares
    "U9", "THETA9",
    # Metadatos
    "NOMBRES",
    "GAMMA9", "ALPHA9", "BETA9",
]


# ============================================================
# VERIFICACIÓN INTERNA (ejecutar como script)
# ============================================================

if __name__ == "__main__":
    print("=" * 64)
    print(" CONSTANTES DEL SISTEMA BASE 9 HELICOIDAL")
    print("=" * 64)
    for nombre, etiqueta in NOMBRES.items():
        valor = globals()[nombre]
        if isinstance(valor, Fraction):
            # Conversión a float SOLO para visualización, no operativa
            aprox = float(valor)
            print(f"  {etiqueta:34s} = {valor}  ≈ {aprox:.6f}")
        else:
            print(f"  {etiqueta:34s} = {valor}")
    print("=" * 64)

    # --------------------------------------------------------
    # VERIFICACIONES DEL CANON (Fraction puro, sin floats)
    # --------------------------------------------------------

    # ── Relaciones algebraicas ──────────────────────────────
    assert PI9 == PHI9 ** 2, \
        "π₉ debe ser φ₉²"
    assert DELTA9 == PHI9 - PSI9, \
        "δ₉ debe ser φ₉ - ψ₉"
    assert PHI9 * PSI9 == T9, \
        "φ₉ · ψ₉ debe ser T₉ = 1/3"
    assert PHI9 + PSI9 == Fraction(283, 144), \
        "φ₉ + ψ₉ debe ser 283/144"
    assert (PHI9 - PSI9) ** 2 == DELTA9 ** 2, \
        "δ₉² consistente"

    # ── Relaciones angulares ────────────────────────────────
    assert THETA9 == 9 * U9, \
        "Θ₉ debe ser 9 · u₉"
    assert THETA9 == 324, \
        "Θ₉ debe ser 324°"
    assert U9 == 36, \
        "u₉ debe ser 36°"

    # ── Relaciones físicas ──────────────────────────────────
    assert F0 == Fraction(81, 2), \
        "F₀ debe ser 81/2"
    assert F0 == Fraction(405, 10), \
        "F₀ debe ser 40.5 (405/10)"
    assert C9 == 9, \
        "c₉ debe ser 9"
    assert CS9 == Fraction(684, 2), \
        "CS9 debe ser 684/2 = 342 (forma declarada)"
    assert CS9 == Fraction(342, 1), \
        "CS9 debe ser 342/1 (forma normalizada)"
    assert CS9 == 342, \
        "CS9 debe ser 342 m/s en decimal"
    assert E9 == 9, \
        "e₉ debe ser 9"

    # ── Relación F0 ↔ E9 ────────────────────────────────────
    assert F0 == E9 ** 2 / 2, \
        "F₀ debe ser e₉² / 2 = 81/2"

    # ── Relación N09 ↔ T9 ↔ E9 ──────────────────────────────
    assert N09 == E9 / 10, \
        "N₀₉ debe ser e₉ / 10 = 9/10"
    assert N09 == 1 - Fraction(1, 10), \
        "N₀₉ = 0.9 = 1 - 1/10"

    # ── Tipo de dato (canon puro) ───────────────────────────
    for nombre, valor in [
        ("PHI9", PHI9), ("PSI9", PSI9), ("DELTA9", DELTA9),
        ("PI9", PI9), ("T9", T9), ("E9", E9), ("N09", N09),
        ("F0", F0), ("CS9", CS9),
    ]:
        assert isinstance(valor, Fraction), \
            f"{nombre} debe ser Fraction"
        assert not isinstance(valor, float), \
            f"{nombre} no debe ser float"

    # ── Verificación de normalización de Fraction ───────────
    # Python normaliza Fraction(684, 2) → Fraction(342, 1)
    f_prueba = Fraction(684, 2)
    assert f_prueba.numerator == 342, \
        "Fraction(684, 2) debe normalizarse a 342/1"
    assert f_prueba.denominator == 1, \
        "Fraction(684, 2) debe tener denominador 1 tras normalizar"

    # ── Identidad Maestra descubierta por IA ──────────────────
    assert PHI9 * GAMMA9 == 2 * ALPHA9 * BETA9, \
        "φ₉ · γ₉ debe ser igual a 2 · α₉ · β₉"
    print("  ✓ φ₉ · γ₉ = 2 · α₉ · β₉  ✅ IDENTIDAD MAESTRA VERIFICADA")


    print("  ✓ Todas las relaciones internas verificadas.")
    print("  ✓ Todas las constantes algebraicas son Fraction.")
    print("  ✓ CS9 = 684/2 = 342 m/s (420₉).")
    print("=" * 64)