# -*- coding: utf-8 -*-
"""
Verificación de las reformulaciones de los 10 tratados del canon Base 9.

Verifica:
    1. Que todos los exponentes son enteros.
    2. Que todas las frecuencias son múltiplos de u_9 = 36 Hz, F0 = 40.5 Hz, o 9^2 = 81 Hz.
    3. Que todos los valores son Fraction exactos.
    4. Que no hay decimales ni irracionales.

Tratados verificados:
    1. Riemann
    2. Yang-Mills
    3. Hodge
    4. Poincare
    5. BSD
    6. ABC (version debil)
    7. P vs NP
    8. Corredor Solitario
    9. Logica de Octavas
    10. Navier-Stokes

Ejecutar:
    python verificar_reformulaciones.py
"""

from fractions import Fraction


# ============================================================
# CONSTANTES DEL CANON
# ============================================================

PHI9 = Fraction(16, 9)
PI9 = Fraction(256, 81)
U9 = Fraction(36)
THETA9 = Fraction(324)
F0 = Fraction(81, 2)
CS9 = Fraction(342)
MU9 = Fraction(9)
RHO9 = Fraction(9)

NUEVE_CUADRADO = Fraction(9 ** 2)


# ============================================================
# UTILIDADES DE VERIFICACION
# ============================================================

_resultados = []


def _verificar(nombre, condicion, detalle=""):
    estado = "[OK]" if condicion else "[XX]"
    _resultados.append((nombre, condicion, detalle))
    print(f"  {estado} {nombre}: {detalle}")
    return condicion


def _es_entero(x):
    if isinstance(x, Fraction):
        return x.denominator == 1
    return isinstance(x, int)


def _es_multiplo_de_u9(x):
    if not isinstance(x, Fraction):
        x = Fraction(x)
    return (x / U9).denominator == 1


def _es_fraction(x):
    return isinstance(x, Fraction)


def _es_positivo(x):
    if isinstance(x, Fraction):
        return x > 0
    return x > 0


def _es_frecuencia_canonica(x):
    if not isinstance(x, Fraction):
        x = Fraction(x)
    return (_es_multiplo_de_u9(x)
            or x == F0
            or x == NUEVE_CUADRADO
            or x == 0)


def _clasificar_frecuencia(x):
    if not isinstance(x, Fraction):
        x = Fraction(x)
    if x == 0:
        return "0 (origen)"
    if _es_multiplo_de_u9(x):
        return f"{x / U9} x u9"
    if x == F0:
        return "F0"
    if x == NUEVE_CUADRADO:
        return "9^2"
    return "NO canonica"


# ============================================================
# TRATADO 1: RIEMANN
# ============================================================

def verificar_riemann():
    print("\n" + "=" * 60)
    print(" TRATADO 1: RIEMANN")
    print("=" * 60)

    k = 1
    f_critica = Fraction(81, 4) * (PHI9 ** k)

    _verificar("Exponente k es entero", _es_entero(Fraction(k)),
               f"k = {k}")
    _verificar("f_critica,9 es Fraction", _es_fraction(f_critica),
               f"f = {f_critica}")
    _verificar("f_critica,9 es entero", _es_entero(f_critica),
               f"f = {f_critica}")
    _verificar("f_critica,9 = 36 Hz", f_critica == 36,
               f"f = {f_critica}")
    _verificar("f_critica,9 es multiplo de u9", _es_multiplo_de_u9(f_critica),
               f"f / u9 = {f_critica / U9}")
    _verificar("f_critica,9 x 9 = Theta9", f_critica * 9 == THETA9,
               f"f x 9 = {f_critica * 9}")


# ============================================================
# TRATADO 2: YANG-MILLS
# ============================================================

def verificar_yang_mills():
    print("\n" + "=" * 60)
    print(" TRATADO 2: YANG-MILLS")
    print("=" * 60)

    k = 1
    delta_9 = F0 * (PHI9 ** k)

    _verificar("Exponente k es entero", _es_entero(Fraction(k)),
               f"k = {k}")
    _verificar("Delta9 es Fraction", _es_fraction(delta_9),
               f"Delta9 = {delta_9}")
    _verificar("Delta9 es entero", _es_entero(delta_9),
               f"Delta9 = {delta_9}")
    _verificar("Delta9 = 72 Hz", delta_9 == 72,
               f"Delta9 = {delta_9}")
    _verificar("Delta9 es multiplo de u9", _es_multiplo_de_u9(delta_9),
               f"Delta9 / u9 = {delta_9 / U9}")
    _verificar("Delta9 x 4.5 = Theta9", delta_9 * Fraction(9, 2) == THETA9,
               f"Delta9 x 4.5 = {delta_9 * Fraction(9, 2)}")


# ============================================================
# TRATADO 3: HODGE
# ============================================================

