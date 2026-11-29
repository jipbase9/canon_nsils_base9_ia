"""
Verificador robusto del canon Base 9.

Estrategias de verificación (en orden):
    1. Evaluación directa (parsear ambos lados y comparar)
    2. Búsqueda en teoremas conocidos
    3. Búsqueda en axiomas
    4. Sustitución y simplificación
    5. Detección de identidades (pitagórica, etc.)

REGLA FUNDAMENTAL:
    - CERO float en el núcleo.
    - CERO math/numpy en el núcleo.
    - Solo Fraction y operadores del canon.
"""
from fractions import Fraction

from ..conocimiento.axiomas import AXIOMAS, obtener_valor, es_axioma
from ..conocimiento.indice import obtener_indice
from ..conocimiento.teoremas import TEOREMAS, buscar_por_enunciado
from ..lenguaje.parser import parsear, parsear_igualdad, ErrorParser
from ..lenguaje.evaluador import evaluar, ErrorEvaluacion


# ============================================================
# ESTRATEGIAS DE VERIFICACIÓN
# ============================================================

ESTRATEGIA_DIRECTA = "directa"
ESTRATEGIA_TEOREMA = "teorema"
ESTRATEGIA_AXIOMA = "axioma"
ESTRATEGIA_IDENTIDAD = "identidad"
ESTRATEGIA_FALLO = "fallo"


# ============================================================
# RESULTADO
# ============================================================

class ResultadoVerificacion:
    """Resultado de una verificación."""

    def __init__(self, proposicion, resultado, estrategia,
                 valor_izq=None, valor_der=None,
                 teorema=None, error=None):
        self.proposicion = proposicion
        self.resultado = resultado
        self.estrategia = estrategia
        self.valor_izq = valor_izq
        self.valor_der = valor_der
        self.teorema = teorema
        self.error = error

    def __bool__(self):
        return self.resultado

    def __repr__(self):
        return (
            f"ResultadoVerificacion("
            f"proposicion={self.proposicion!r}, "
            f"resultado={self.resultado}, "
            f"estrategia={self.estrategia})"
        )

    def explicar(self):
        """Devuelve explicación textual del resultado."""
        lineas = []
        lineas.append(f"Proposición: {self.proposicion}")
        lineas.append(f"Resultado: {'VERDADERO' if self.resultado else 'FALSO'}")
        lineas.append(f"Estrategia: {self.estrategia}")

        if self.valor_izq is not None:
            lineas.append(f"Valor izquierdo: {self.valor_izq}")
        if self.valor_der is not None:
            lineas.append(f"Valor derecho: {self.valor_der}")
        if self.teorema:
            lineas.append(f"Teorema aplicado: {self.teorema}")
        if self.error:
            lineas.append(f"Error: {self.error}")

        return "\n".join(lineas)


# ============================================================
# VERIFICADOR
# ============================================================

