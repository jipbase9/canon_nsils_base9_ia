"""
Robótica Helicoidal Base 9 — Módulo Canónico.

Cinemática, dinámica, control y planificación
según el canon estricto.

Referencias del canon:
- Tratado de Robótica Helicoidal (derivado del Código Fuente)
- Tratado de Control Automático v2.0
- Código Fuente Base 9 v1.2

REGLA FUNDAMENTAL:
    - Θ₉ = 324° (NO 360°)
    - φ₉ = 16/9
    - cos₉/sin₉ en lugar de cos/sin euclidianos
    - Factor helicoidal: φ₉^k (k = θ/36)
    - TODOS los valores son Fraction
    - Las raíces se reformulan como cuadrados
    - NO usa math, numpy ni scipy
    - NO usa float()
    - NO usa π euclidiano (3.14...)
    - NO usa el ángulo 360°

Este módulo es CANÓNICO: si una operación no se puede
expresar en Fraction puro, NO pertenece aquí. Las funciones
que requieren math/numpy/scipy viven en `robotica_utils.py`.
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, U9
from .trigonometria import sin9, cos9
from .calculo import factor_radial
from .control_automatico import PID as PID_base


# ============================================================
# CONSTANTES DE ROBÓTICA DEL CANON
# ============================================================

# Ángulo pleno
THETA9_ROB = Fraction(324)

# Factor helicoidal unitario (φ₉^1)
FACTOR_H9 = PHI9

# Gravedad helicoidal
G_9 = Fraction(81, 10)

# Fracciones auxiliares
_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# CINEMÁTICA DIRECTA
# ============================================================

def matriz_rotacion_helicoidal(theta):
    """
    Matriz de rotación helicoidal 2D.

    Args:
        theta (int): Ángulo en grados (múltiplo de 36)

    Returns:
        list[list[Fraction]]: Matriz 2×2

    Raises:
        ValueError: Si theta no es múltiplo de 36
    """
    theta = int(theta)
    if theta % U9 != 0:
        raise ValueError(
            f"theta = {theta} no es múltiplo de u₉ = 36°"
        )

    theta_mod = theta % 324
    c = cos9(theta_mod)
    s = sin9(theta_mod)
    factor = factor_radial(theta) if theta > 0 else _UNO

    return [
        [c * factor, -s * factor],
        [s * factor, c * factor],
    ]


def cinematica_directa_2d(theta1, theta2, L1, L2):
    """
    Cinemática directa de un robot planar de 2 eslabones.

    Args:
        theta1 (int): Ángulo 1 en grados (múltiplo de 36)
        theta2 (int): Ángulo 2 en grados (múltiplo de 36)
        L1 (Fraction): Longitud del eslabón 1
        L2 (Fraction): Longitud del eslabón 2

    Returns:
        tuple[Fraction]: (x, y) del efector final
    """
    t1 = int(theta1) % 324
    t2 = int(theta2) % 324
    L1 = Fraction(L1)
    L2 = Fraction(L2)

    x1 = L1 * cos9(t1)
    y1 = L1 * sin9(t1)

    t12 = (t1 + t2) % 324
    x2 = x1 + L2 * cos9(t12)
    y2 = y1 + L2 * sin9(t12)

    return x2, y2


def cinematica_directa_3d(theta1, theta2, theta3, L1, L2, L3):
    """
    Cinemática directa de un robot de 3 eslabones en 3D.

    Args:
        theta1, theta2, theta3 (int): Ángulos (múltiplos de 36)
        L1, L2, L3 (Fraction): Longitudes

    Returns:
        tuple[Fraction]: (x, y, z)
    """
    t1 = int(theta1) % 324
    t2 = int(theta2) % 324
    t3 = int(theta3) % 324

    L1 = Fraction(L1)
    L2 = Fraction(L2)
    L3 = Fraction(L3)

    cos1 = cos9(t1)
    sin1 = sin9(t1)
    cos2 = cos9(t2)
    sin2 = sin9(t2)
    t23 = (t2 + t3) % 324
    cos23 = cos9(t23)
    sin23 = sin9(t23)

    r = L1 + L2 * cos2 + L3 * cos23
    x = cos1 * r
    y = sin1 * r
    z = L2 * sin2 + L3 * sin23

    return x, y, z


def matriz_dh_helicoidal(a, alpha, d, theta):
    """
    Matriz de Denavit-Hartenberg helicoidal.

    Args:
        a (Fraction): Traslación en x
        alpha (int): Rotación en x (múltiplo de 36)
        d (Fraction): Traslación en z
        theta (int): Rotación en z (múltiplo de 36)

    Returns:
        list[list[Fraction]]: Matriz 4×4
    """
    alpha_int = int(alpha) % 324
    theta_int = int(theta) % 324

    ca = cos9(alpha_int)
    sa = sin9(alpha_int)
    ct = cos9(theta_int)
    st = sin9(theta_int)

    a = Fraction(a)
    d = Fraction(d)

    return [
        [ct, -st * ca, st * sa, a * ct],
        [st, ct * ca, -ct * sa, a * st],
        [_CERO, sa, ca, d],
        [_CERO, _CERO, _CERO, _UNO],
    ]


def transformacion_homogenea(a=0, alpha=0, d=0, theta=0):
    """
    Matriz de transformación homogénea 4×4.

    Alias canónico de `matriz_dh_helicoidal` para compatibilidad
    con la nomenclatura estándar de robótica.

    Args:
        a (Fraction): Traslación en x
        alpha (int): Rotación en x (múltiplo de 36)
        d (Fraction): Traslación en z
        theta (int): Rotación en z (múltiplo de 36)

    Returns:
        list[list[Fraction]]: Matriz 4×4
    """
    return matriz_dh_helicoidal(a, alpha, d, theta)


# ============================================================
# CINEMÁTICA INVERSA (CANÓNICA)
# ============================================================

def cinematica_inversa_2d_cuadrado(x, y, L1, L2):
    """
    Cinemática inversa reformulada: devuelve cos(θ₂) y el cuadrado.

    En el canon las raíces se reformulan como cuadrados, así que
    en lugar de devolver θ₂ se devuelve cos(θ₂) y sin²(θ₂).

    Args:
        x (Fraction): Posición x
        y (Fraction): Posición y
        L1 (Fraction): Longitud 1
        L2 (Fraction): Longitud 2

    Returns:
        dict: {r2, cos_theta2, sin_theta2_cuadrado}

    Raises:
        ValueError: Si L1 o L2 son cero
    """
    x = Fraction(x)
    y = Fraction(y)
    L1 = Fraction(L1)
    L2 = Fraction(L2)

    if L1 == _CERO or L2 == _CERO:
        raise ValueError("L1 y L2 no pueden ser cero")

    r2 = x ** 2 + y ** 2
    cos_theta2 = (r2 - L1 ** 2 - L2 ** 2) / (2 * L1 * L2)
    sin_theta2_cuadrado = _UNO - cos_theta2 ** 2

    return {
        "r2": r2,
        "cos_theta2": cos_theta2,
        "sin_theta2_cuadrado": sin_theta2_cuadrado,
    }


def jacobiano_2d(theta1, theta2, L1, L2):
    """
    Jacobiano de un robot planar de 2 eslabones.

    Args:
        theta1, theta2 (int): Ángulos (múltiplos de 36)
        L1, L2 (Fraction): Longitudes

    Returns:
        list[list[Fraction]]: Matriz 2×2
    """
    t1 = int(theta1) % 324
    t2 = int(theta2) % 324

    L1 = Fraction(L1)
    L2 = Fraction(L2)

    s1 = sin9(t1)
    c1 = cos9(t1)
    t12 = (t1 + t2) % 324
    s12 = sin9(t12)
    c12 = cos9(t12)

    return [
        [-L1 * s1 - L2 * s12, -L2 * s12],
        [L1 * c1 + L2 * c12, L2 * c12],
    ]


def determinante_jacobiano(J):
    """
    Determinante de una matriz 2×2 (Jacobiano).

    Args:
        J (list[list[Fraction]]): Matriz 2×2

    Returns:
        Fraction: Determinante
    """
    if len(J) != 2 or len(J[0]) != 2:
        raise ValueError("El jacobiano debe ser 2×2")
    return J[0][0] * J[1][1] - J[0][1] * J[1][0]


def es_singularidad(J):
    """
    Verifica si el robot está en singularidad.

    Args:
        J (list[list[Fraction]]): Jacobiano

    Returns:
        bool: True si det(J) = 0
    """
    return determinante_jacobiano(J) == _CERO


# ============================================================
# DINÁMICA
# ============================================================

def matriz_inercia_2d(m1, m2, L1, L2, theta2):
    """
    Matriz de inercia de un robot planar de 2 eslabones.

    Args:
        m1, m2 (Fraction): Masas
        L1, L2 (Fraction): Longitudes
        theta2 (int): Ángulo 2 (múltiplo de 36)

    Returns:
        list[list[Fraction]]: Matriz 2×2
    """
    t2 = int(theta2) % 324
    c2 = cos9(t2)

    m1 = Fraction(m1)
    m2 = Fraction(m2)
    L1 = Fraction(L1)
    L2 = Fraction(L2)

    M11 = m1 * L1 ** 2 + m2 * (L1 ** 2 + L2 ** 2 + 2 * L1 * L2 * c2)
    M12 = m2 * (L2 ** 2 + L1 * L2 * c2)
    M22 = m2 * L2 ** 2

    return [[M11, M12], [M12, M22]]


def terminos_coriolis_2d(m2, L1, L2, theta2, dtheta1, dtheta2):
    """
    Términos de Coriolis y centrífugos.

    Args:
        m2 (Fraction): Masa 2
        L1, L2 (Fraction): Longitudes
        theta2 (int): Ángulo 2 (múltiplo de 36)
        dtheta1, dtheta2 (Fraction): Velocidades angulares

    Returns:
        list[Fraction]: [C1, C2]
    """
    t2 = int(theta2) % 324
    h = -Fraction(m2) * Fraction(L1) * Fraction(L2) * sin9(t2)

    dtheta1 = Fraction(dtheta1)
    dtheta2 = Fraction(dtheta2)

    C1 = h * (2 * dtheta1 * dtheta2 + dtheta2 ** 2)
    C2 = h * dtheta1 ** 2

    return [C1, C2]


def terminos_gravitacionales_2d(m1, m2, L1, L2, theta1, theta2, g=None):
    """
    Términos gravitacionales.

    Args:
        m1, m2 (Fraction): Masas
        L1, L2 (Fraction): Longitudes
        theta1, theta2 (int): Ángulos (múltiplos de 36)
        g (Fraction): Gravedad (default: 81/10)

    Returns:
        list[Fraction]: [G1, G2]
    """
    if g is None:
        g = G_9

    t1 = int(theta1) % 324
    t2 = int(theta2) % 324

    m1 = Fraction(m1)
    m2 = Fraction(m2)
    L1 = Fraction(L1)
    L2 = Fraction(L2)
    g = Fraction(g)

    c1 = cos9(t1)
    c12 = cos9((t1 + t2) % 324)

    G1 = (m1 + m2) * g * L1 * c1 + m2 * g * L2 * c12
    G2 = m2 * g * L2 * c12

    return [G1, G2]


# ============================================================
# CONTROL
# ============================================================

def PID_robot(Kp, Ki, Kd):
    """
    Crea un controlador PID para robot.

    Delega en `control_automatico.PID` para mantener coherencia.

    Args:
        Kp, Ki, Kd (Fraction): Ganancias del PID

    Returns:
        PID: Instancia del PID de control_automatico
    """
    return PID_base(Kp=Kp, Ki=Ki, Kd=Kd)


# ============================================================
# PLANIFICACIÓN (CANÓNICA)
# ============================================================

def interpolacion_lineal_helicoidal(q0, qf, k, n_pasos):
    """
    Interpolación lineal helicoidal en la retícula.

    Args:
        q0 (Fraction): Posición inicial
        qf (Fraction): Posición final
        k (int): Índice del paso
        n_pasos (int): Número total de pasos

    Returns:
        Fraction: Posición interpolada
    """
    q0 = Fraction(q0)
    qf = Fraction(qf)
    tau = Fraction(k, n_pasos)
    factor = factor_radial(k * U9) if k > 0 else _UNO
    return q0 + (qf - q0) * tau * factor


def trayectoria_espiral_canonica(r0=1, n_pasos=None):
    """
    Trayectoria en espiral logarítmica (versión canónica).

    Devuelve una lista de tuplas (r, θ) con Fraction, sobre la
    retícula de 36°. NO usa float() ni numpy.

        r(θ) = r0 · φ₉^k    con k = θ/36

    Args:
        r0 (Fraction | int): Radio base
        n_pasos (int): Número de puntos (default: 9)

    Returns:
        list[tuple[Fraction, Fraction]]: [(r, θ), ...]
    """
    if n_pasos is None:
        n_pasos = 9

    r0 = Fraction(r0)
    resultados = []

    for k in range(n_pasos):
        theta = k * U9
        r = r0 * (PHI9 ** k)
        resultados.append((r, Fraction(theta)))

    return resultados


# ============================================================
# SENSORES Y ACTUADORES
# ============================================================

def resolucion_encoder(n_bits):
    """
    Resolución de un encoder de n dígitos nonarios.

        Δθ = 324° / 9^n

    Args:
        n_bits (int): Número de dígitos

    Returns:
        Fraction: Resolución angular
    """
    return Fraction(324) / (Fraction(9) ** int(n_bits))


def velocidad_motor_dc(V, I, R, Ke):
    """
    Velocidad angular de un motor DC.

        ω = (V - R·I) / Ke

    Args:
        V (Fraction): Voltaje
        I (Fraction): Corriente
        R (Fraction): Resistencia
        Ke (Fraction): Constante de fuerza electromotriz

    Returns:
        Fraction: Velocidad angular
    """
    V = Fraction(V)
    I = Fraction(I)
    R = Fraction(R)
    Ke = Fraction(Ke)

    if Ke == _CERO:
        raise ValueError("Ke no puede ser cero")

    return (V - R * I) / Ke


def fuerza_actuador_lineal(P, A):
    """
    Fuerza de un actuador neumático o hidráulico.

        F = P · A
    """
    return Fraction(P) * Fraction(A)


# ============================================================
# ROBÓTICA MÓVIL
# ============================================================

def cinematica_diferencial(vL, vR, L):
    """
    Cinemática de un robot diferencial.

    Args:
        vL, vR (Fraction): Velocidades de ruedas
        L (Fraction): Distancia entre ruedas

    Returns:
        tuple[Fraction]: (v_lineal, omega)
    """
    vL = Fraction(vL)
    vR = Fraction(vR)
    L = Fraction(L)

    if L == _CERO:
        raise ValueError("L no puede ser cero")

    v = (vL + vR) / 2
    omega = (vR - vL) / L

    return v, omega


def odometria(x, y, theta_int, v, omega, dt):
    """
    Actualiza la posición usando odometría.

    Args:
        x, y (Fraction): Posición actual
        theta_int (int): Ángulo (múltiplo de 36)
        v (Fraction): Velocidad lineal
        omega (Fraction): Velocidad angular
        dt (int): Intervalo de tiempo (múltiplo de 36)

    Returns:
        tuple[Fraction]: (x_new, y_new, theta_new)
    """
    x = Fraction(x)
    y = Fraction(y)
    v = Fraction(v)
    omega = Fraction(omega)
    dt = Fraction(dt)

    theta_mod = int(theta_int) % 324
    x_new = x + v * cos9(theta_mod) * dt
    y_new = y + v * sin9(theta_mod) * dt
    theta_new = theta_int + omega * dt

    return x_new, y_new, theta_new


def filtro_kalman_1d(x, P, z, A, H, Q, R):
    """
    Filtro de Kalman 1D helicoidal.

    Args:
        x (Fraction): Estado
        P (Fraction): Covarianza
        z (Fraction): Medición
        A, H, Q, R (Fraction): Parámetros de Kalman

    Returns:
        tuple[Fraction]: (x_new, P_new)
    """
    x = Fraction(x)
    P = Fraction(P)
    z = Fraction(z)
    A = Fraction(A)
    H = Fraction(H)
    Q = Fraction(Q)
    R = Fraction(R)

    x_pred = A * x
    P_pred = A * P * A + Q

    denominador = H * P_pred * H + R
    if denominador == _CERO:
        raise ValueError("H·P_pred·H + R no puede ser cero")

    K = P_pred * H / denominador
    x_new = x_pred + K * (z - H * x_pred)
    P_new = (_UNO - K * H) * P_pred

    return x_new, P_new


# ============================================================
# CONSTANTES DE ROBÓTICA
# ============================================================

def constantes_robotica():
    """
    Diccionario con constantes de robótica del canon.

    Returns:
        dict: {nombre: {valor, descripcion}}
    """
    return {
        "THETA9_ROB": {"valor": str(THETA9_ROB), "descripcion": "Ángulo pleno"},
        "FACTOR_H9": {"valor": str(FACTOR_H9), "descripcion": "Factor helicoidal"},
        "G_9": {"valor": str(G_9), "descripcion": "Gravedad helicoidal"},
        "PHI9": {"valor": "16/9", "descripcion": "Razón áurea helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "π helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "THETA9_ROB", "FACTOR_H9", "G_9",
    # Cinemática directa
    "matriz_rotacion_helicoidal",
    "cinematica_directa_2d", "cinematica_directa_3d",
    "matriz_dh_helicoidal",
    "transformacion_homogenea",
    # Cinemática inversa
    "cinematica_inversa_2d_cuadrado",
    "jacobiano_2d",
    "determinante_jacobiano", "es_singularidad",
    # Dinámica
    "matriz_inercia_2d", "terminos_coriolis_2d",
    "terminos_gravitacionales_2d",
    # Control
    "PID_robot",
    # Planificación
    "interpolacion_lineal_helicoidal",
    "trayectoria_espiral_canonica",
    # Sensores
    "resolucion_encoder", "velocidad_motor_dc",
    "fuerza_actuador_lineal",
    # Robótica móvil
    "cinematica_diferencial", "odometria", "filtro_kalman_1d",
    # Constantes
    "constantes_robotica",
]