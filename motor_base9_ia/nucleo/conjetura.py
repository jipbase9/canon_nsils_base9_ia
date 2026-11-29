# -*- coding: utf-8 -*-
"""
Sistema de conjeturas del motor IA.

Una conjetura es una proposición descubierta por el motor
que aún no ha sido verificada como teorema.

REGLA FUNDAMENTAL:
    - Lógica en Fraction puro.
    - CERO float en el núcleo.
    - Presentación dual: Fraction (exacto) + String (legible).
"""
from fractions import Fraction
from datetime import datetime


# ============================================================
# ESTADOS DE UNA CONJETURA
# ============================================================

ESTADO_PENDIENTE = "pendiente"
ESTADO_VERIFICADA = "verificada"
ESTADO_REFUTADA = "refutada"
ESTADO_INTERESANTE = "interesante"


# ============================================================
# CONJETURA
# ============================================================

class Conjetura:
    """
    Una conjetura matemática descubierta por el motor.

    Atributos:
        enunciado: str (proposición legible)
        valor_izq: Fraction
        valor_der: Fraction
        estrategia: str (cómo se descubrió)
        estado: str (pendiente/verificada/refutada/interesante)
        timestamp: str
        categoria: str (opcional)
    """

    def __init__(self, enunciado, valor_izq, valor_der,
                 estrategia="exploración", estado=ESTADO_PENDIENTE,
                 categoria=None):
        self.enunciado = enunciado
        self.valor_izq = valor_izq
        self.valor_der = valor_der
        self.estrategia = estrategia
        self.estado = estado
        self.categoria = categoria
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ------------------------------------------------------------
    # PROPIEDADES BÁSICAS
    # ------------------------------------------------------------

    @property
    def es_verdadera(self):
        """Verifica si la conjetura es verdadera."""
        return self.valor_izq == self.valor_der

    @property
    def error(self):
        """Error absoluto entre los dos lados (Fraction)."""
        return abs(self.valor_izq - self.valor_der)

    # ------------------------------------------------------------
    # PROPIEDADES DUALES (Fraction ↔ String)
    # ------------------------------------------------------------

    @property
    def valor_izq_str(self):
        """Representación string del valor izquierdo."""
        return str(self.valor_izq)

    @property
    def valor_der_str(self):
        """Representación string del valor derecho."""
        return str(self.valor_der)

    @property
    def error_str(self):
        """Representación string del error."""
        return str(self.error)

    @property
    def representacion_dual(self):
        """Devuelve (Fraction, str) para ambos lados."""
        return (
            (self.valor_izq, str(self.valor_izq)),
            (self.valor_der, str(self.valor_der)),
        )

    # ------------------------------------------------------------
    # MÉTODOS DE VERIFICACIÓN
    # ------------------------------------------------------------

    def verificar(self):
        """Verifica la conjetura y actualiza su estado."""
        if self.es_verdadera:
            self.estado = ESTADO_VERIFICADA
        else:
            self.estado = ESTADO_REFUTADA
        return self.estado

    # ------------------------------------------------------------
    # REPRESENTACIONES
    # ------------------------------------------------------------

    def como_fraction(self):
        """Devuelve la conjetura en formato Fraction puro."""
        return {
            "enunciado": self.enunciado,
            "valor_izq": self.valor_izq,
            "valor_der": self.valor_der,
            "estado": self.estado,
            "estrategia": self.estrategia,
            "categoria": self.categoria,
            "es_verdadera": self.es_verdadera,
            "error": self.error,
            "timestamp": self.timestamp,
        }

    def como_string(self):
        """Devuelve la conjetura en formato string legible."""
        return {
            "enunciado": self.enunciado,
            "valor_izq": str(self.valor_izq),
            "valor_der": str(self.valor_der),
            "estado": self.estado,
            "estrategia": self.estrategia,
            "categoria": self.categoria,
            "es_verdadera": self.es_verdadera,
            "error": str(self.error),
            "timestamp": self.timestamp,
        }

    def como_ambos(self):
        """Devuelve ambas representaciones simultáneamente."""
        return {
            "enunciado": self.enunciado,
            "fraccion": {
                "valor_izq": self.valor_izq,
                "valor_der": self.valor_der,
                "error": self.error,
            },
            "string": {
                "valor_izq": str(self.valor_izq),
                "valor_der": str(self.valor_der),
                "error": str(self.error),
            },
            "estado": self.estado,
            "estrategia": self.estrategia,
            "categoria": self.categoria,
            "es_verdadera": self.es_verdadera,
            "timestamp": self.timestamp,
        }

    def como_dict(self):
        """Devuelve la conjetura como diccionario (compatibilidad)."""
        return self.como_string()

    def mostrar(self, formato="ambos"):
        """
        Devuelve una representación textual según el formato.

        Args:
            formato: "fraccion", "string" o "ambos"
        """
        if formato == "fraccion":
            return (
                f"{self.enunciado}  "
                f"[{self.valor_izq} == {self.valor_der}]  "
                f"({self.estado})"
            )
        elif formato == "string":
            return (
                f"{self.enunciado}  "
                f"[{self.valor_izq_str} == {self.valor_der_str}]  "
                f"({self.estado})"
            )
        else:  # ambos
            return (
                f"{self.enunciado}\n"
                f"  Fraction: {self.valor_izq} == {self.valor_der}\n"
                f"  String:   {self.valor_izq_str} == {self.valor_der_str}\n"
                f"  Estado:   {self.estado}  |  "
                f"Estrategia: {self.estrategia}"
            )

    def __repr__(self):
        return f"Conjetura({self.enunciado!r}, {self.estado})"


