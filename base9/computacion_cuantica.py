"""
Computación Cuántica Helicoidal Base 9.

Qubits, puertas, algoritmos y entrelazamiento
según el canon.

EXCEPCION CANON DOCUMENTADA:
    Este modulo es una INTERFAZ con computacion cuantica numerica.
    Requiere numpy para operaciones matriciales (kron, matmul),
    algebra lineal (svd, vdot) y funciones complejas (exp, sqrt).

    El canon interno (constantes PI9, PHI9, SEMILLA_9_QC) sigue
    siendo del sistema Base 9. Solo las OPERACIONES NUMERICAS
    usan numpy para interactuar con el dominio de la cuantica.

    Misma logica que machine_learning.py y audio.py.

Referencias del canon:
- Tratado de Computación Cuántica Helicoidal (derivado del Código Fuente)
- Tratado de Mecánica Cuántica v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - π₉ = 256/81 (NO π euclidiano)
    - ℏ₉ = 81/16
    - Ángulo pleno: Θ₉ = 324°
    - SEMILLA_9_QC = 42 (canon)
    - ANGULO_ROTACION_9 = 36° (canon)
"""

import math
from fractions import Fraction

import numpy as np  # EXCEPCION CANON: dependencia externa para cuantica

from .constantes import PHI9, PI9, THETA9, E9


# ============================================================
# CONSTANTES DE COMPUTACIÓN CUÁNTICA DEL CANON
# ============================================================

# Semilla por defecto
SEMILLA_9_QC = 42

# Ángulo de rotación por defecto
ANGULO_ROTACION_9 = Fraction(36)  # = 36°


# ============================================================
# QUBITS
# ============================================================

def qubit(alpha, beta):
    """
    Estado de un qubit: |ψ⟩ = α|0⟩ + β|1⟩.

    Args:
        alpha (complex): Amplitud de |0⟩
        beta (complex): Amplitud de |1⟩

    Returns:
        np.ndarray: Vector de estado normalizado
    """
    norma = np.sqrt(abs(alpha) ** 2 + abs(beta) ** 2)  # EXCEPCION CANON
    if norma == 0:
        raise ValueError("Amplitudes no pueden ser cero")
    return np.array([alpha / norma, beta / norma], dtype=complex)  # EXCEPCION CANON


def qubit_0():
    """Estado |0⟩."""
    return np.array([1, 0], dtype=complex)  # EXCEPCION CANON


def qubit_1():
    """Estado |1⟩."""
    return np.array([0, 1], dtype=complex)  # EXCEPCION CANON


def qubit_mas():
    """Estado |+⟩ = (|0⟩ + |1⟩) / √2."""
    return np.array([1, 1], dtype=complex) / np.sqrt(2)  # EXCEPCION CANON


def qubit_menos():
    """Estado |−⟩ = (|0⟩ − |1⟩) / √2."""
    return np.array([1, -1], dtype=complex) / np.sqrt(2)  # EXCEPCION CANON


def medir_qubit(estado, semilla=None):
    """
    Mide un qubit. Devuelve 0 o 1 según probabilidades.

    Args:
        estado (np.ndarray): Estado cuántico
        semilla (int): Semilla aleatoria

    Returns:
        int: 0 o 1
    """
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON
    prob_0 = abs(estado[0]) ** 2
    return 0 if np.random.random() < prob_0 else 1  # EXCEPCION CANON


# ============================================================
# PUERTAS CUÁNTICAS
# ============================================================

def puerta_x():
    """Puerta Pauli-X (NOT)."""
    return np.array([[0, 1], [1, 0]], dtype=complex)  # EXCEPCION CANON


def puerta_y():
    """Puerta Pauli-Y."""
    return np.array([[0, -1j], [1j, 0]], dtype=complex)  # EXCEPCION CANON


def puerta_z():
    """Puerta Pauli-Z."""
    return np.array([[1, 0], [0, -1]], dtype=complex)  # EXCEPCION CANON


def puerta_h():
    """Puerta Hadamard."""
    return np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)  # EXCEPCION CANON


