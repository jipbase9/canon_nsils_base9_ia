# motor_base9_ia/conocimiento/indice.py
# -*- coding: utf-8 -*-
"""
Índice Unificado de Conocimiento del Canon Base 9.
Respeta la notación exacta del canon (subíndices incluidos).
Prioriza la carga de 'teoremas_aprendidos.json' (curado) sobre 'conjeturas_base9.json'.
"""
from fractions import Fraction
import json
from pathlib import Path

from .axiomas import AXIOMAS
from .teoremas import TEOREMAS
from .integrador import TEOREMAS_AVANZADOS


# ============================================================
# OPERADORES CONMUTATIVOS DEL CANON
# ============================================================

OPERADORES_CONMUTATIVOS = {"+", "*", "⊗", "⊕"}
OPERADORES_NO_CONMUTATIVOS = {"-", "/", "⊖", "⊙", "**"}


# ============================================================
# ÍNDICE CANÓNICO
# ============================================================

class IndiceCanonico:
    def __init__(self, cargar_aprendidos=True):
        self.axiomas = AXIOMAS
        self.teoremas_base = TEOREMAS
        self.teoremas_avanzados = TEOREMAS_AVANZADOS
        self.teoremas_aprendidos = (
            self._cargar_aprendidos() if cargar_aprendidos else {}
        )

        self._por_valor = self._construir_indice_por_valor()
        self._sinonimos = self._detectar_sinonimos()
        self._por_constante = self._construir_indice_por_constante()
        self._por_enunciado = self._construir_indice_por_enunciado()

    def _cargar_aprendidos(self):
        """
        Carga el archivo de teoremas aprendidos.
        Prioriza ESTRICTAMENTE 'teoremas_aprendidos.json' (el archivo curado).
        """
        rutas_posibles = [
            # 1. Prioridad Máxima: El archivo curado en la carpeta de conocimiento
            Path("motor_base9_ia/conocimiento/teoremas_aprendidos.json"),
            Path("teoremas_aprendidos.json"),
            
            # 2. Fallback: El archivo ciego en la raíz (solo si el primero no existe)
            Path("conjeturas_base9.json"),
        ]
        
        for ruta in rutas_posibles:
            if ruta.exists():
                try:
                    with open(ruta, "r", encoding="utf-8") as f:
                        data = json.load(f)
                    
                    # Si es una lista directa (formato de conjeturas_base9.json)
                    if isinstance(data, list):
                        return {
                            item["Enunciado"]: item 
                            for item in data 
                            if isinstance(item, dict) and "Enunciado" in item
                        }
                    
                    # Si es un diccionario con la clave "teoremas" (formato de teoremas_aprendidos.json)
                    if isinstance(data, dict) and "teoremas" in data:
                        return data["teoremas"]
                        
                    return data
                    
                except (json.JSONDecodeError, IOError):
                    continue
        return {}

    def _construir_indice_por_valor(self):
        grupos = {}
        for nombre, info in self.axiomas.items():
            v = info["valor"]
            grupos.setdefault(v, []).append(nombre)
        return grupos

    def _detectar_sinonimos(self):
        return {
            v: nombres for v, nombres in self._por_valor.items()
            if len(nombres) > 1
        }

    def _construir_indice_por_constante(self):
        indice = {}
        todos = self._todos_los_teoremas()
        for nombre, info in todos.items():
            enunciado = info.get("enunciado") or info.get("Enunciado") or info.get("nombre", "")
            for const in self.axiomas:
                if const in enunciado:
                    indice.setdefault(const, []).append(nombre)
        return indice

    def _construir_indice_por_enunciado(self):
        indice = {}
        todos = self._todos_los_teoremas()
        for nombre, info in todos.items():
            enunciado = info.get("enunciado") or info.get("Enunciado") or info.get("nombre", "")
            norm = self.normalizar_enunciado(enunciado)
            if norm:
                indice.setdefault(norm, []).append(nombre)
        return indice

    def _todos_los_teoremas(self):
        todos = {}
        todos.update(self.teoremas_base)
        todos.update(self.teoremas_avanzados)
        todos.update(self.teoremas_aprendidos)
        return todos

    def es_sinonimo(self, nombre_a, nombre_b):
        if nombre_a not in self.axiomas or nombre_b not in self.axiomas:
            return False
        if nombre_a == nombre_b:
            return False
        return self.axiomas[nombre_a]["valor"] == self.axiomas[nombre_b]["valor"]

    def son_sinonimos_de(self, nombre):
        if nombre not in self.axiomas:
            return []
        v = self.axiomas[nombre]["valor"]
        return [n for n in self._por_valor.get(v, []) if n != nombre]

    def contar_sinonimos(self, enunciado):
        """
        Cuenta redundancias (sinónimos) respetando los subíndices del canon.
        Solo elimina los espacios para hacer la comparación exacta.
        """
        enunciado_limpio = enunciado.replace(" ", "")
        nombres_encontrados = []
        
        for nombre, info in self.axiomas.items():
            nombre_limpio = nombre.replace(" ", "")
            if nombre_limpio in enunciado_limpio:
                nombres_encontrados.append(nombre)

        if len(nombres_encontrados) < 2:
            return 0
            
        valores = [self.axiomas[n]["valor"] for n in nombres_encontrados]
        return len(valores) - len(set(valores))

    def normalizar_enunciado(self, enunciado):
        """
        Normaliza el enunciado para detectar duplicados por conmutatividad.
        Elimina todos los espacios al final para máxima robustez.
        """
        if "=" not in enunciado:
            return ""
        partes = enunciado.split("=", 1)
        if len(partes) != 2:
            return ""
        
        izq = partes[0].strip()
        der = partes[1].strip()

        for op in OPERADORES_CONMUTATIVOS:
            if f" {op} " in izq:
                operandos = [x.strip() for x in izq.split(f" {op} ")]
                if len(operandos) == 2:
                    operandos.sort()
                    izq = f" {op} ".join(operandos)
                    break
        
        # Retornamos sin espacios para evitar fallos de comparación
        return f"{izq}={der}".replace(" ", "")

    def son_conmutativos(self, enunciado_a, enunciado_b):
        return self.normalizar_enunciado(enunciado_a) == self.normalizar_enunciado(enunciado_b)

    def buscar_teorema(self, enunciado_o_nombre):
        """
        Busca en los tres niveles: base, avanzados, aprendidos.
        Limpia los espacios para evitar fallos de formato.
        """
        # 1. Búsqueda por nombre exacto (si ya lo conocemos)
        if enunciado_o_nombre in self.teoremas_base:
            return ("base", self.teoremas_base[enunciado_o_nombre])
        if enunciado_o_nombre in self.teoremas_avanzados:
            return ("avanzado", self.teoremas_avanzados[enunciado_o_nombre])
        if enunciado_o_nombre in self.teoremas_aprendidos:
            return ("aprendido", self.teoremas_aprendidos[enunciado_o_nombre])

        # 2. Búsqueda por enunciado normalizado (ignorando espacios)
        norm_buscado = self.normalizar_enunciado(enunciado_o_nombre)
        if norm_buscado in self._por_enunciado:
            nombre_real = self._por_enunciado[norm_buscado][0]
            return self.buscar_teorema(nombre_real)

        return None

    def teoremas_con(self, constante):
        return self._por_constante.get(constante, [])

    def resumen(self):
        return {
            "axiomas": len(self.axiomas),
            "teoremas_base": len(self.teoremas_base),
            "teoremas_avanzados": len(self.teoremas_avanzados),
            "teoremas_aprendidos": len(self.teoremas_aprendidos),
            "total_teoremas": (
                len(self.teoremas_base)
                + len(self.teoremas_avanzados)
                + len(self.teoremas_aprendidos)
            ),
            "grupos_sinonimos": len(self._sinonimos),
            "sinonimos_totales": sum(
                len(g) - 1 for g in self._sinonimos.values()
            ),
        }

    def reporte_sinonimos(self):
        return {
            str(valor): nombres
            for valor, nombres in self._sinonimos.items()
        }


_indice_global = None

def obtener_indice():
    global _indice_global
    if _indice_global is None:
        _indice_global = IndiceCanonico()
    return _indice_global

__all__ = [
    "IndiceCanonico",
    "obtener_indice",
    "OPERADORES_CONMUTATIVOS",
    "OPERADORES_NO_CONMUTATIVOS",
]