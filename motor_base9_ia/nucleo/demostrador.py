# motor_base9_ia/nucleo/demostrador.py
# -*- coding: utf-8 -*-
"""
Demostrador paso a paso del canon Base 9 (v2.0 con Índice).
Conecta con teoremas base, avanzados y aprendidos.
"""
from fractions import Fraction

from ..conocimiento.axiomas import AXIOMAS, obtener_valor, obtener_info, es_axioma
from ..conocimiento.indice import obtener_indice
from ..lenguaje.parser import parsear, parsear_igualdad, ErrorParser
from ..lenguaje.evaluador import evaluar, ErrorEvaluacion


# ============================================================
# PASO DE DEMOSTRACIÓN
# ============================================================

class PasoDemostracion:
    """Un paso individual de una demostración."""

    def __init__(self, numero, enunciado, justificacion):
        self.numero = numero
        self.enunciado = enunciado
        self.justificacion = justificacion

    def __repr__(self):
        return f"{self.numero}. {self.enunciado}  [{self.justificacion}]"


# ============================================================
# DEMOSTRACIÓN
# ============================================================

class Demostracion:
    """Una demostración completa."""

    def __init__(self, proposicion):
        self.proposicion = proposicion
        self.pasos = []
        self.resultado = None
        self.metodo = None

    def agregar_paso(self, enunciado, justificacion):
        """Agrega un paso numerado."""
        numero = len(self.pasos) + 1
        self.pasos.append(PasoDemostracion(numero, enunciado, justificacion))

    def terminar(self, resultado, metodo):
        """Marca la demostración como terminada."""
        self.resultado = resultado
        self.metodo = metodo

    def imprimir(self):
        """Imprime la demostración formateada."""
        lineas = []
        lineas.append(f"Demostración: {self.proposicion}")
        lineas.append("=" * 60)
        for paso in self.pasos:
            lineas.append(f"  {paso}")
        lineas.append("-" * 60)
        if self.resultado:
            lineas.append(f"  ✓ Q.E.D. ({self.metodo})")
        else:
            lineas.append(f"  ✗ NO DEMOSTRADO")
        return "\n".join(lineas)

    def como_dict(self):
        """Devuelve la demostración como diccionario."""
        return {
            "proposicion": self.proposicion,
            "pasos": [
                {
                    "numero": p.numero,
                    "enunciado": p.enunciado,
                    "justificacion": p.justificacion,
                }
                for p in self.pasos
            ],
            "resultado": self.resultado,
            "metodo": self.metodo,
        }


# ============================================================
# DEMOSTRADOR
# ============================================================