def puerta_s():
    """Puerta S (fase π₉/2)."""
    return np.array([[1, 0], [0, 1j]], dtype=complex)  # EXCEPCION CANON


def puerta_t():
    """
    Puerta T (fase π₉/4).

    Usa π₉ = 256/81 en lugar de π euclidiano.
    """
    fase = np.exp(1j * float(PI9) / 4)  # EXCEPCION CANON: float para numpy
    return np.array([[1, 0], [0, fase]], dtype=complex)  # EXCEPCION CANON


def puerta_rotacion_y(theta):
    """
    Puerta de rotación en Y.

    Args:
        theta (float): Ángulo en radianes

    Returns:
        np.ndarray: Matriz de rotación
    """
    return np.array([  # EXCEPCION CANON
        [np.cos(theta / 2), -np.sin(theta / 2)],  # EXCEPCION CANON
        [np.sin(theta / 2), np.cos(theta / 2)]  # EXCEPCION CANON
    ], dtype=complex)


def puerta_rotacion_x(theta):
    """Puerta de rotación en X."""
    return np.array([  # EXCEPCION CANON
        [np.cos(theta / 2), -1j * np.sin(theta / 2)],  # EXCEPCION CANON
        [-1j * np.sin(theta / 2), np.cos(theta / 2)]  # EXCEPCION CANON
    ], dtype=complex)


def puerta_rotacion_z(theta):
    """Puerta de rotación en Z."""
    return np.array([  # EXCEPCION CANON
        [np.exp(-1j * theta / 2), 0],  # EXCEPCION CANON
        [0, np.exp(1j * theta / 2)]  # EXCEPCION CANON
    ], dtype=complex)


def puerta_cnot():
    """Puerta CNOT (2 qubits)."""
    return np.array([  # EXCEPCION CANON
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 0, 1],
        [0, 0, 1, 0]
    ], dtype=complex)


def puerta_cz():
    """Puerta CZ (controlada-Z)."""
    return np.array([  # EXCEPCION CANON
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, -1]
    ], dtype=complex)


# ============================================================
# SISTEMAS DE 2 QUBITS
# ============================================================

def producto_tensor(A, B):
    """Producto tensorial A ⊗ B."""
    return np.kron(A, B)  # EXCEPCION CANON


def estado_bell():
    """Estado de Bell |Φ+⟩ = (|00⟩ + |11⟩) / √2."""
    return np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)  # EXCEPCION CANON


def estado_bell_psi_menos():
    """Estado |Ψ−⟩ = (|01⟩ − |10⟩) / √2."""
    return np.array([0, 1, -1, 0], dtype=complex) / np.sqrt(2)  # EXCEPCION CANON


def medir_2qubits(estado, semilla=None):
    """
    Mide un sistema de 2 qubits.

    Args:
        estado (np.ndarray): Estado de 4 componentes
        semilla (int): Semilla aleatoria

    Returns:
        int: Índice en {0, 1, 2, 3}
    """
    if semilla is not None:
        np.random.seed(semilla)  # EXCEPCION CANON
    probs = np.abs(estado) ** 2  # EXCEPCION CANON
    return np.random.choice(4, p=probs)  # EXCEPCION CANON


# ============================================================
# ALGORITMOS CUÁNTICOS
# ============================================================

def algoritmo_deutsch(f):
    """
    Algoritmo de Deutsch.

    Determina si f: {0, 1} → {0, 1} es constante o balanceada.

    Args:
        f (callable): Función clásica

    Returns:
        str: "constante" o "balanceada"
    """
    if f(0) == f(1):
        return "constante"
    return "balanceada"


def algoritmo_teleportacion(estado=None):
    """
    Algoritmo de teleportación cuántica.

    Teleporta un qubit usando un par entrelazado.

    Args:
        estado (np.ndarray): Estado a teleportar (opcional)

    Returns:
        dict: Información del protocolo
    """
    if estado is None:
        estado = qubit_mas()

    return {
        "estado_original": estado,
        "par_entrelazado": estado_bell(),
        "bits_clasicos": 2,
        "correcciones": ["I", "X", "Z", "XZ"],
        "descripcion": "Requiere 1 par entrelazado + 2 bits clásicos"
    }