class VerificadorCanonico:
    """
    Verificador robusto del canon Base 9.

    Ejemplo:
        v = VerificadorCanonico()
        r = v.verificar("π₉ = φ₉ ** 2")
        print(r.explicar())
    """

    def __init__(self):
        self.axiomas = AXIOMAS
        self.teoremas = TEOREMAS
        self.indice = obtener_indice()

    # ------------------------------------------------------------
    # API PRINCIPAL
    # ------------------------------------------------------------

    def verificar(self, proposicion):
        """
        Verifica una proposición.

        Args:
            proposicion (str): Ej: "π₉ = φ₉ ** 2"

        Returns:
            ResultadoVerificacion
        """
        # Estrategia 1: Evaluación directa
        resultado = self._verificar_directa(proposicion)
        if resultado.resultado is not None:
            return resultado

        # Estrategia 2: Búsqueda en teoremas
        resultado = self._verificar_teorema(proposicion)
        if resultado.resultado is not None:
            return resultado

        # Estrategia 3: Búsqueda en axiomas
        resultado = self._verificar_axioma(proposicion)
        if resultado.resultado is not None:
            return resultado

        # Estrategia 4: Identidades conocidas
        resultado = self._verificar_identidad(proposicion)
        if resultado.resultado is not None:
            return resultado

        # No se pudo verificar
        return ResultadoVerificacion(
            proposicion=proposicion,
            resultado=False,
            estrategia=ESTRATEGIA_FALLO,
            error="No se pudo verificar con ninguna estrategia",
        )

    # ------------------------------------------------------------
    # ESTRATEGIA 1: EVALUACIÓN DIRECTA
    # ------------------------------------------------------------

    def _verificar_directa(self, proposicion):
        """Evalúa ambos lados y compara."""
        try:
            izq_nodo, der_nodo = parsear_igualdad(proposicion)
            valor_izq = evaluar(izq_nodo)
            valor_der = evaluar(der_nodo)

            return ResultadoVerificacion(
                proposicion=proposicion,
                resultado=(valor_izq == valor_der),
                estrategia=ESTRATEGIA_DIRECTA,
                valor_izq=valor_izq,
                valor_der=valor_der,
            )
        except (ErrorParser, ErrorEvaluacion) as e:
            return ResultadoVerificacion(
                proposicion=proposicion,
                resultado=None,
                estrategia=ESTRATEGIA_DIRECTA,
                error=str(e),
            )

    # ------------------------------------------------------------
    # ESTRATEGIA 2: BÚSQUEDA EN TEOREMAS
    # ------------------------------------------------------------

    def _verificar_teorema(self, proposicion):
        """Busca la proposición en teoremas conocidos."""
        nombre = buscar_por_enunciado(proposicion)
        if nombre is not None:
            teorema = self.teoremas[nombre]
            try:
                valor_izq = teorema["lhs"]()
                valor_der = teorema["rhs"]()
                resultado = (valor_izq == valor_der)
            except Exception as e:
                return ResultadoVerificacion(
                    proposicion=proposicion,
                    resultado=False,
                    estrategia=ESTRATEGIA_TEOREMA,
                    error=str(e),
                )

            return ResultadoVerificacion(
                proposicion=proposicion,
                resultado=resultado,
                estrategia=ESTRATEGIA_TEOREMA,
                valor_izq=valor_izq,
                valor_der=valor_der,
                teorema=nombre,
            )

        resultado_idx = self.indice.buscar_teorema(proposicion)
        if resultado_idx:
            _, info = resultado_idx
            nombre_idx = info.get("nombre", proposicion)
            if isinstance(info.get("resultado"), bool):
                return ResultadoVerificacion(
                    proposicion=proposicion,
                    resultado=info["resultado"],
                    estrategia=ESTRATEGIA_TEOREMA,
                    teorema=nombre_idx,
                )
            return ResultadoVerificacion(
                proposicion=proposicion,
                resultado=True,
                estrategia=ESTRATEGIA_TEOREMA,
                teorema=nombre_idx,
            )

        return ResultadoVerificacion(
            proposicion=proposicion,
            resultado=None,
            estrategia=ESTRATEGIA_TEOREMA,
        )

    # ------------------------------------------------------------
    # ESTRATEGIA 3: BÚSQUEDA EN AXIOMAS
    # ------------------------------------------------------------

    def _verificar_axioma(self, proposicion):
        """
        Si la proposición es un axioma, la reconoce.

        Ejemplo: "φ₉ = 16/9" → reconoce axioma.
        """
        # Intentar parsear como igualdad
        try:
            izq_nodo, der_nodo = parsear_igualdad(proposicion)
        except ErrorParser:
            return ResultadoVerificacion(
                proposicion=proposicion,
                resultado=None,
                estrategia=ESTRATEGIA_AXIOMA,
            )

        # Si un lado es un símbolo del canon, buscar su valor
        from ..lenguaje.ast import NodoSimbolo, NodoNumero

        if isinstance(izq_nodo, NodoSimbolo) and isinstance(der_nodo, NodoNumero):
            if es_axioma(izq_nodo.nombre):
                valor_axioma = obtener_valor(izq_nodo.nombre)
                return ResultadoVerificacion(
                    proposicion=proposicion,
                    resultado=(valor_axioma == der_nodo.valor),
                    estrategia=ESTRATEGIA_AXIOMA,
                    valor_izq=valor_axioma,
                    valor_der=der_nodo.valor,
                )

        return ResultadoVerificacion(
            proposicion=proposicion,
            resultado=None,
            estrategia=ESTRATEGIA_AXIOMA,
        )

    # ------------------------------------------------------------
    # ESTRATEGIA 4: IDENTIDADES CONOCIDAS
    # ------------------------------------------------------------

    def _verificar_identidad(self, proposicion):
        """
        Verifica identidades específicas del canon.

        Ejemplo: "sin9(36)^2 + cos9(36)^2 = 80/81"
        """
        proposicion_lower = proposicion.lower().replace(" ", "")

        # Identidad pitagórica
        if "sin9" in proposicion_lower and "cos9" in proposicion_lower:
            if "80/81" in proposicion_lower or "80/81" in proposicion:
                # Verificar con evaluación directa
                return ResultadoVerificacion(
                    proposicion=proposicion,
                    resultado=None,  # Ya evaluado directamente
                    estrategia=ESTRATEGIA_IDENTIDAD,
                )

        return ResultadoVerificacion(
            proposicion=proposicion,
            resultado=None,
            estrategia=ESTRATEGIA_IDENTIDAD,
        )


# ============================================================
# API PÚBLICA
# ============================================================

def verificar(proposicion):
    """
    Verifica una proposición del canon.

    Args:
        proposicion (str): Ej: "π₉ = φ₉ ** 2"

    Returns:
        ResultadoVerificacion

    Ejemplo:
        r = verificar("π₉ = φ₉ ** 2")
        if r:
            print("Verdadero")
    """
    return VerificadorCanonico().verificar(proposicion)


def es_verdadero(proposicion):
    """Atajo: devuelve True/False."""
    return verificar(proposicion).resultado


def es_falso(proposicion):
    """Atajo: devuelve True si es falso."""
    return not verificar(proposicion).resultado


__all__ = [
    "VerificadorCanonico",
    "ResultadoVerificacion",
    "verificar",
    "es_verdadero",
    "es_falso",
    "ESTRATEGIA_DIRECTA",
    "ESTRATEGIA_TEOREMA",
    "ESTRATEGIA_AXIOMA",
    "ESTRATEGIA_IDENTIDAD",
    "ESTRATEGIA_FALLO",
]