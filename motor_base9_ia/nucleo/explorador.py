# -*- coding: utf-8 -*-
"""
Explorador de combinaciones del canon.

Genera combinaciones de constantes con operadores del canon
y detecta igualdades (posibles teoremas).

REGLA FUNDAMENTAL:
    - Lógica en Fraction puro.
    - CERO float.
"""
from fractions import Fraction
from itertools import combinations, product

from ..conocimiento.axiomas import AXIOMAS, obtener_valor
from .conjetura import Conjetura, LibroConjeturas


# ============================================================
# OPERADORES DEL CANON
# ============================================================

OPERADORES = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b if b != 0 else None,
    "**": lambda a, b: a ** int(b) if b.denominator == 1 and b >= 0 and b < 20 else None,
}


# ============================================================
# EXPLORADOR
# ============================================================

class ExploradorCanonico:
    """
    Explora combinaciones de constantes del canon.

    Ejemplo:
        e = ExploradorCanonico()
        resumen = e.explorar_todo()
        libro = e.libro
    """

    def __init__(self):
        self.axiomas = AXIOMAS
        self.simbolos = list(AXIOMAS.keys())
        self.libro = LibroConjeturas()

    # ------------------------------------------------------------
    # EXPLORACIÓN BINARIA
    # ------------------------------------------------------------

    def explorar_binarias(self, max_resultado=1000):
        """Explora combinaciones binarias de constantes."""
        conjeturas = []

        for s1, s2 in combinations(self.simbolos, 2):
            v1 = obtener_valor(s1)
            v2 = obtener_valor(s2)

            for op_nombre, op_func in OPERADORES.items():
                try:
                    resultado = op_func(v1, v2)
                    if resultado is None:
                        continue
                    if abs(resultado) > max_resultado:
                        continue

                    enunciado = f"{s1} {op_nombre} {s2} = {resultado}"
                    conjetura = Conjetura(
                        enunciado=enunciado,
                        valor_izq=resultado,
                        valor_der=resultado,
                        estrategia=f"exploración binaria ({op_nombre})",
                        categoria="Álgebra",
                    )
                    conjeturas.append(conjetura)

                except (ZeroDivisionError, OverflowError, ValueError):
                    continue

                if op_nombre in ["-", "/"]:
                    try:
                        resultado_inv = op_func(v2, v1)
                        if resultado_inv is None:
                            continue
                        if abs(resultado_inv) > max_resultado:
                            continue
                        enunciado = f"{s2} {op_nombre} {s1} = {resultado_inv}"
                        conjetura = Conjetura(
                            enunciado=enunciado,
                            valor_izq=resultado_inv,
                            valor_der=resultado_inv,
                            estrategia=f"exploración binaria ({op_nombre})",
                            categoria="Álgebra",
                        )
                        conjeturas.append(conjetura)
                    except (ZeroDivisionError, OverflowError, ValueError):
                        continue

        return conjeturas

    # ------------------------------------------------------------
    # EXPLORACIÓN DE IGUALDADES
    # ------------------------------------------------------------

    def buscar_igualdades(self, max_resultado=1000):
        """Busca pares de operaciones que den el mismo resultado."""
        resultados = {}

        for s1, s2 in combinations(self.simbolos, 2):
            v1 = obtener_valor(s1)
            v2 = obtener_valor(s2)

            for op_nombre, op_func in OPERADORES.items():
                try:
                    resultado = op_func(v1, v2)
                    if resultado is None:
                        continue
                    if abs(resultado) > max_resultado:
                        continue

                    if resultado not in resultados:
                        resultados[resultado] = []
                    resultados[resultado].append(f"{s1} {op_nombre} {s2}")

                except (ZeroDivisionError, OverflowError, ValueError):
                    continue

        conjeturas = []
        for valor, expresiones in resultados.items():
            if len(expresiones) > 1:
                for i, expr1 in enumerate(expresiones):
                    for expr2 in expresiones[i+1:]:
                        enunciado = f"{expr1} = {expr2}"
                        conjetura = Conjetura(
                            enunciado=enunciado,
                            valor_izq=valor,
                            valor_der=valor,
                            estrategia="búsqueda de igualdades",
                            categoria="Álgebra",
                        )
                        conjeturas.append(conjetura)

        return conjeturas

    # ------------------------------------------------------------
    # EXPLORACIÓN DE CONSTANTES
    # ------------------------------------------------------------

    def buscar_constantes_directas(self):
        """Busca si una combinación de constantes da otra constante."""
        conjeturas = []
        valores_axiomas = {s: obtener_valor(s) for s in self.simbolos}

        for s1, s2 in combinations(self.simbolos, 2):
            v1 = valores_axiomas[s1]
            v2 = valores_axiomas[s2]

            for op_nombre, op_func in OPERADORES.items():
                try:
                    resultado = op_func(v1, v2)
                    if resultado is None:
                        continue
                except (ZeroDivisionError, OverflowError, ValueError):
                    continue

                for s3, v3 in valores_axiomas.items():
                    if s3 in [s1, s2]:
                        continue
                    if resultado == v3:
                        enunciado = f"{s1} {op_nombre} {s2} = {s3}"
                        conjetura = Conjetura(
                            enunciado=enunciado,
                            valor_izq=resultado,
                            valor_der=v3,
                            estrategia="búsqueda de constantes",
                            categoria="Álgebra",
                        )
                        conjeturas.append(conjetura)

        return conjeturas

    # ------------------------------------------------------------
    # EXPLORACIÓN DE POTENCIAS
    # ------------------------------------------------------------

    def buscar_potencias(self, max_exponente=10):
        """Busca potencias de constantes que den otras constantes."""
        conjeturas = []
        valores_axiomas = {s: obtener_valor(s) for s in self.simbolos}

        for s1 in self.simbolos:
            v1 = valores_axiomas[s1]

            for exp in range(1, max_exponente + 1):
                try:
                    resultado = v1 ** exp
                except (OverflowError, ValueError):
                    continue

                for s2, v2 in valores_axiomas.items():
                    if s2 == s1:
                        continue
                    if resultado == v2:
                        enunciado = f"{s1} ** {exp} = {s2}"
                        conjetura = Conjetura(
                            enunciado=enunciado,
                            valor_izq=resultado,
                            valor_der=v2,
                            estrategia="búsqueda de potencias",
                            categoria="Álgebra",
                        )
                        conjeturas.append(conjetura)

        return conjeturas

    # ------------------------------------------------------------
    # EJECUTAR TODAS LAS EXPLORACIONES
    # ------------------------------------------------------------

    def explorar_todo(self, verbose=True):
        """
        Ejecuta todas las exploraciones y agrega al libro.

        Args:
            verbose: si True, imprime progreso

        Returns:
            dict: Resumen de la exploración
        """
        self.libro.limpiar()

        if verbose:
            print("🔍 Explorando combinaciones binarias...")
        binarias = self.explorar_binarias()

        if verbose:
            print("🔍 Buscando igualdades...")
        igualdades = self.buscar_igualdades()

        if verbose:
            print("🔍 Buscando constantes directas...")
        constantes = self.buscar_constantes_directas()

        if verbose:
            print("🔍 Buscando potencias...")
        potencias = self.buscar_potencias()

        todas = binarias + igualdades + constantes + potencias

        if verbose:
            print(f"📚 Agregando {len(todas)} conjeturas al libro...")

        self.libro.agregar_muchas(todas)

        return {
            "binarias": len(binarias),
            "igualdades": len(igualdades),
            "constantes": len(constantes),
            "potencias": len(potencias),
            "total": len(todas),
            "resumen": self.libro.contar(),
        }


# ============================================================
# API PÚBLICA
# ============================================================

def explorar_canon(verbose=True):
    """
    Explora el canon completo y devuelve el libro de conjeturas.

    Returns:
        LibroConjeturas: Libro con todas las conjeturas
    """
    e = ExploradorCanonico()
    e.explorar_todo(verbose=verbose)
    return e.libro


__all__ = [
    "ExploradorCanonico",
    "explorar_canon",
    "OPERADORES",
]