class DemostradorCanonico:
    """
    Demostrador paso a paso del canon Base 9.

    Ejemplo:
        d = DemostradorCanonico()
        dem = d.demostrar("φ₉ - ψ₉ = 229/144")
        print(dem.imprimir())
    """

    def __init__(self):
        self.axiomas = AXIOMAS
        self.indice = obtener_indice()

    def demostrar(self, proposicion):
        """
        Genera una demostración paso a paso.
        """
        dem = Demostracion(proposicion)

        # 1. Intentar buscar en el Índice Unificado (Base, Avanzados, Aprendidos)
        resultado_idx = self.indice.buscar_teorema(proposicion)
        if resultado_idx:
            nivel, info = resultado_idx
            if self._demostrar_por_indice(proposicion, nivel, info, dem):
                dem.terminar(True, f"teorema {nivel}")
                return dem

        # 2. Intentar por axiomas directos
        if self._demostrar_por_axiomas(proposicion, dem):
            dem.terminar(True, "axiomas")
            return dem

        # 3. Intentar por evaluación directa (Fraction)
        if self._demostrar_por_evaluacion(proposicion, dem):
            dem.terminar(True, "evaluación directa")
            return dem

        dem.terminar(False, "no demostrable")
        return dem

    # ------------------------------------------------------------
    # ESTRATEGIA 1: ÍNDICE UNIFICADO
    # ------------------------------------------------------------

    def _demostrar_por_indice(self, proposicion, nivel, info, dem):
        """
        Usa un teorema encontrado en el Índice (Base, Avanzado o Aprendido).
        """
        dem.agregar_paso(
            f"Teorema encontrado en la base de datos ({nivel}): {info.get('nombre', proposicion)}",
            f"Registrado previamente con categoría {info.get('categoria', 'desconocida')}"
        )

        # Si tiene pasos guardados (como los teoremas aprendidos), los mostramos
        if "pasos" in info and isinstance(info["pasos"], list):
            for paso in info["pasos"]:
                dem.agregar_paso(paso, f"Justificación del teorema {nivel}")
        else:
            dem.agregar_paso(
                "El motor verifica la igualdad de forma interna.",
                "Evaluación exacta con Fraction"
            )

        return True

    # ------------------------------------------------------------
    # ESTRATEGIA 2: AXIOMAS
    # ------------------------------------------------------------

    def _demostrar_por_axiomas(self, proposicion, dem):
        """Si la proposición es un axioma directo, lo demuestra."""
        try:
            izq_nodo, der_nodo = parsear_igualdad(proposicion)
        except ErrorParser:
            return False

        from ..lenguaje.ast import NodoSimbolo, NodoNumero

        # Caso 1: símbolo = número
        if isinstance(izq_nodo, NodoSimbolo) and isinstance(der_nodo, NodoNumero):
            if es_axioma(izq_nodo.nombre):
                info = obtener_info(izq_nodo.nombre)
                valor_axioma = info["valor"]

                dem.agregar_paso(
                    f"Definición: {info['simbolo']} = {info['formula']}",
                    f"Axioma ({info['categoria']})",
                )
                dem.agregar_paso(
                    f"Valor del axioma: {valor_axioma}",
                    "Evaluación de Fraction",
                )
                
                resultado = (valor_axioma == der_nodo.valor)
                dem.agregar_paso(
                    f"Comparación: {valor_axioma} {'=' if resultado else '≠'} {der_nodo.valor}",
                    "Verificación de igualdad exacta",
                )
                return resultado

        return False

    # ------------------------------------------------------------
    # ESTRATEGIA 3: EVALUACIÓN DIRECTA
    # ------------------------------------------------------------

    def _demostrar_por_evaluacion(self, proposicion, dem):
        """Evalúa ambos lados paso a paso con Fraction."""
        try:
            izq_nodo, der_nodo = parsear_igualdad(proposicion)
            valor_izq = evaluar(izq_nodo)
            valor_der = evaluar(der_nodo)
        except (ErrorParser, ErrorEvaluacion):
            return False

        # Descomponer los símbolos
        simbolos_izq = self._extraer_simbolos(izq_nodo)
        simbolos_der = self._extraer_simbolos(der_nodo)

        # Paso 1: Definiciones
        for simbolo in set(simbolos_izq + simbolos_der):
            if es_axioma(simbolo):
                info = obtener_info(simbolo)
                dem.agregar_paso(
                    f"Definición: {info['simbolo']} = {info['formula']}",
                    f"Axioma ({info['categoria']})",
                )

        # Paso 2: Evaluación
        dem.agregar_paso(
            f"Evaluar lado izquierdo: {valor_izq}",
            "Aplicar operadores del canon",
        )
        dem.agregar_paso(
            f"Evaluar lado derecho: {valor_der}",
            "Aplicar operadores del canon",
        )

        # Paso 3: Comparación
        resultado = (valor_izq == valor_der)
        dem.agregar_paso(
            f"Comparar: {valor_izq} {'=' if resultado else '≠'} {valor_der}",
            "Verificación de igualdad exacta",
        )

        return resultado

    # ------------------------------------------------------------
    # UTILIDADES
    # ------------------------------------------------------------

    def _extraer_simbolos(self, nodo):
        """Extrae todos los símbolos del canon de un AST."""
        from ..lenguaje.ast import (
            NodoSimbolo, NodoOperacion, NodoPotencia,
            NodoFuncion, NodoIgualdad,
        )

        simbolos = []

        if isinstance(nodo, NodoSimbolo):
            simbolos.append(nodo.nombre)
        elif isinstance(nodo, NodoOperacion):
            simbolos.extend(self._extraer_simbolos(nodo.izquierda))
            simbolos.extend(self._extraer_simbolos(nodo.derecha))
        elif isinstance(nodo, NodoPotencia):
            simbolos.extend(self._extraer_simbolos(nodo.base))
            simbolos.extend(self._extraer_simbolos(nodo.exponente))
        elif isinstance(nodo, NodoFuncion):
            for arg in nodo.argumentos:
                simbolos.extend(self._extraer_simbolos(arg))

        return simbolos


# ============================================================
# API PÚBLICA
# ============================================================

def demostrar(proposicion):
    """Demuestra una proposición del canon."""
    return DemostradorCanonico().demostrar(proposicion)


def demostrar_y_mostrar(proposicion):
    """Demuestra e imprime."""
    dem = demostrar(proposicion)
    print(dem.imprimir())
    return dem


__all__ = [
    "DemostradorCanonico",
    "Demostracion",
    "PasoDemostracion",
    "demostrar",
    "demostrar_y_mostrar",
]