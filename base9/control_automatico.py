"""
Control Automatico Helicoidal Base 9.

PID, Laplace, estabilidad y respuesta de sistemas
segun el canon.

REGLA FUNDAMENTAL:
    - e_9 = 9 (NO e euclidiano)
    - pi_9 = 256/81 (NO pi euclidiano)
    - phi_9 = 16/9
    - Factor helicoidal en PID: phi_9^k (k = dt/36)
    - TODOS los valores son Fraction
    - Los exponentes fraccionarios se restringen a enteros
"""

from fractions import Fraction

from .constantes import PHI9, PI9, THETA9, U9, E9
from .trigonometria import sin9, cos9
from .calculo import factor_radial


# ============================================================
# CONSTANTES DE CONTROL DEL CANON
# ============================================================

E9_CTRL = Fraction(9)
T_ESTAB_9 = Fraction(2, 100)
TOL_9_CTRL = Fraction(1, 1000)

_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# TRANSFORMADA DE LAPLACE (discreta)
# ============================================================

def transformada_laplace(f, s, n_pasos=None):
    """Transformada de Laplace discreta helicoidal."""
    if n_pasos is None:
        n_pasos = 9

    s = Fraction(s)
    dt = Fraction(U9)
    integral = _CERO

    for k in range(n_pasos):
        t_k = k * U9
        exponente = -s * t_k / 9

        if exponente.denominator != 1:
            raise ValueError(
                f"transformada_laplace: -s*t/9 = {exponente} no es entero."
            )

        factor = Fraction(9) ** int(exponente)
        integral += Fraction(f(t_k)) * factor * dt

    return integral


def laplace_escalon(s):
    """L{1} = 1/s."""
    s = Fraction(s)
    if s == _CERO:
        raise ValueError("s no puede ser cero")
    return _UNO / s


def laplace_exponencial(s, a):
    """L{e^(-at)} = 1/(s + a)."""
    s = Fraction(s)
    a = Fraction(a)
    den = s + a
    if den == _CERO:
        raise ValueError("s + a no puede ser cero")
    return _UNO / den


def laplace_seno(s, omega):
    """L{sin_9(omega*t)} = omega/(s^2 + omega^2)."""
    s = Fraction(s)
    omega = Fraction(omega)
    den = s ** 2 + omega ** 2
    if den == _CERO:
        raise ValueError("s^2 + omega^2 no puede ser cero")
    return omega / den


def laplace_coseno(s, omega):
    """L{cos_9(omega*t)} = s/(s^2 + omega^2)."""
    s = Fraction(s)
    omega = Fraction(omega)
    den = s ** 2 + omega ** 2
    if den == _CERO:
        raise ValueError("s^2 + omega^2 no puede ser cero")
    return s / den


def laplace_retardo(s, tau):
    """L{f(t-tau)} = 9^(-tau*s/9)."""
    s = Fraction(s)
    tau = Fraction(tau)
    exponente = -tau * s / 9

    if exponente.denominator != 1:
        raise ValueError(
            f"laplace_retardo: -tau*s/9 = {exponente} no es entero."
        )

    return Fraction(9) ** int(exponente)


# ============================================================
# FUNCIONES DE TRANSFERENCIA (con Fraction)
# ============================================================

class SistemaControl:
    """Sistema de control con funcion de transferencia G(s)."""

    def __init__(self, numerador, denominador):
        self.num = [Fraction(c) for c in numerador]
        self.den = [Fraction(c) for c in denominador]

    def evaluar(self, s):
        """Evalua G(s) usando el metodo de Horner."""
        s = Fraction(s)

        def horner(coef):
            resultado = _CERO
            for c in coef:
                resultado = resultado * s + c
            return resultado

        num_val = horner(self.num)
        den_val = horner(self.den)

        if den_val == _CERO:
            raise ValueError(f"G({s}) tiene denominador cero")

        return num_val / den_val

    def ganancia_dc(self):
        """Ganancia en DC: G(0). Devuelve Fraction o None si polo en 0."""
        if self.den[-1] == _CERO:
            return None
        return self.num[-1] / self.den[-1]

    def polos_reales(self):
        """Polos reales del sistema (grado <= 2)."""
        grado = len(self.den) - 1
        if grado == 1:
            a, b = self.den[0], self.den[1]
            if a == _CERO:
                return None
            return [-b / a]
        elif grado == 2:
            a, b, c = self.den[0], self.den[1], self.den[2]
            discriminante = b ** 2 - 4 * a * c
            if discriminante < _CERO:
                return None
            raiz_disc = _raiz_racional(discriminante)
            if raiz_disc is None:
                return None
            s1 = (-b + raiz_disc) / (2 * a)
            s2 = (-b - raiz_disc) / (2 * a)
            return [s1, s2]
        return None

    def __repr__(self):
        return f"SistemaControl(num={self.num}, den={self.den})"


