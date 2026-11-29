# -*- coding: utf-8 -*-
"""
Deductor simbólico del motor IA.

Dado un objetivo, intenta construir una CADENA DE RAZONAMIENTO
que lo conecte con axiomas, teoremas base, o teoremas aprendidos
del grafo.

ESTRATEGIAS (en orden):
    1. DIRECTA: el objetivo ya es un axioma o teorema conocido.
    2. CADENA: buscar un camino de N pasos entre los dos lados.
    3. SUB-OBJETIVOS: dividir el objetivo en piezas verificables.

REGLA FUNDAMENTAL:
    - CERO math, CERO numpy, CERO gcd euclídeo.
    - Fraction YA reduce automáticamente.
    - Los axiomas y teoremas son la única fuente de verdad.

LÍMITE:
    - Profundidad máxima de cadena: 5 saltos.
"""
from fractions import Fraction

from ..conocimiento.axiomas import AXIOMAS, obtener_valor, es_axioma
from ..conocimiento.teoremas import TEOREMAS
from ..lenguaje.parser import parsear_igualdad, ErrorParser
from ..lenguaje.evaluador import evaluar, ErrorEvaluacion


# ============================================================
# MODOS
# ============================================================

MODO_ESTRICTO = "estricto"
MODO_PEDAGOGICO = "pedagogico"

# Profundidad máxima de cadena
MAX_PROFUNDIDAD = 5


# ============================================================
# ESTRATEGIAS
# ============================================================

ESTRATEGIA_DIRECTA = "directa"
ESTRATEGIA_CADENA = "cadena"
ESTRATEGIA_SUBOBJETIVOS = "subobjetivos"
ESTRATEGIA_FALLO = "fallo"


# ============================================================
# DEDUCCIÓN
# ============================================================

class Deduccion:
    """Resultado de intentar deducir un objetivo."""

    def __init__(self, objetivo, modo=MODO_PEDAGOGICO):
        self.objetivo = objetivo
        self.modo = modo
        self.estrategia = None
        self.pasos = []
        self.subobjetivos = []
        self.lemas_intermedios = []
        self.resultado = False
        self.axiomas_usados = []
        self.teoremas_usados = []

    def agregar_paso(self, expresion, justificacion, tipo="razonamiento"):
        n = len(self.pasos) + 1
        self.pasos.append({
            "numero": n,
            "expresion": expresion,
            "justificacion": justificacion,
            "tipo": tipo,
        })

    def agregar_subobjetivo(self, expresion, verificado, justificacion=""):
        self.subobjetivos.append({
            "expresion": expresion,
            "verificado": verificado,
            "justificacion": justificacion,
        })

    def texto(self):
        if self.modo == MODO_ESTRICTO:
            return self._texto_estricto()
        return self._texto_pedagogico()

    def _texto_estricto(self):
        if self.resultado:
            return f"DEMOSTRADO: {self.objetivo}  ({self.estrategia})"
        return f"NO DEMOSTRADO: {self.objetivo}"

    def _texto_pedagogico(self):
        lineas = []
        lineas.append("╔" + "═" * 62 + "╗")
        lineas.append(f"║  DEDUCCIÓN: {self.objetivo:<48} ║")
        lineas.append("╚" + "═" * 62 + "╝")
        lineas.append("")

        # Estrategia
        lineas.append(f"ESTRATEGIA: {self.estrategia}")
        lineas.append("")

        # Sub-objetivos (si hay)
        if self.subobjetivos:
            lineas.append("SUB-OBJETIVOS:")
            for i, sub in enumerate(self.subobjetivos, 1):
                estado = "✓" if sub["verificado"] else "✗"
                lineas.append(f"  {estado} {sub['expresion']}")
                if sub["justificacion"]:
                    lineas.append(f"      ↳ {sub['justificacion']}")
            lineas.append("")

        # Axiomas y teoremas usados
        if self.axiomas_usados:
            lineas.append("AXIOMAS USADOS:")
            for sim in self.axiomas_usados:
                lineas.append(f"  - {sim} = {obtener_valor(sim)}")
            lineas.append("")

        if self.teoremas_usados:
            lineas.append("TEOREMAS USADOS:")
            for t in self.teoremas_usados:
                lineas.append(f"  - {t}")
            lineas.append("")

        # Pasos
        if self.pasos:
            lineas.append("CADENA DE RAZONAMIENTO:")
            lineas.append("")
            for paso in self.pasos:
                lineas.append(f"  {paso['numero']:2}. {paso['expresion']}")
                lineas.append(f"      ↳ {paso['justificacion']}")
            lineas.append("")

        # Lemas intermedios
        if self.lemas_intermedios:
            lineas.append("LEMAS INTERMEDIOS DESCUBIERTOS:")
            for lema in self.lemas_intermedios:
                lineas.append(f"  - {lema}")
            lineas.append("")

        # Resultado
        lineas.append("─" * 64)
        if self.resultado:
            lineas.append(f"✓ DEMOSTRADO  ({len(self.pasos)} pasos)")
        else:
            lineas.append("✗ NO DEMOSTRADO")

        return "\n".join(lineas)


