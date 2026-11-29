"""
Matriz Frecuencial Base 9.

6 octavas cromaticas x 12 notas = 72 valores.
Nota MI como eje.

REGLA FUNDAMENTAL:
    - Frecuencia fundamental: f_0 = 40.5 Hz (nota MI)
    - Formula generativa: f(n,m) = [9*(72 + A(n))/16] * 2^m
    - Todos los valores son fracciones exactas (Fraction)
    - NO se usa 440 Hz (La4 euclidiano)
    - NO se usa temperamento igual euclidiano

EXCEPCION CANON DOCUMENTADA:
    Solo 2 funciones requieren float():
        - matriz_completa_float (para graficos/audio)
        - mostrar_matriz (para impresion con decimales)
    El resto del modulo es canon puro.
"""

from fractions import Fraction

from .constantes import F0


# ============================================================
# CONSTANTES DEL CANON
# ============================================================

NOTAS = ["MI", "FA", "FA#", "SOL", "SOL#", "LA",
         "LA#", "SI", "DO", "DO#", "RE", "RE#"]

A_SECUENCIA = [0, 4, 9, 14, 19, 24, 30, 36, 42, 49, 56, 64]

F_CLOCK_9 = Fraction(54)

FS_9 = F_CLOCK_9 * 9

N_OCTAVAS = 6
N_NOTAS = 12


# ============================================================
# FRECUENCIA CANONICA
# ============================================================

def frecuencia_canonica(n: int, m: int) -> Fraction:
    """Frecuencia canonica en Base 9."""
    if not (0 <= n < N_NOTAS):
        raise ValueError(f"n debe estar entre 0 y {N_NOTAS - 1}, no {n}")
    if not (0 <= m < N_OCTAVAS):
        raise ValueError(f"m debe estar entre 0 y {N_OCTAVAS - 1}, no {m}")

    numerador = 9 * (72 + A_SECUENCIA[n]) * (2 ** m)
    return Fraction(numerador, 16)


def frecuencia_mi(m: int) -> Fraction:
    """Frecuencia de la nota MI en la octava m."""
    return frecuencia_canonica(0, m)


# ============================================================
# MATRIZ COMPLETA (72 valores)
# ============================================================

def matriz_completa():
    """Genera la matriz canonica de 72 valores (Fraction)."""
    return [[frecuencia_canonica(n, m) for n in range(N_NOTAS)]
            for m in range(N_OCTAVAS)]


def matriz_completa_float():
    """Devuelve la matriz canonica como floats (para graficos/audio)."""
    return [[float(frecuencia_canonica(n, m)) for n in range(N_NOTAS)]  # EXCEPCION CANON
            for m in range(N_OCTAVAS)]


# ============================================================
# CONSULTAS POR NOMBRE
# ============================================================

def frecuencia_desde_nota(nombre_nota: str, m: int) -> Fraction:
    """Frecuencia de una nota por nombre en una octava."""
    if nombre_nota not in NOTAS:
        raise ValueError(
            f"Nota desconocida: '{nombre_nota}'. "
            f"Validas: {NOTAS}"
        )
    n = NOTAS.index(nombre_nota)
    return frecuencia_canonica(n, m)


def notas_de_octava(m: int) -> dict:
    """Diccionario {nota: frecuencia} para una octava."""
    return {NOTAS[n]: frecuencia_canonica(n, m) for n in range(N_NOTAS)}


def octava_de_frecuencia(frecuencia) -> int:
    """Determina la octava a la que pertenece una frecuencia."""
    frec = Fraction(frecuencia).limit_denominator(1000000)
    for m in range(N_OCTAVAS):
        f_min = frecuencia_canonica(0, m)
        f_max = frecuencia_canonica(N_NOTAS - 1, m)
        if f_min <= frec <= f_max:
            return m
    return None


# ============================================================
# MATRIZ MOVIL (desplazamiento por octavas)
# ============================================================

def frecuencia_desplazada(n: int, m: int, k: int) -> Fraction:
    """Frecuencia desplazada k octavas."""
    return frecuencia_canonica(n, m) * (2 ** k)