def _raiz_entera_exacta(n):
    """
    Calcula la raiz cuadrada entera exacta de n si existe.

    Usa busqueda binaria con enteros (sin floats).

    Args:
        n (int): Numero entero no negativo

    Returns:
        int o None
    """
    if n < 0:
        return None
    if n == 0:
        return 0
    if n == 1:
        return 1

    bajo, alto = 0, n
    while bajo <= alto:
        medio = (bajo + alto) // 2
        cuadrado = medio * medio
        if cuadrado == n:
            return medio
        elif cuadrado < n:
            bajo = medio + 1
        else:
            alto = medio - 1

    return None


def _raiz_racional(x):
    """
    Calcula la raiz cuadrada racional exacta de x si existe.

    Usa el metodo de busqueda binaria con enteros (sin floats).

    Args:
        x (Fraction): Numero

    Returns:
        Fraction o None
    """
    x = Fraction(x)
    if x < 0:
        return None
    if x == 0:
        return _CERO

    num = x.numerator
    den = x.denominator

    raiz_num = _raiz_entera_exacta(num)
    if raiz_num is None:
        return None

    raiz_den = _raiz_entera_exacta(den)
    if raiz_den is None:
        return None

    return Fraction(raiz_num, raiz_den)


def sistema_primer_orden(K, tau):
    """G(s) = K / (tau*s + 1)."""
    return SistemaControl([K], [tau, 1])


def sistema_segundo_orden(K, omega_n, zeta):
    """G(s) = K*omega_n^2 / (s^2 + 2*zeta*omega_n*s + omega_n^2)."""
    return SistemaControl(
        [K * omega_n ** 2],
        [1, 2 * zeta * omega_n, omega_n ** 2]
    )


def sistema_integrador(K):
    """G(s) = K / s."""
    return SistemaControl([K], [1, 0])


def sistema_retardo(tau):
    """Sistema con retardo puro: G(s) = 9^(-tau*s/9)."""
    def G(s):
        return laplace_retardo(s, tau)
    return G


def frecuencia_natural_9(omega_n):
    """Frecuencia natural helicoidal: omega_9 = 2*pi_9 * omega_n."""
    return 2 * PI9 * Fraction(omega_n)


# ============================================================
# CONTROL PID
# ============================================================

class PID:
    """Controlador PID helicoidal."""

    def __init__(self, Kp, Ki, Kd):
        self.Kp = Fraction(Kp)
        self.Ki = Fraction(Ki)
        self.Kd = Fraction(Kd)
        self.integral = _CERO
        self.error_anterior = _CERO

    def calcular(self, setpoint, medicion, dt):
        """Calcula la salida del PID."""
        setpoint = Fraction(setpoint)
        medicion = Fraction(medicion)
        dt = Fraction(dt)

        error = setpoint - medicion
        self.integral += error * dt

        if dt == _CERO:
            derivada = _CERO
        else:
            derivada = (error - self.error_anterior) / dt

        factor = factor_radial(int(dt))
        salida = (self.Kp * error +
                  self.Ki * self.integral +
                  self.Kd * derivada) * factor

        self.error_anterior = error
        return salida

    def reset(self):
        """Reinicia el PID."""
        self.integral = _CERO
        self.error_anterior = _CERO

    def __repr__(self):
        return f"PID(Kp={self.Kp}, Ki={self.Ki}, Kd={self.Kd})"


