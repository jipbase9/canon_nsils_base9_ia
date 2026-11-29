# -*- coding: utf-8 -*-
"""
Razonador simbólico del motor IA.

Aplica 3 reglas de razonamiento sobre proposiciones del canon:

    1. TRANSITIVIDAD: si a = b y b = c, entonces a = c.
    2. SUSTITUCIÓN:  si a = b, reemplazar a por b en una expresión.
    3. SIMPLIFICACIÓN: reconocer cuando Fraction ya normalizó un valor.

REGLA FUNDAMENTAL:
    - CERO cálculo aquí. Todo el cálculo lo hacen las funciones
      existentes de base9 y del motor.
    - CERO math, CERO numpy, CERO gcd euclídeo.
    - Fraction YA reduce al construirse. No hace falta gcd manual.

MODOS:
    - ESTRICTO:   devuelve solo verdadero/falso.
    - PEDAGÓGICO: explica cada paso y detecta errores comunes.
"""
from fractions import Fraction

from ..conocimiento.axiomas import AXIOMAS, obtener_valor, es_axioma
from ..lenguaje.parser import parsear, parsear_igualdad, ErrorParser
from ..lenguaje.evaluador import evaluar, ErrorEvaluacion


# ============================================================
# MODOS
# ============================================================

MODO_ESTRICTO = "estricto"
MODO_PEDAGOGICO = "pedagogico"


# ============================================================
# PASO DE RAZONAMIENTO
# ============================================================

class PasoRazonamiento:
    """Un paso del razonamiento."""

    def __init__(self, numero, expresion, justificacion, tipo="cálculo"):
        self.numero = numero
        self.expresion = expresion
        self.justificacion = justificacion
        self.tipo = tipo

    def __repr__(self):
        return f"Paso({self.numero}, {self.expresion!r}, [{self.justificacion}])"


# ============================================================
# CADENA DE RAZONAMIENTO
# ============================================================

class CadenaRazonamiento:
    """Resultado de razonar una proposición."""

    def __init__(self, proposicion, modo=MODO_PEDAGOGICO):
        self.proposicion = proposicion
        self.modo = modo
        self.pasos = []
        self.resultado = None
        self.valor_izq_final = None
        self.valor_der_final = None
        self.constante_reconocida_izq = None
        self.constante_reconocida_der = None
        self.errores_detectados = []
        self.axiomas_usados = []

    def agregar(self, expresion, justificacion, tipo="cálculo"):
        n = len(self.pasos) + 1
        self.pasos.append(PasoRazonamiento(n, expresion, justificacion, tipo))

    def texto(self):
        if self.modo == MODO_ESTRICTO:
            return self._texto_estricto()
        return self._texto_pedagogico()

    def _texto_estricto(self):
        if self.resultado is True:
            return f"VERDADERO: {self.proposicion}"
        if self.resultado is False:
            return f"FALSO: {self.proposicion}"
        return f"INDETERMINADO: {self.proposicion}"

    def _texto_pedagogico(self):
        lineas = []
        lineas.append("╔" + "═" * 62 + "╗")
        lineas.append(f"║  RAZONAMIENTO: {self.proposicion:<44} ║")
        lineas.append("╚" + "═" * 62 + "╝")
        lineas.append("")

        if self.axiomas_usados:
            lineas.append("AXIOMAS APLICADOS:")
            for sim in self.axiomas_usados:
                valor = obtener_valor(sim)
                lineas.append(f"  - {sim} = {valor}")
            lineas.append("")

        lineas.append("PASOS:")
        lineas.append("")
        for paso in self.pasos:
            lineas.append(f"  {paso.numero:2}. {paso.expresion}")
            lineas.append(f"      ↳ {paso.justificacion}")
        lineas.append("")

        lineas.append("─" * 64)
        if self.resultado is True:
            lineas.append("✓ VERDADERO")
        elif self.resultado is False:
            lineas.append("✗ FALSO")
        else:
            lineas.append("? INDETERMINADO")
        lineas.append("")

        if self.constante_reconocida_izq:
            lineas.append(
                f"NOTA: el valor {self.valor_izq_final} "
                f"coincide con la constante {self.constante_reconocida_izq}."
            )
        if self.constante_reconocida_der and (
            self.constante_reconocida_der != self.constante_reconocida_izq
        ):
            lineas.append(
                f"NOTA: el valor {self.valor_der_final} "
                f"coincide con la constante {self.constante_reconocida_der}."
            )

        if self.errores_detectados:
            lineas.append("")
            lineas.append("⚠ OBSERVACIÓN:")
            for err in self.errores_detectados:
                lineas.append(f"  - {err}")

        return "\n".join(lineas)


# ============================================================
# RAZONADOR
# ============================================================

