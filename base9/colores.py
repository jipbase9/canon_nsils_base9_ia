"""
Colores RGB-9 canónicos.

REGLA DEL CANON:
    - Lógica interna: Fraction puro.
    - Factor de mezcla: múltiplo de 324 (círculo pleno).
"""
from fractions import Fraction


NIVELES_RGB9 = 9

COLORES_9 = {
    "rojo": (8, 0, 0),
    "naranja": (8, 4, 0),
    "amarillo": (8, 8, 0),
    "verde": (0, 8, 0),
    "cian": (0, 8, 8),
    "azul": (0, 0, 8),
    "violeta": (4, 0, 8),
    "magenta": (8, 0, 8),
    "rosa": (8, 4, 4),
    "negro": (0, 0, 0),
    "blanco": (8, 8, 8),
    "gris": (4, 4, 4),
}


def rgb9_a_rgb10(r9, g9, b9):
    """Convierte RGB-9 (0-8) a RGB-10 (0-255)."""
    return (
        int(r9 * 255 / 8),
        int(g9 * 255 / 8),
        int(b9 * 255 / 8),
    )


def rgb9_a_hex(r9, g9, b9):
    """Convierte RGB-9 a hex string."""
    r, g, b = rgb9_a_rgb10(r9, g9, b9)
    return f"#{r:02x}{g:02x}{b:02x}"


def mezclar_colores_9(c1, c2, factor=1):
    """
    Mezcla dos colores RGB-9.

    REGLA DEL CANON:
        El factor debe ser múltiplo de 324 (círculo pleno).
    """
    from base9.constantes import PHI9

    if factor % 324 != 0:
        raise ValueError(
            f"El factor debe ser múltiplo de 324, recibido: {factor}"
        )

    factor_phi = PHI9 ** (factor // 324)
    r = (c1[0] + c2[0]) * factor_phi / 2
    g = (c1[1] + c2[1]) * factor_phi / 2
    b = (c1[2] + c2[2]) * factor_phi / 2

    def a_entero(f):
        return f.numerator // f.denominator

    return (
        min(8, max(0, a_entero(r))),
        min(8, max(0, a_entero(g))),
        min(8, max(0, a_entero(b))),
    )