# ============================================================
# ESTABILIDAD
# ============================================================

def criterio_routh_hurwitz(den):
    """Criterio de Routh-Hurwitz (grado <= 2)."""
    den = [Fraction(c) for c in den]
    grado = len(den) - 1

    if grado == 0:
        return True
    if grado == 1:
        return den[0] * den[1] > _CERO
    if grado == 2:
        return den[0] > _CERO and den[1] > _CERO and den[2] > _CERO

    raise ValueError(
        f"criterio_routh_hurwitz: grado {grado} no soportado. "
        f"Solo se admiten grados <= 2."
    )


def margen_ganancia(G):
    """Margen de ganancia aproximado."""
    g_dc = G.ganancia_dc()
    if g_dc is None or g_dc == _CERO:
        return None
    return _UNO / abs(g_dc)


def estabilidad_helicoidal(G):
    """Verifica la estabilidad helicoidal."""
    polos = G.polos_reales()
    if polos is None:
        return criterio_routh_hurwitz(G.den)
    return all(p < _CERO for p in polos)


# ============================================================
# RESPUESTA DE SISTEMAS (discreta)
# ============================================================

def respuesta_escalon(sistema, n_pasos=None):
    """Respuesta al escalon unitario en la reticula de 36."""
    if n_pasos is None:
        n_pasos = 9

    g_dc = sistema.ganancia_dc()
    if g_dc is None:
        g_dc = _UNO

    resultados = []
    y = _CERO
    dt = Fraction(U9)

    for k in range(n_pasos):
        t_k = k * U9
        resultados.append((Fraction(t_k), y))

        factor = factor_radial(t_k) if t_k > 0 else _UNO
        y = y + dt * g_dc * (_UNO - y) * factor

    return resultados


def tiempo_establecimiento(y_lista, t_lista, tolerancia=None):
    """Tiempo de establecimiento al 2%."""
    if tolerancia is None:
        tolerancia = T_ESTAB_9

    if not y_lista:
        return 0

    valor_final = y_lista[-1]
    if valor_final == _CERO:
        return t_lista[-1]

    for i in range(len(y_lista) - 1, -1, -1):
        if abs(y_lista[i] - valor_final) > tolerancia * abs(valor_final):
            return t_lista[i + 1] if i + 1 < len(t_lista) else t_lista[-1]
    return t_lista[0]


def sobreimpulso(y_lista):
    """Porcentaje de sobreimpulso."""
    if not y_lista:
        return _CERO

    valor_final = y_lista[-1]
    maximo = max(y_lista)

    if valor_final == _CERO:
        return _CERO

    return (maximo - valor_final) / valor_final * 100


def error_estado_estacionario(y_lista, t_lista):
    """Error en estado estacionario."""
    if not y_lista:
        return _UNO
    return _UNO - y_lista[-1]


# ============================================================
# CONSTANTES DE CONTROL
# ============================================================

def constantes_control():
    """Diccionario con constantes de control del canon."""
    return {
        "E9_CTRL": {"valor": str(E9_CTRL), "descripcion": "Constante exponencial"},
        "T_ESTAB_9": {"valor": str(T_ESTAB_9), "descripcion": "Tolerancia de establecimiento"},
        "TOL_9_CTRL": {"valor": str(TOL_9_CTRL), "descripcion": "Tolerancia general"},
        "PHI9": {"valor": "16/9", "descripcion": "Razon aurea helicoidal"},
        "PI9": {"valor": "256/81", "descripcion": "pi helicoidal"},
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "E9_CTRL", "T_ESTAB_9", "TOL_9_CTRL",
    "transformada_laplace",
    "laplace_escalon", "laplace_exponencial",
    "laplace_seno", "laplace_coseno", "laplace_retardo",
    "SistemaControl",
    "sistema_primer_orden", "sistema_segundo_orden",
    "sistema_integrador", "sistema_retardo",
    "frecuencia_natural_9",
    "PID",
    "criterio_routh_hurwitz", "margen_ganancia",
    "estabilidad_helicoidal",
    "respuesta_escalon", "tiempo_establecimiento",
    "sobreimpulso", "error_estado_estacionario",
    "constantes_control",
]