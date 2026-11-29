"""
Visualización del Sistema Base 9 con matplotlib.
"""

import math


def _importar_matplotlib():
    try:
        import matplotlib.pyplot as plt
        return plt
    except ImportError:
        raise ImportError(
            "Necesitas instalar matplotlib:\n"
            "  pip install matplotlib"
        )


def graficar_espiral(r0=1.0, theta_max=324, n_puntos=1000, guardar=None):
    """Grafica la espiral logarítmica helicoidal."""
    plt = _importar_matplotlib()
    from .geometria import espiral_logaritmica
    
    xs, ys = espiral_logaritmica(r0, theta_max, n_puntos)
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.plot(xs, ys, color="steelblue", linewidth=1.5)
    ax.set_title("Espiral Logarítmica Helicoidal (Base 9)")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, alpha=0.3)
    ax.set_aspect("equal")
    if guardar:
        plt.savefig(guardar, dpi=150, bbox_inches="tight")
    plt.show()


def graficar_poligono(n_lados, r0=1.0, guardar=None):
    """Grafica un polígono helicoidal de n lados."""
    plt = _importar_matplotlib()
    from .geometria import poligono_helicoidal
    
    vertices = poligono_helicoidal(n_lados, r0)
    xs = [v[0] for v in vertices]
    ys = [v[1] for v in vertices]
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.plot(xs, ys, "o-", color="crimson", markersize=6)
    ax.set_title(f"Polígono Helicoidal de {n_lados} lados")
    ax.grid(True, alpha=0.3)
    ax.set_aspect("equal")
    if guardar:
        plt.savefig(guardar, dpi=150, bbox_inches="tight")
    plt.show()


def graficar_matriz_frecuencial(guardar=None):
    """Grafica la matriz frecuencial de 72 valores."""
    plt = _importar_matplotlib()
    from .frecuencia import matriz_completa, NOTAS
    
    matriz = matriz_completa()
    fig, ax = plt.subplots(figsize=(12, 6))
    for octava in range(6):
        ax.plot(range(12), matriz[octava], "o-", label=f"Octava {octava}")
    ax.set_xticks(range(12))
    ax.set_xticklabels(NOTAS)
    ax.set_xlabel("Nota")
    ax.set_ylabel("Frecuencia (Hz)")
    ax.set_title("Matriz Frecuencial Base 9 (6 octavas × 12 notas)")
    ax.set_yscale("log")
    ax.legend(loc="upper left", fontsize=8)
    ax.grid(True, alpha=0.3)
    if guardar:
        plt.savefig(guardar, dpi=150, bbox_inches="tight")
    plt.show()


def graficar_sin9_cos9(guardar=None):
    """Grafica sin9 y cos9 en el rango [0, 324]."""
    plt = _importar_matplotlib()
    from .trigonometria import sin9, cos9
    
    thetas = list(range(0, 325, 4))
    sins = [float(sin9(t)) for t in thetas]
    coss = [float(cos9(t)) for t in thetas]
    
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(thetas, sins, label="sin9(θ)", color="blue")
    ax.plot(thetas, coss, label="cos9(θ)", color="red")
    ax.axhline(0, color="black", linewidth=0.5)
    ax.set_xlabel("θ (grados)")
    ax.set_ylabel("Valor")
    ax.set_title("Funciones Trigonométricas Helicoidales")
    ax.legend()
    ax.grid(True, alpha=0.3)
    if guardar:
        plt.savefig(guardar, dpi=150, bbox_inches="tight")
    plt.show()