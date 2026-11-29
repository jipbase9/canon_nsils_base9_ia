# motor_base9_ia/nucleo/tutor.py
# -*- coding: utf-8 -*-
"""
Tutor Matemático del motor IA (v2.0 con Índice Unificado).
"""
from pathlib import Path

from .razonador import Razonador, MODO_PEDAGOGICO as MODO_RAZ
from .deductor import Deductor, MODO_PEDAGOGICO as MODO_DED
from .explicador import Explicacion, NIVEL_FORMAL, NIVEL_TUTORIAL
from ..conocimiento.indice import obtener_indice

# ============================================================
# INTENCIONES
# ============================================================

INTENCION_VERIFICAR = "verificar"
INTENCION_EXPLICAR = "explicar"
INTENCION_RAZONAR = "razonar"
INTENCION_DEDUCIR = "deducir"
INTENCION_DESCONOCIDA = "desconocida"

# Palabras clave para cada intención
VERBOS_VERIFICAR = ["es verdad", "verifica", "verificar", "¿es correcto", "es correcto"]
VERBOS_EXPLICAR = ["explica", "explícame", "explicame", "explicar"]
VERBOS_RAZONAR = ["razona", "razonar", "por qué", "porque", "porque"]
VERBOS_DEDUCIR = ["demuestra", "demostrar", "prueba", "probar", "deduce", "deducir"]

# ============================================================
# TUTOR
# ============================================================

class Tutor:
    """
    Tutor matemático unificado del canon Base 9.
    Ahora usa el Índice Canónico para tener acceso a los 498 teoremas promovidos.
    """

    def __init__(self, verbose=False):
        self.verbose = verbose
        # Cargamos el Índice Unificado (singleton)
        self.indice = obtener_indice()
        
        # Instanciar módulos internos (el deductor ya usa el índice)
        self.razonador = Razonador()
        self.deductor = Deductor()

    # ------------------------------------------------------------
    # API DE ALTO NIVEL
    # ------------------------------------------------------------

    def preguntar(self, texto, mostrar=True):
        intencion, proposicion = self._detectar_intencion(texto)

        if intencion == INTENCION_VERIFICAR:
            resultado = self.verificar(proposicion)
        elif intencion == INTENCION_EXPLICAR:
            resultado = self.explicar(proposicion, nivel=NIVEL_TUTORIAL)
        elif intencion == INTENCION_RAZONAR:
            resultado = self.razonar(proposicion)
        elif intencion == INTENCION_DEDUCIR:
            resultado = self.deducir(proposicion)
        else:
            # Por defecto: deducir (es el más completo)
            resultado = self.deducir(proposicion)

        if mostrar:
            print(resultado.texto())

        return resultado

    # ------------------------------------------------------------
    # DETECCIÓN DE INTENCIÓN (Mejorada)
    # ------------------------------------------------------------

    def _detectar_intencion(self, texto):
        texto_lower = texto.lower()

        # 1. Primero, aislar la proposición matemática (buscando el '=')
        if "=" in texto:
            # Tomamos desde la primera palabra matemática hasta el final
            # Esto es una heurística simple: si hay un =, asumimos que la proposición está ahí.
            partes = texto.split("=")
            # Reconstruimos la proposición
            proposicion = "=".join(partes).strip()
            # Limpiamos signos de interrogación
            proposicion = proposicion.replace("¿", "").replace("?", "").strip()
        else:
            proposicion = texto

        # 2. Detectar el verbo (para saber el método)
        for verbo in VERBOS_VERIFICAR:
            if verbo in texto_lower:
                return INTENCION_VERIFICAR, self._limpiar_texto(proposicion)

        for verbo in VERBOS_EXPLICAR:
            if verbo in texto_lower:
                return INTENCION_EXPLICAR, self._limpiar_texto(proposicion)

        for verbo in VERBOS_RAZONAR:
            if verbo in texto_lower:
                return INTENCION_RAZONAR, self._limpiar_texto(proposicion)

        for verbo in VERBOS_DEDUCIR:
            if verbo in texto_lower:
                return INTENCION_DEDUCIR, self._limpiar_texto(proposicion)

        return INTENCION_DESCONOCIDA, self._limpiar_texto(proposicion)

    def _limpiar_texto(self, texto):
        """Limpia espacios, comas y puntos residuales."""
        resultado = texto.strip(" .,:;")
        if resultado.lower().startswith("que "):
            resultado = resultado[4:]
        return resultado.strip()

    # ------------------------------------------------------------
    # MÉTODOS DIRECTOS
    # ------------------------------------------------------------

    def verificar(self, proposicion, modo=MODO_RAZ):
        return self.razonador.razonar(proposicion, modo=modo)

    def razonar(self, proposicion, modo=MODO_RAZ):
        return self.razonador.razonar(proposicion, modo=modo)

    def deducir(self, objetivo, modo=MODO_DED):
        return self.deductor.deducir(objetivo, modo=modo)

    def explicar(self, proposicion, nivel=NIVEL_FORMAL):
        from .explicador import explicar as _explicar
        return _explicar(proposicion, nivel=nivel)

    # ------------------------------------------------------------
    # CONSULTAS AL ÍNDICE (Nuevas capacidades)
    # ------------------------------------------------------------

    def buscar_en_indice(self, proposicion):
        """Busca directamente en los 498 teoremas promovidos."""
        return self.indice.buscar_teorema(proposicion)

    def resumen_indice(self):
        """Devuelve el resumen del conocimiento cargado."""
        return self.indice.resumen()

    # ------------------------------------------------------------
    # INFO
    # ------------------------------------------------------------

    def __repr__(self):
        resumen = self.resumen_indice()
        return f"Tutor(Axiomas: {resumen['axiomas']}, Teoremas: {resumen['total_teoremas']})"


# ============================================================
# FUNCIONES DE CONVENIENCIA
# ============================================================

def tutor_rapido(verbose=False):
    return Tutor(verbose=verbose)

def preguntar(texto, mostrar=True):
    t = Tutor()
    return t.preguntar(texto, mostrar=mostrar)

__all__ = [
    "Tutor",
    "tutor_rapido",
    "preguntar",
    "INTENCION_VERIFICAR",
    "INTENCION_EXPLICAR",
    "INTENCION_RAZONAR",
    "INTENCION_DEDUCIR",
    "INTENCION_DESCONOCIDA",
    "VERBOS_VERIFICAR",
    "VERBOS_EXPLICAR",
    "VERBOS_RAZONAR",
    "VERBOS_DEDUCIR",
]