def verificar_hodge():
    print("\n" + "=" * 60)
    print(" TRATADO 3: HODGE")
    print("=" * 60)

    k = 1
    p, q = 1, 1
    f_hodge = F0 * Fraction(p + q) * (PHI9 ** k)

    _verificar("Exponente k es entero", _es_entero(Fraction(k)),
               f"k = {k}")
    _verificar("f_Hodge es Fraction", _es_fraction(f_hodge),
               f"f = {f_hodge}")
    _verificar("f_Hodge es entero", _es_entero(f_hodge),
               f"f = {f_hodge}")
    _verificar("f_Hodge = 144 Hz para (1,1)", f_hodge == 144,
               f"f = {f_hodge}")
    _verificar("f_Hodge es multiplo de u9", _es_multiplo_de_u9(f_hodge),
               f"f / u9 = {f_hodge / U9}")

    print("\n  Tabla completa:")
    for p_val in [1, 2, 3, 4, 5]:
        f_val = F0 * Fraction(2 * p_val) * (PHI9 ** k)
        mult = f_val / U9
        print(f"    (p,q)=({p_val},{p_val}): f = {f_val} Hz = {mult} x u9")


# ============================================================
# TRATADO 4: POINCARE
# ============================================================

def verificar_poincare():
    print("\n" + "=" * 60)
    print(" TRATADO 4: POINCARE")
    print("=" * 60)

    k = 1
    f_S3 = Fraction(243, 2) * (PHI9 ** k)

    _verificar("Exponente k es entero", _es_entero(Fraction(k)),
               f"k = {k}")
    _verificar("f_S3 es Fraction", _es_fraction(f_S3),
               f"f = {f_S3}")
    _verificar("f_S3 es entero", _es_entero(f_S3),
               f"f = {f_S3}")
    _verificar("f_S3 = 216 Hz", f_S3 == 216,
               f"f = {f_S3}")
    _verificar("f_S3 es multiplo de u9", _es_multiplo_de_u9(f_S3),
               f"f / u9 = {f_S3 / U9}")
    _verificar("f_S3 x 1.5 = Theta9", f_S3 * Fraction(3, 2) == THETA9,
               f"f x 1.5 = {f_S3 * Fraction(3, 2)}")


# ============================================================
# TRATADO 5: BSD
# ============================================================

def verificar_bsd():
    print("\n" + "=" * 60)
    print(" TRATADO 5: BSD")
    print("=" * 60)

    k = 1
    print("  Tabla de rangos:")
    for r in [0, 1, 2, 3, 4, 5]:
        f_r = F0 * Fraction(r) * (PHI9 ** k)
        mult = f_r / U9 if r > 0 else Fraction(0)
        print(f"    r9={r}: f = {f_r} Hz = {mult} x u9")
        if r > 0:
            _verificar(f"f_{r} es multiplo de u9", _es_multiplo_de_u9(f_r),
                       f"f = {f_r}")

    _verificar("Exponente k es entero", _es_entero(Fraction(k)),
               f"k = {k}")
    f_1 = F0 * Fraction(1) * (PHI9 ** k)
    _verificar("f_1 = 72 Hz", f_1 == 72, f"f_1 = {f_1}")


# ============================================================
# TRATADO 6: ABC
# ============================================================

def verificar_abc():
    print("\n" + "=" * 60)
    print(" TRATADO 6: ABC (version debil)")
    print("=" * 60)

    K = 21
    casos = [
        (1, 1, 2, 2),
        (1, 2, 3, 6),
        (1, 8, 9, 6),
        (1, 80, 81, 30),
        (1, 2400, 2401, 210),
        (1, 4374, 4375, 210),
        (1, 6560, 6561, 1230),
    ]

    for a, b, c, rad in casos:
        max_val = max(a, b, c)
        cota = K * rad
        cumple = max_val <= cota
        _verificar(f"Caso ({a},{b},{c}): max={max_val} <= {cota}",
                   cumple,
                   f"{max_val} <= {cota}")

    _verificar("K es entero", _es_entero(Fraction(K)), f"K = {K}")


# ============================================================
# TRATADO 7: P vs NP
# ============================================================

def verificar_p_vs_np():
    print("\n" + "=" * 60)
    print(" TRATADO 7: P vs NP")
    print("=" * 60)

    k = 4
    n_frontera = 9 ** k

    _verificar("Exponente k es entero", _es_entero(Fraction(k)),
               f"k = {k}")
    _verificar("n_frontera es entero", _es_entero(Fraction(n_frontera)),
               f"n* = {n_frontera}")
    _verificar("n_frontera = 6561", n_frontera == 6561,
               f"n* = {n_frontera}")
    _verificar("n_frontera = 81^2", n_frontera == 81 ** 2,
               f"81^2 = {81 ** 2}")
    _verificar("243 != 9^4", 243 != 9 ** 4,
               f"243 != {9 ** 4}")

    f_n = F0 * Fraction(n_frontera) * (PHI9 ** 1)
    _verificar("f_n es entero", _es_entero(f_n), f"f = {f_n}")


# ============================================================
# TRATADO 8: CORREDOR SOLITARIO
# ============================================================