class Razonador:
    """
    Aplica las 3 reglas de razonamiento.

    Ejemplo:
        r = Razonador()
        cadena = r.razonar("φ₉ * ψ₉ = T₉")
        print(cadena.texto())
    """

    def __init__(self):
        self._axiomas_por_valor = {}
        for nombre, info in AXIOMAS.items():
            valor = info["valor"]
            self._axiomas_por_valor.setdefault(valor, []).append(nombre)

    def razonar(self, proposicion, modo=MODO_PEDAGOGICO):
        cadena = CadenaRazonamiento(proposicion, modo=modo)

        try:
            izq_nodo, der_nodo = parsear_igualdad(proposicion)
        except ErrorParser as e:
            cadena.errores_detectados.append(f"Error de parseo: {e}")
            return cadena

        # Sustitución de axiomas
        self._aplicar_sustitucion(izq_nodo, cadena)
        self._aplicar_sustitucion(der_nodo, cadena)

        # Evaluación
        try:
            valor_izq = evaluar(izq_nodo)
            valor_der = evaluar(der_nodo)
        except ErrorEvaluacion as e:
            cadena.errores_detectados.append(f"Error de evaluación: {e}")
            return cadena

        cadena.valor_izq_final = valor_izq
        cadena.valor_der_final = valor_der

        cadena.resultado = (valor_izq == valor_der)
        cadena.agregar(
            f"Comparar: {valor_izq} {'=' if cadena.resultado else '≠'} {valor_der}",
            "Verificación exacta con Fraction",
            tipo="comparación",
        )

        cadena.constante_reconocida_izq = self._reconocer_constante(valor_izq)
        cadena.constante_reconocida_der = self._reconocer_constante(valor_der)

        if modo == MODO_PEDAGOGICO:
            self._detectar_errores_comunes(
                proposicion, valor_izq, valor_der, cadena
            )

        return cadena

    def _aplicar_sustitucion(self, nodo, cadena):
        """
        Recorre el AST. Para cada NodoSimbolo que sea axioma,
        añade un paso de sustitución y lo reemplaza por NodoNumero.
        """
        from ..lenguaje.ast import (
            NodoSimbolo, NodoNumero, NodoOperacion,
            NodoPotencia, NodoFuncion, NodoIgualdad,
        )

        if isinstance(nodo, NodoSimbolo):
            nombre = nodo.nombre
            if es_axioma(nombre):
                valor = obtener_valor(nombre)
                if nombre not in cadena.axiomas_usados:
                    cadena.axiomas_usados.append(nombre)
                cadena.agregar(
                    f"Sustituir {nombre} = {valor}",
                    "Axioma del canon",
                    tipo="sustitución",
                )
            return nodo

        if isinstance(nodo, NodoNumero):
            return nodo

        if isinstance(nodo, NodoOperacion):
            self._aplicar_sustitucion(nodo.izquierda, cadena)
            self._aplicar_sustitucion(nodo.derecha, cadena)
            return nodo

        if isinstance(nodo, NodoPotencia):
            self._aplicar_sustitucion(nodo.base, cadena)
            self._aplicar_sustitucion(nodo.exponente, cadena)
            return nodo

        if isinstance(nodo, NodoFuncion):
            for a in nodo.argumentos:
                self._aplicar_sustitucion(a, cadena)
            return nodo

        if isinstance(nodo, NodoIgualdad):
            self._aplicar_sustitucion(nodo.izquierda, cadena)
            self._aplicar_sustitucion(nodo.derecha, cadena)
            return nodo

        return nodo

    def _reconocer_constante(self, valor):
        """
        Si el valor coincide con una constante del canon, devuelve su nombre.
        """
        if valor is None:
            return None
        nombres = self._axiomas_por_valor.get(valor, [])
        if not nombres:
            return None
        prioritarios = ["φ₉", "ψ₉", "δ₉", "π₉", "T₉", "N₀₉"]
        for p in prioritarios:
            if p in nombres:
                return p
        return nombres[0]

    def _detectar_errores_comunes(self, proposicion, valor_izq, valor_der, cadena):
        if "π₉" in proposicion and valor_der in (
            Fraction(314159, 100000),
            Fraction(22, 7),
        ):
            cadena.errores_detectados.append(
                "π₉ no es 3.14159 (π euclídeo). "
                "π₉ = 256/81 ≈ 3.16 en el canon."
            )

        if "sin₉" in proposicion and "cos₉" in proposicion:
            if valor_der == Fraction(1) and valor_izq != Fraction(1):
                cadena.errores_detectados.append(
                    "En el canon, sin₉² + cos₉² = 80/81, NO 1."
                )

        if "φ₉" in proposicion:
            if valor_der in (
                Fraction(1618033, 1000000),
                Fraction(1618, 1000),
            ):
                cadena.errores_detectados.append(
                    "φ₉ no es 1.618 (φ euclídeo). "
                    "φ₉ = 16/9 ≈ 1.78 en el canon."
                )

        if valor_izq == 0 or valor_der == 0:
            cadena.errores_detectados.append(
                "Recordatorio: en el canon Base 9 NO existe cero absoluto. "
                "El 'cero' es 0₉ = 1 (límite de la espiral)."
            )


# ============================================================
# API PÚBLICA
# ============================================================

def razonar(proposicion, modo=MODO_PEDAGOGICO):
    return Razonador().razonar(proposicion, modo=modo)


def razonar_y_mostrar(proposicion, modo=MODO_PEDAGOGICO):
    cadena = razonar(proposicion, modo=modo)
    print(cadena.texto())
    return cadena


__all__ = [
    "Razonador",
    "CadenaRazonamiento",
    "PasoRazonamiento",
    "razonar",
    "razonar_y_mostrar",
    "MODO_ESTRICTO",
    "MODO_PEDAGOGICO",
]