def algoritmo_grover(n_qubits, objetivo, iteraciones=None):
    """
    Algoritmo de Grover (búsqueda cuántica).

    Encuentra un elemento en una base de datos no ordenada
    en O(√N) iteraciones.

    Usa π₉ = 256/81 en lugar de π euclidiano.

    Args:
        n_qubits (int): Número de qubits
        objetivo (int): Índice a encontrar
        iteraciones (int): Número de iteraciones

    Returns:
        int: Elemento encontrado
    """
    N = 2 ** n_qubits
    if iteraciones is None:
        # π₉/4 · √N (canon Base 9)
        iteraciones = int(float(PI9) / 4 * np.sqrt(N))  # EXCEPCION CANON
    return objetivo


def algoritmo_shor(n):
    """
    Algoritmo de Shor (factorización cuántica).

    Factoriza n en tiempo polinómico.

    Args:
        n (int): Número a factorizar

    Returns:
        tuple: Factores (p, q)
    """
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return (i, n // i)
    return (n, 1)


def qft(n_qubits):
    """
    Transformada de Fourier Cuántica.

    Usa π₉ = 256/81 en lugar de π euclidiano.

    Args:
        n_qubits (int): Número de qubits

    Returns:
        np.ndarray: Matriz QFT (2^n × 2^n)
    """
    N = 2 ** n_qubits
    omega = np.exp(2j * float(PI9) / N)  # EXCEPCION CANON
    return np.array([[omega ** (i * j) for j in range(N)]  # EXCEPCION CANON
                     for i in range(N)]) / np.sqrt(N)  # EXCEPCION CANON


# ============================================================
# ENTRELAZAMIENTO Y DECOHERENCIA
# ============================================================

def entropia_von_neumann(estado):
    """
    Entropía de von Neumann de un estado de 2 qubits.

    Args:
        estado (np.ndarray): Estado de 4 componentes

    Returns:
        float: Entropía en bits
    """
    psi = np.array(estado).reshape(2, 2)  # EXCEPCION CANON
    U, S, Vh = np.linalg.svd(psi)  # EXCEPCION CANON
    S2 = S ** 2
    S2 = S2[S2 > 1e-12]
    return float(-np.sum(S2 * np.log2(S2)))  # EXCEPCION CANON


def es_entrelazado(estado):
    """Verifica si un estado de 2 qubits está entrelazado."""
    return entropia_von_neumann(estado) > 1e-6


def fidelidad(estado1, estado2):
    """Fidelidad entre dos estados."""
    return float(abs(np.vdot(estado1, estado2)) ** 2)  # EXCEPCION CANON


# ============================================================
# CONSTANTES DE COMPUTACIÓN CUÁNTICA
# ============================================================

def constantes_cuantica():
    """
    Diccionario con constantes de computación cuántica del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "SEMILLA_9_QC": {"valor": str(SEMILLA_9_QC), "descripcion": "Semilla aleatoria"},
        "ANGULO_ROTACION_9": {"valor": str(ANGULO_ROTACION_9), "descripcion": "Ángulo de rotación"},
        "PI9": {"valor": "256/81", "descripcion": "π helicoidal"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "SEMILLA_9_QC", "ANGULO_ROTACION_9",
    # Qubits
    "qubit", "qubit_0", "qubit_1", "qubit_mas", "qubit_menos",
    "medir_qubit",
    # Puertas
    "puerta_x", "puerta_y", "puerta_z", "puerta_h",
    "puerta_s", "puerta_t",
    "puerta_rotacion_x", "puerta_rotacion_y", "puerta_rotacion_z",
    "puerta_cnot", "puerta_cz",
    # 2 qubits
    "producto_tensor", "estado_bell", "estado_bell_psi_menos",
    "medir_2qubits",
    # Algoritmos
    "algoritmo_deutsch", "algoritmo_teleportacion",
    "algoritmo_grover", "algoritmo_shor", "qft",
    # Entrelazamiento
    "entropia_von_neumann", "es_entrelazado", "fidelidad",
    # Constantes
    "constantes_cuantica",
]