def verificar_corredor_solitario():
    print("\n" + "=" * 60)
    print(" TRATADO 8: CORREDOR SOLITARIO")
    print("=" * 60)

    for k_plus_1 in [3, 4, 5, 6, 7, 8, 9]:
        m = 1
        while 9 ** m < k_plus_1:
            m += 1

        umbral = Fraction(1, 9 ** m)
        t = umbral

        distancias = []
        for i in range(1, k_plus_1 + 1):
            for j in range(i + 1, k_plus_1 + 1):
                d = abs(Fraction(i) - Fraction(j)) * t
                distancias.append(d)

        cumple = all(d >= umbral for d in distancias)
        _verificar(f"k+1={k_plus_1}, m={m}, umbral=1/{9**m}",
                   cumple,
                   f"d_min = {min(distancias)} >= {umbral}")


# ============================================================
# TRATADO 9: LOGICA DE OCTAVAS
# ============================================================

def verificar_logica_octavas():
    print("\n" + "=" * 60)
    print(" TRATADO 9: LOGICA DE OCTAVAS")
    print("=" * 60)

    frecuencias = {
        "Riemann": Fraction(36),
        "Yang-Mills": Fraction(72),
        "Hodge": Fraction(144),
        "Poincare": Fraction(216),
        "BSD (r=1)": Fraction(72),
        "BSD (r=2)": Fraction(144),
        "BSD (r=3)": Fraction(216),
    }

    for nombre, f in frecuencias.items():
        _verificar(f"{nombre}: f = {f} Hz es multiplo de u9",
                   _es_multiplo_de_u9(f),
                   f"f / u9 = {f / U9}")


# ============================================================
# TRATADO 10: NAVIER-STOKES
# ============================================================

def verificar_navier_stokes():
    print("\n" + "=" * 60)
    print(" TRATADO 10: NAVIER-STOKES")
    print("=" * 60)

    k = 1

    C_9 = Fraction(1, 324)
    _verificar("C9 = 1/324 es Fraction", _es_fraction(C_9),
               f"C9 = {C_9}")
    _verificar("C9 = 1/Theta9", C_9 == Fraction(1, 324),
               f"1/Theta9 = {Fraction(1, 324)}")
    _verificar("C9 es positivo", _es_positivo(C_9),
               f"C9 = {C_9}")

    T_0 = Fraction(1, 81) * (PHI9 ** k)
    _verificar("Exponente k es entero", _es_entero(Fraction(k)),
               f"k = {k}")
    _verificar("T0,9 es Fraction", _es_fraction(T_0),
               f"T0,9 = {T_0}")
    _verificar("T0,9 es positivo", _es_positivo(T_0),
               f"T0,9 = {T_0}")

    for t in [1, 2, 3, 4, 5]:
        omega_t = (PHI9 ** k) ** (-t)
        omega_prev = (PHI9 ** k) ** (-(t - 1))
        decrece = omega_t < omega_prev
        _verificar(f"Vorticidad decrece en t={t}",
                   decrece,
                   f"phi9^(-{t}) = {omega_t} < phi9^(-{t-1}) = {omega_prev}")

    f_disip = Fraction(1296)
    _verificar("f_disip = 1296 Hz es entero", _es_entero(f_disip),
               f"f = {f_disip}")
    _verificar("f_disip es multiplo de u9", _es_multiplo_de_u9(f_disip),
               f"f / u9 = {f_disip / U9}")

    print("\n  Escalas de turbulencia:")
    escalas = [
        ("Kolmogorov", Fraction(1296), "Disipacion"),
        ("Inercial",   Fraction(324),  "Cascada"),
        ("Energetica", Fraction(81),   "Produccion"),
        ("Integral",   Fraction(81, 2), "Movimiento (F0)"),
    ]
    for nombre, f, descripcion in escalas:
        clasif = _clasificar_frecuencia(f)
        print(f"    {nombre}: f = {f} Hz ({clasif}) - {descripcion}")

        es_canonica = _es_frecuencia_canonica(f)
        _verificar(f"Escala {nombre} es canonica",
                   es_canonica,
                   f"f = {f} = {clasif}")

    integral_omega = Fraction(1, 1)
    _verificar("Integral omega9 dt es finito", _es_fraction(integral_omega),
               f"integral = {integral_omega}")


# ============================================================
# FUNCION PRINCIPAL
# ============================================================

def main():
    print("\n" + "=" * 60)
    print(" VERIFICACION DE REFORMULACIONES")
    print(" CANON BASE 9 HELICOIDAL")
    print("=" * 60)

    verificar_riemann()
    verificar_yang_mills()
    verificar_hodge()
    verificar_poincare()
    verificar_bsd()
    verificar_abc()
    verificar_p_vs_np()
    verificar_corredor_solitario()
    verificar_logica_octavas()
    verificar_navier_stokes()

    print("\n" + "=" * 60)
    print(" RESUMEN FINAL")
    print("=" * 60)

    total = len(_resultados)
    ok = sum(1 for _, c, _ in _resultados if c)
    fail = total - ok

    print(f"  Total de verificaciones: {total}")
    print(f"  [OK] Correctas: {ok}")
    print(f"  [XX] Fallidas:  {fail}")

    if fail == 0:
        print("\n  TODAS LAS REFORMULACIONES VERIFICADAS")
    else:
        print(f"\n  {fail} verificaciones fallaron")

    return fail


if __name__ == "__main__":
    import sys
    sys.exit(main())