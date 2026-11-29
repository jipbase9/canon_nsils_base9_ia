# motor_base9_ia/nucleo/curador.py
# -*- coding: utf-8 -*-
"""
Curador de conjeturas del motor IA (v2.0 con Índice).
"""
from fractions import Fraction

from .conjetura import Conjetura
from ..conocimiento.axiomas import AXIOMAS
from ..conocimiento.indice import obtener_indice

# ============================================================
# CATEGORÍAS DE INTERÉS
# ============================================================
INTERES_ALTO = "alto"
INTERES_MEDIO = "medio"
INTERES_BAJO = "bajo"
INTERES_TRIVIAL = "trivial"

# ============================================================
# CURADOR
# ============================================================

class CuradorCanonico:
    def __init__(self):
        self.axiomas = AXIOMAS
        self.valores_axiomas = {
            s: info["valor"] for s, info in self.axiomas.items()
        }
        self.indice = obtener_indice()

    def curar(self, conjeturas):
        """
        Cura una lista de conjeturas, detectando duplicados en el lote
        y aplicando la sinonimia.
        """
        resultado = {
            INTERES_ALTO: [],
            INTERES_MEDIO: [],
            INTERES_BAJO: [],
            INTERES_TRIVIAL: [],
        }
        
        # Memoria para detectar duplicados en el lote
        vistos = set()

        for c in conjeturas:
            norm = self.indice.normalizar_enunciado(c.enunciado)
            
            # Si la normalización fue exitosa y ya lo vimos, es trivial
            if norm and norm in vistos:
                resultado[INTERES_TRIVIAL].append(c)
                continue
                
            # Seguro anti-fallos: si el resultado es idéntico a otro ya visto
            # (mismo valor y misma estrategia), también es trivial.
            firma_alternativa = (c.valor_izq, c.estrategia)
            if firma_alternativa in vistos:
                resultado[INTERES_TRIVIAL].append(c)
                continue
                
            if norm:
                vistos.add(norm)
            vistos.add(firma_alternativa)

            nivel = self._evaluar_interes(c)
            resultado[nivel].append(c)

        return resultado

    def filtrar_interesantes(self, conjeturas, min_nivel=INTERES_MEDIO):
        orden = {
            INTERES_ALTO: 3,
            INTERES_MEDIO: 2,
            INTERES_BAJO: 1,
            INTERES_TRIVIAL: 0,
        }
        min_orden = orden[min_nivel]
        return [
            c for c in conjeturas
            if orden[self._evaluar_interes(c)] >= min_orden
        ]

    def _evaluar_interes(self, conjetura):
        # 1. Trivial por sinonimia algebraica (e₉ y c₉ juntos)
        if self.indice.contar_sinonimos(conjetura.enunciado) > 0:
            return INTERES_TRIVIAL

        # 2. Trivial por identidad reflexiva (T₉ = T₉)
        if conjetura.enunciado.count("=") == 1:
            izq, der = conjetura.enunciado.split("=", 1)
            if izq.strip() == der.strip():
                return INTERES_TRIVIAL

        # 3. Trivial: resultado es 0 o 1
        if conjetura.valor_izq in [Fraction(0), Fraction(1)]:
            return INTERES_TRIVIAL

        # 4. Trivial: operación con 0 o 1 explícito
        enunciado = conjetura.enunciado
        if any(f" {op} 0" in enunciado or f" 0 {op}" in enunciado
               for op in ["+", "-", "*", "/"]):
            return INTERES_TRIVIAL
        if any(f" {op} 1" in enunciado or f" 1 {op}" in enunciado
               for op in ["+", "-", "*", "/"]):
            return INTERES_TRIVIAL

        # 5. Penalizar potencias que no dan constante canónica
        if "**" in enunciado:
            if not self._es_constante_canon(conjetura.valor_izq):
                return INTERES_BAJO

        # 6. Bajo: operaciones básicas sin + - **
        if "**" not in enunciado and "+" not in enunciado and "-" not in enunciado:
            return INTERES_BAJO

        # 7. Alto: resultado es constante canónica
        if self._es_constante_canon(conjetura.valor_izq):
            return INTERES_ALTO

        # 8. Alto: 3+ constantes distintas
        constantes = self._contar_constantes_unicas(enunciado)
        if constantes >= 3:
            return INTERES_ALTO

        # 9. Medio: 2 constantes
        if constantes >= 2:
            return INTERES_MEDIO

        return INTERES_BAJO

    def _es_constante_canon(self, valor):
        for s, v in self.valores_axiomas.items():
            if valor == v:
                return True
        return False

    def _contar_constantes_unicas(self, enunciado):
        enunciado_limpio = enunciado.replace(" ", "")
        valores_vistos = set()
        for s, info in self.axiomas.items():
            if s.replace(" ", "") in enunciado_limpio:
                valores_vistos.add(info["valor"])
        return len(valores_vistos)

    def reporte(self, conjeturas):
        resultado = self.curar(conjeturas)
        return {
            "alto": len(resultado[INTERES_ALTO]),
            "medio": len(resultado[INTERES_MEDIO]),
            "bajo": len(resultado[INTERES_BAJO]),
            "trivial": len(resultado[INTERES_TRIVIAL]),
        }

def curar(conjeturas):
    return CuradorCanonico().curar(conjeturas)

def filtrar_interesantes(conjeturas, min_nivel=INTERES_MEDIO):
    return CuradorCanonico().filtrar_interesantes(conjeturas, min_nivel)

__all__ = [
    "CuradorCanonico",
    "curar",
    "filtrar_interesantes",
    "INTERES_ALTO",
    "INTERES_MEDIO",
    "INTERES_BAJO",
    "INTERES_TRIVIAL",
]