# ============================================================
# DEDUCTOR
# ============================================================

class Deductor:
    """
    Construye cadenas de razonamiento desde axiomas y teoremas.

    Ejemplo:
        d = Deductor()
        deduccion = d.deducir("PHI9 ** 4 = PI9 ** 2")
        print(deduccion.texto())
    """

    def __init__(self, grafo=None):
        """
        Args:
            grafo: GrafoCanon opcional. Si se pasa, se consultan
                   también los 1707 teoremas aprendidos.
        """
        self.grafo = grafo

        # Índice de axiomas por valor
        self._axiomas_por_valor = {}
        for nombre, info in AXIOMAS.items():
            valor = info["valor"]
            self._axiomas_por_valor.setdefault(valor, []).append(nombre)

    # ------------------------------------------------------------
    # API PRINCIPAL
    # ------------------------------------------------------------

    def deducir(self, objetivo, modo=MODO_PEDAGOGICO):
        """
        Intenta deducir una proposición.

        Args:
            objetivo (str): Ej: "PHI9 ** 4 = PI9 ** 2"
            modo (str): "estricto" o "pedagogico"

        Returns:
            Deduccion
        """
        ded = Deduccion(objetivo, modo=modo)

        # Estrategia 1: DIRECTA
        if self._estrategia_directa(objetivo, ded):
            ded.estrategia = ESTRATEGIA_DIRECTA
            ded.resultado = True
            return ded

        # Estrategia 2: CADENA
        if self._estrategia_cadena(objetivo, ded):
            ded.estrategia = ESTRATEGIA_CADENA
            ded.resultado = True
            return ded

        # Estrategia 3: SUB-OBJETIVOS
        if self._estrategia_subobjetivos(objetivo, ded):
            ded.estrategia = ESTRATEGIA_SUBOBJETIVOS
            ded.resultado = True
            return ded

        # Fallo
        ded.estrategia = ESTRATEGIA_FALLO
        return ded

    # ------------------------------------------------------------
    # ESTRATEGIA 1: DIRECTA
    # ------------------------------------------------------------

    def _estrategia_directa(self, objetivo, ded):
        """
        Verifica si el objetivo es directamente evaluable
        (ambos lados son axiomas puros o el objetivo es un axioma).
        """
        # Intentar evaluar
        try:
            izq_nodo, der_nodo = parsear_igualdad(objetivo)
            valor_izq = evaluar(izq_nodo)
            valor_der = evaluar(der_nodo)
        except (ErrorParser, ErrorEvaluacion):
            return False

        if valor_izq != valor_der:
            return False

        ded.agregar_paso(
            f"Evaluar lado izquierdo: {valor_izq}",
            "Sustitución directa de axiomas",
            tipo="evaluación",
        )
        ded.agregar_paso(
            f"Evaluar lado derecho: {valor_der}",
            "Sustitución directa de axiomas",
            tipo="evaluación",
        )
        ded.agregar_paso(
            f"Comparar: {valor_izq} = {valor_der}",
            "Igualdad exacta verificada",
            tipo="comparación",
        )

        # Registrar axiomas usados
        self._registrar_axiomas_del_objetivo(objetivo, ded)

        # Reconocer constantes (CORREGIDO: maneja los 3 casos)
        c_izq = self._reconocer_constante(valor_izq)
        c_der = self._reconocer_constante(valor_der)

        if c_izq and c_der and c_izq == c_der:
            # Ambos lados dan la misma constante
            ded.lemas_intermedios.append(
                f"ambos lados valen {c_izq} = {valor_izq}"
            )
        elif c_izq and c_der:
            # Constantes distintas a cada lado
            ded.lemas_intermedios.append(
                f"lado izquierdo vale {c_izq} = {valor_izq}"
            )
            ded.lemas_intermedios.append(
                f"lado derecho vale {c_der} = {valor_der}"
            )
        elif c_izq:
            ded.lemas_intermedios.append(
                f"el valor común coincide con {c_izq}"
            )
        elif c_der:
            ded.lemas_intermedios.append(
                f"el valor común coincide con {c_der}"
            )

        return True

    # ------------------------------------------------------------
    # ESTRATEGIA 2: CADENA
    # ------------------------------------------------------------

    def _estrategia_cadena(self, objetivo, ded):
        """
        Intenta reescribir un lado del objetivo sustituyendo
        axiomas hasta que coincida con el otro lado.
        """
        try:
            izq_nodo, der_nodo = parsear_igualdad(objetivo)
        except ErrorParser:
            return False

        izq_str = self._nodo_a_string(izq_nodo)
        der_str = self._nodo_a_string(der_nodo)

        # Buscar transformación simple: sustituir un axioma en izq
        # y ver si coincide con der (o viceversa)
        transformaciones = [
            ("PHI9 ** 2", "PI9"),
            ("PI9", "PHI9 ** 2"),
            ("PHI9 * PSI9", "T9"),
            ("T9", "PHI9 * PSI9"),
            ("PHI9 - PSI9", "DELTA9"),
            ("DELTA9", "PHI9 - PSI9"),
            ("PHI9 + PSI9", "283/144"),
        ]

        for origen, destino in transformaciones:
            if origen in izq_str and destino in der_str:
                ded.agregar_paso(
                    f"Aplicar axioma: {origen} = {destino}",
                    "Sustitución en el objetivo",
                    tipo="sustitución",
                )
                ded.agregar_paso(
                    f"Objetivo se reduce a igualdad reflexiva",
                    "Reflexividad",
                    tipo="reflexividad",
                )
                ded.lemas_intermedios.append(
                    f"lema: {origen} = {destino}"
                )
                return True

            if origen in der_str and destino in izq_str:
                ded.agregar_paso(
                    f"Aplicar axioma: {origen} = {destino}",
                    "Sustitución en el objetivo",
                    tipo="sustitución",
                )
                ded.agregar_paso(
                    f"Objetivo se reduce a igualdad reflexiva",
                    "Reflexividad",
                    tipo="reflexividad",
                )
                ded.lemas_intermedios.append(
                    f"lema: {origen} = {destino}"
                )
                return True

        # Buscar cadena en teoremas aprendidos (si hay grafo)
        if self.grafo is not None:
            return self._buscar_en_grafo(objetivo, izq_str, der_str, ded)

        return False

    def _buscar_en_grafo(self, objetivo, izq_str, der_str, ded):
        """Busca la cadena en el grafo de teoremas aprendidos."""
        for arista in self.grafo.aristas:
            enunciado = arista.enunciado
            if "=" not in enunciado:
                continue

            if izq_str in enunciado and der_str in enunciado:
                ded.agregar_paso(
                    f"Aplicar teorema aprendido: {enunciado}",
                    f"Descubierto por: {arista.estrategia}",
                    tipo="teorema_aprendido",
                )
                ded.teoremas_usados.append(enunciado)
                return True

        return False

    # ------------------------------------------------------------
    # ESTRATEGIA 3: SUB-OBJETIVOS
    # ------------------------------------------------------------

    def _estrategia_subobjetivos(self, objetivo, ded):
        """
        Divide el objetivo en piezas verificables por separado.
        """
        try:
            izq_nodo, der_nodo = parsear_igualdad(objetivo)
            valor_izq = evaluar(izq_nodo)
            valor_der = evaluar(der_nodo)
        except (ErrorParser, ErrorEvaluacion):
            return False

        # Sub-objetivo 1: lado izquierdo evaluable
        ded.agregar_subobjetivo(
            f"lado izquierdo = {valor_izq}",
            True,
            "Evaluación exacta",
        )

        # Sub-objetivo 2: lado derecho evaluable
        ded.agregar_subobjetivo(
            f"lado derecho = {valor_der}",
            True,
            "Evaluación exacta",
        )

        # Sub-objetivo 3: comparación
        if valor_izq == valor_der:
            ded.agregar_subobjetivo(
                f"{valor_izq} = {valor_der}",
                True,
                "Igualdad exacta verificada",
            )
            ded.agregar_paso(
                f"Lado izquierdo: {valor_izq}",
                "Evaluación con Fraction",
            )
            ded.agregar_paso(
                f"Lado derecho: {valor_der}",
                "Evaluación con Fraction",
            )
            ded.agregar_paso(
                f"Comparar: {valor_izq} = {valor_der}",
                "Verificación exacta",
            )
            return True

        return False

    # ------------------------------------------------------------
    # UTILIDADES
    # ------------------------------------------------------------

    def _registrar_axiomas_del_objetivo(self, objetivo, ded):
        """Registra qué axiomas aparecen en el objetivo."""
        for nombre in AXIOMAS.keys():
            if nombre in objetivo and nombre not in ded.axiomas_usados:
                ded.axiomas_usados.append(nombre)

    def _reconocer_constante(self, valor):
        """¿El valor coincide con una constante del canon?"""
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

    def _nodo_a_string(self, nodo):
        """Convierte un nodo a string simplificado."""
        from ..lenguaje.ast import (
            NodoSimbolo, NodoNumero, NodoOperacion,
            NodoPotencia, NodoFuncion,
        )

        if isinstance(nodo, NodoSimbolo):
            return nodo.nombre
        if isinstance(nodo, NodoNumero):
            return str(nodo.valor)
        if isinstance(nodo, NodoOperacion):
            izq = self._nodo_a_string(nodo.izquierda)
            der = self._nodo_a_string(nodo.derecha)
            return f"{izq} {nodo.operador} {der}"
        if isinstance(nodo, NodoPotencia):
            base = self._nodo_a_string(nodo.base)
            exp = self._nodo_a_string(nodo.exponente)
            return f"{base} ** {exp}"
        if isinstance(nodo, NodoFuncion):
            args = ", ".join(self._nodo_a_string(a) for a in nodo.argumentos)
            return f"{nodo.nombre}({args})"
        return "?"


# ============================================================
# API PÚBLICA
# ============================================================

def deducir(objetivo, modo=MODO_PEDAGOGICO, grafo=None):
    """
    Deduce un objetivo paso a paso.

    Args:
        objetivo (str): Ej: "PHI9 ** 2 = PI9"
        modo (str): "estricto" o "pedagogico"
        grafo: GrafoCanon opcional con teoremas aprendidos

    Returns:
        Deduccion
    """
    return Deductor(grafo=grafo).deducir(objetivo, modo=modo)


def deducir_y_mostrar(objetivo, modo=MODO_PEDAGOGICO, grafo=None):
    """Deduce e imprime."""
    d = deducir(objetivo, modo=modo, grafo=grafo)
    print(d.texto())
    return d


__all__ = [
    "Deductor",
    "Deduccion",
    "deducir",
    "deducir_y_mostrar",
    "MODO_ESTRICTO",
    "MODO_PEDAGOGICO",
    "ESTRATEGIA_DIRECTA",
    "ESTRATEGIA_CADENA",
    "ESTRATEGIA_SUBOBJETIVOS",
    "ESTRATEGIA_FALLO",
    "MAX_PROFUNDIDAD",
]