def rango_desplazado(k: int):
    """Rango audible desplazado k octavas."""
    f_min = frecuencia_canonica(0, 0) * (2 ** k)
    f_max = frecuencia_canonica(N_NOTAS - 1, N_OCTAVAS - 1) * (2 ** k)
    return (f_min, f_max)


# ============================================================
# VERIFICACIONES DEL CANON
# ============================================================

def verificar_matriz_canonica() -> dict:
    """Verifica las propiedades de la matriz contra el canon."""
    verificaciones = {}

    verificaciones['f0_correcta'] = frecuencia_canonica(0, 0) == Fraction(81, 2)

    verificaciones['mi_potencias_2'] = all(
        frecuencia_mi(m) == Fraction(81, 2) * (2 ** m)
        for m in range(N_OCTAVAS)
    )

    matriz = matriz_completa()
    verificaciones['total_72'] = sum(len(f) for f in matriz) == 72
    verificaciones['12_por_octava'] = all(len(f) == 12 for f in matriz)

    verificaciones['creciente'] = all(
        all(matriz[m][n] < matriz[m][n + 1] for n in range(N_NOTAS - 1))
        for m in range(N_OCTAVAS)
    )

    verificaciones['secuencia_A'] = A_SECUENCIA == [0, 4, 9, 14, 19, 24, 30, 36, 42, 49, 56, 64]

    deltas = [A_SECUENCIA[i+1] - A_SECUENCIA[i] for i in range(len(A_SECUENCIA) - 1)]
    verificaciones['delta_A'] = deltas == [4, 5, 5, 5, 5, 6, 6, 6, 7, 7, 8]

    verificaciones['reloj_54'] = F_CLOCK_9 == 54
    verificaciones['muestreo_486'] = FS_9 == 486

    return verificaciones


def mostrar_matriz():
    """Imprime la matriz frecuencial completa (72 valores)."""
    print("\n" + "=" * 110)
    print(" MATRIZ FRECUENCIAL BASE 9 (72 valores - Codigo Fuente v1.2)")
    print("=" * 110)
    print(f"{'Oct':<5}" + "".join(f"{n:>8}" for n in NOTAS))
    print("-" * 110)

    for m in range(N_OCTAVAS):
        fila = [frecuencia_canonica(n, m) for n in range(N_NOTAS)]
        print(f"{m + 1:<5}" + "".join(f"{float(f):>8.4f}" for f in fila))  # EXCEPCION CANON

    print("=" * 110)
    print(f" Frecuencia fundamental: {float(F0)} Hz (MI)")  # EXCEPCION CANON
    print(f" Reloj del sistema:      {F_CLOCK_9} Hz")
    print(f" Tasa de muestreo:       {FS_9} Hz")
    print("=" * 110)


def mostrar_matriz_exacta():
    """Imprime la matriz con fracciones exactas."""
    print("\n" + "=" * 130)
    print(" MATRIZ FRECUENCIAL BASE 9 - VALORES EXACTOS (Fraction)")
    print("=" * 130)
    print(f"{'Oct':<5}" + "".join(f"{n:>10}" for n in NOTAS))
    print("-" * 130)

    for m in range(N_OCTAVAS):
        fila = [frecuencia_canonica(n, m) for n in range(N_NOTAS)]
        print(f"{m + 1:<5}" + "".join(f"{str(f):>10}" for f in fila))

    print("=" * 130)


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "NOTAS", "A_SECUENCIA", "F_CLOCK_9", "FS_9",
    "N_OCTAVAS", "N_NOTAS",
    "frecuencia_canonica", "frecuencia_mi",
    "matriz_completa", "matriz_completa_float",
    "frecuencia_desde_nota", "notas_de_octava", "octava_de_frecuencia",
    "frecuencia_desplazada", "rango_desplazado",
    "verificar_matriz_canonica", "mostrar_matriz", "mostrar_matriz_exacta",
]


if __name__ == "__main__":
    mostrar_matriz()
    print()
    mostrar_matriz_exacta()
    print()
    print("Verificaciones del canon:")
    for k, v in verificar_matriz_canonica().items():
        estado = "OK" if v else "FALLA"
        print(f"  {estado} {k}: {v}")