# motor_base9_ia/nucleo/promotor.py
# -*- coding: utf-8 -*-
"""
Promotor de conjeturas a teoremas.
"""
from fractions import Fraction

from .conjetura import Conjetura, ESTADO_VERIFICADA
from .curador import CuradorCanonico, INTERES_ALTO, INTERES_MEDIO
from ..conocimiento.teoremas_aprendidos import (
    TeoremaAprendido,
    BaseTeoremasAprendidos,
    obtener_base,
)


# ============================================================
# PROMOTOR
# ============================================================

class PromotorCanonico:
    """
    Promueve conjeturas a teoremas.
    """

    def __init__(self):
        self.curador = CuradorCanonico()
        self.base = obtener_base()

    def promover(self, conjeturas, min_interes=INTERES_MEDIO, persistir=True):
        """
        Promueve conjeturas a teoremas.
        """
        # 1. Filtrar por interés
        interesantes = self.curador.filtrar_interesantes(
            conjeturas, min_nivel=min_interes
        )

        # 2. Convertir a teoremas
        teoremas = []
        for c in interesantes:
            teorema = self._conjetura_a_teorema(c)
            if teorema is not None:
                teoremas.append(teorema)

        # 3. Agregar a la base (evitando duplicados)
        agregados = self.base.agregar_muchos(teoremas)

        # 4. Persistir
        if persistir and agregados > 0:
            self.base.guardar()

        # 5. Filtrar los que efectivamente se agregaron
        nuevos = [
            t for t in teoremas
            if self.base.obtener(t.nombre) is not None
        ]

        return nuevos

    # ------------------------------------------------------------
    # CONVERSIÓN
    # ------------------------------------------------------------

    def _conjetura_a_teorema(self, conjetura):
        """Convierte una conjetura a teorema."""
        try:
            nombre = self._generar_nombre(conjetura.enunciado)
            enunciado = conjetura.enunciado
            valor_izq = conjetura.valor_izq
            valor_der = conjetura.valor_der

            # Verificar
            if valor_izq != valor_der:
                return None

            # Generar pasos
            pasos = self._generar_pasos(conjetura)

            return TeoremaAprendido(
                nombre=nombre,
                enunciado=enunciado,  # <-- AHORA GUARDAMOS EL ENUNCIADO LEGIBLE
                valor_izq=valor_izq,
                valor_der=valor_der,
                categoria=conjetura.categoria or "Aprendido", # <-- GUARDAMOS LA CATEGORÍA
                pasos=pasos,
                origen=conjetura.estrategia,
            )
        except Exception:
            return None

    def _generar_nombre(self, enunciado):
        """Genera un nombre único para el teorema."""
        # Limpiar el enunciado
        nombre = enunciado.replace(" = ", "_eq_")
        nombre = nombre.replace(" + ", "_plus_")
        nombre = nombre.replace(" - ", "_minus_")
        nombre = nombre.replace(" * ", "_mul_")
        nombre = nombre.replace(" / ", "_div_")
        nombre = nombre.replace(" ** ", "_pow_")
        nombre = nombre.replace(" ", "_")
        nombre = nombre.replace("φ₉", "PHI9")
        nombre = nombre.replace("ψ₉", "PSI9")
        nombre = nombre.replace("π₉", "PI9")
        nombre = nombre.replace("δ₉", "DELTA9")
        nombre = nombre.replace("T₉", "T9")
        nombre = nombre.replace("e₉", "E9")
        nombre = nombre.replace("N₀₉", "N09")
        nombre = nombre.replace("Θ₉", "THETA9")
        nombre = nombre.replace("u₉", "U9")
        nombre = nombre.replace("f₀", "F0")
        nombre = nombre.replace("c_s,9", "CS9")

        # Truncar si es muy largo
        if len(nombre) > 80:
            nombre = nombre[:77] + "..."

        return nombre

    def _generar_pasos(self, conjetura):
        """Genera pasos de demostración."""
        return [
            f"Conjetura descubierta por: {conjetura.estrategia}",
            f"Valor izquierdo: {conjetura.valor_izq}",
            f"Valor derecho: {conjetura.valor_der}",
            f"Comparación: {conjetura.valor_izq} == {conjetura.valor_der}",
            f"Verificado: VERDADERO",
        ]

    # ------------------------------------------------------------
    # REPORTES
    # ------------------------------------------------------------

    def reporte_promocion(self, conjeturas, min_interes=INTERES_MEDIO):
        """Reporte de lo que se promovería."""
        interesantes = self.curador.filtrar_interesantes(
            conjeturas, min_nivel=min_interes
        )

        nuevas = []
        ya_existentes = []
        for c in interesantes:
            nombre = self._generar_nombre(c.enunciado)
            if self.base.obtener(nombre) is not None:
                ya_existentes.append(nombre)
            else:
                nuevas.append(nombre)

        return {
            "total_conjeturas": len(conjeturas),
            "interesantes": len(interesantes),
            "nuevas": len(nuevas),
            "ya_existentes": len(ya_existentes),
        }


# ============================================================
# API PÚBLICA
# ============================================================

def promover(conjeturas, min_interes=INTERES_MEDIO, persistir=True):
    """
    Promueve conjeturas a teoremas.
    """
    p = PromotorCanonico()
    return p.promover(conjeturas, min_interes, persistir)


__all__ = [
    "PromotorCanonico",
    "promover",
]