# ============================================================
# LIBRO DE CONJETURAS
# ============================================================

class LibroConjeturas:
    """
    Colección de conjeturas descubiertas por el motor.

    Persiste en memoria y puede exportarse.
    """

    def __init__(self):
        self.conjeturas = []
        self.verificadas = []
        self.refutadas = []

    # ------------------------------------------------------------
    # AGREGAR
    # ------------------------------------------------------------

    def agregar(self, conjetura):
        """Agrega una conjetura al libro."""
        conjetura.verificar()

        # Evitar duplicados
        for c in self.conjeturas:
            if c.enunciado == conjetura.enunciado:
                return False

        self.conjeturas.append(conjetura)

        if conjetura.estado == ESTADO_VERIFICADA:
            self.verificadas.append(conjetura)
        elif conjetura.estado == ESTADO_REFUTADA:
            self.refutadas.append(conjetura)

        return True

    def agregar_muchas(self, conjeturas):
        """Agrega múltiples conjeturas."""
        agregadas = 0
        for c in conjeturas:
            if self.agregar(c):
                agregadas += 1
        return agregadas

    # ------------------------------------------------------------
    # CONSULTAS
    # ------------------------------------------------------------

    def obtener_verificadas(self):
        """Devuelve solo las conjeturas verificadas."""
        return self.verificadas

    def obtener_refutadas(self):
        """Devuelve solo las conjeturas refutadas."""
        return self.refutadas

    def filtrar_por_categoria(self, categoria):
        """Filtra conjeturas por categoría."""
        return [c for c in self.conjeturas if c.categoria == categoria]

    def filtrar_por_estrategia(self, estrategia):
        """Filtra conjeturas por estrategia."""
        return [c for c in self.conjeturas if c.estrategia == estrategia]

    def contar(self):
        """Cuenta las conjeturas."""
        return {
            "total": len(self.conjeturas),
            "verificadas": len(self.verificadas),
            "refutadas": len(self.refutadas),
        }

    # ------------------------------------------------------------
    # MOSTRAR
    # ------------------------------------------------------------

    def mostrar_todas(self, formato="ambos", limite=None):
        """
        Muestra todas las conjeturas en el formato elegido.

        Args:
            formato: "fraccion", "string" o "ambos"
            limite: máximo de conjeturas a mostrar (None = todas)
        """
        conjeturas = self.conjeturas
        if limite is not None:
            conjeturas = conjeturas[:limite]

        for i, c in enumerate(conjeturas, 1):
            print(f"--- Conjetura {i} ---")
            print(c.mostrar(formato=formato))
            print()

    def mostrar_verificadas(self, formato="ambos", limite=None):
        """Muestra solo las conjeturas verificadas."""
        conjeturas = self.verificadas
        if limite is not None:
            conjeturas = conjeturas[:limite]

        for i, c in enumerate(conjeturas, 1):
            print(f"--- Verificada {i} ---")
            print(c.mostrar(formato=formato))
            print()

    # ------------------------------------------------------------
    # EXPORTAR
    # ------------------------------------------------------------

    def exportar(self):
        """Exporta todas las conjeturas como lista de dicts (string)."""
        return [c.como_string() for c in self.conjeturas]

    def exportar_fraction(self):
        """Exporta todas las conjeturas con valores Fraction."""
        return [c.como_fraction() for c in self.conjeturas]

    def exportar_ambos(self):
        """Exporta todas las conjeturas con ambas representaciones."""
        return [c.como_ambos() for c in self.conjeturas]

    def exportar_tabla(self, solo_verificadas=True):
        """
        Exporta una tabla plana (lista de dicts) para Streamlit/pandas.

        Args:
            solo_verificadas: si True, solo las verificadas
        """
        fuente = self.verificadas if solo_verificadas else self.conjeturas
        return [
            {
                "Enunciado": c.enunciado,
                "Fracción izq": str(c.valor_izq),
                "Fracción der": str(c.valor_der),
                "Error": str(c.error),
                "Estado": c.estado,
                "Estrategia": c.estrategia,
                "Categoría": c.categoria or "—",
                "Timestamp": c.timestamp,
            }
            for c in fuente
        ]

    # ------------------------------------------------------------
    # LIMPIAR
    # ------------------------------------------------------------

    def limpiar(self):
        """Limpia el libro."""
        self.conjeturas = []
        self.verificadas = []
        self.refutadas = []

    def __repr__(self):
        return f"LibroConjeturas({len(self.conjeturas)} conjeturas)"


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "Conjetura",
    "LibroConjeturas",
    "ESTADO_PENDIENTE",
    "ESTADO_VERIFICADA",
    "ESTADO_REFUTADA",
    "ESTADO_INTERESANTE",
]