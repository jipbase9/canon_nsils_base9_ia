# -*- coding: utf-8 -*-
"""
Grafo de conocimiento del canon Base 9.

Carga conjeturas_base9.json y construye un grafo navegable:
    - Nodos = átomos canónicos (φ₉, ψ₉, sin₉(36), ...) con su valor intrínseco
    - Aristas = relaciones verificadas del JSON

REGLA FUNDAMENTAL:
    - Fracciones exactas. CERO float, math, numpy.
    - El valor de un nodo es su VALOR CANÓNICO, no el de la ecuación.
    - El valor de una arista es el de su ecuación.
    - Trigonometría restringida a la RETÍCULA DE 36° (sistema de paso discreto):
      0, 36, 72, 108, 144, 180, 216, 252, 288, 324
    - La tabla trigonométrica se toma de base9/trigonometria.py (fuente de verdad).
"""
import json
import re
from fractions import Fraction
from pathlib import Path

from .nodo import NodoCanon
from .arista import AristaCanon


# ============================================================
# RETÍCULA CANÓNICA (SISTEMA DE PASO DISCRETO)
# ============================================================

RETICULA_36 = frozenset({0, 36, 72, 108, 144, 180, 216, 252, 288, 324})


# ============================================================
# VALORES CANÓNICOS INTRÍNSECOS
# ============================================================

_VALORES_CANONICOS_CACHE = None


def _cargar_valores_canonicos():
    """
    Devuelve un dict {nombre_simbólico: Fraction} con los valores
    intrínsecos del canon Base 9.

    Fuente de verdad:
        - Constantes: base9.constantes
        - Trigonometría: base9.trigonometria (_TABLA_SIN9, _TABLA_COS9, _TABLA_TAN9)

    La identidad pitagórica DEPENDE DEL ÁNGULO en la sección Aritmética:
        - 80/81 cuando (|sin|,|cos|) = (4/9,8/9) o (8/9,4/9)
        - 32/81 cuando (|sin|,|cos|) = (4/9,4/9)
        - 64/81 cuando sin = 0
    En la sección Álgebra, "sin₉²+cos₉² = 80/81" es un átomo estructural.
    """
    global _VALORES_CANONICOS_CACHE
    if _VALORES_CANONICOS_CACHE is not None:
        return _VALORES_CANONICOS_CACHE

    valores = {}

    # ------------------------------------------------------------------
    # Constantes algebraicas, geométricas y físicas
    # ------------------------------------------------------------------
    try:
        from ..constantes import (
            PHI9, PSI9, DELTA9, PI9, T9, E9, N09,
            F0, CS9, C9, U9, THETA9,
        )
        valores.update({
            "φ₉": PHI9,
            "ψ₉": PSI9,
            "δ₉": DELTA9,
            "π₉": PI9,
            "T₉": T9,
            "e₉": E9,
            "N₀₉": N09,
            "f₀": F0,
            "c_s,9": CS9,
            "c₉": Fraction(C9),
            "u₉": Fraction(U9),
            "Θ₉": Fraction(THETA9),
        })
    except ImportError:
        valores.update({
            "φ₉": Fraction(16, 9),
            "ψ₉": Fraction(3, 16),
            "δ₉": Fraction(229, 144),
            "π₉": Fraction(256, 81),
            "T₉": Fraction(1, 3),
            "e₉": Fraction(9),
            "N₀₉": Fraction(9, 10),
            "f₀": Fraction(81, 2),
            "c_s,9": Fraction(342),
            "c₉": Fraction(9),
            "u₉": Fraction(36),
            "Θ₉": Fraction(324),
        })

    # Átomos adicionales del canon (de los tratados)
    valores.update({
        "V₉":           Fraction(9),
        "ℏ₉":           Fraction(81, 16),
        "H₉":           Fraction(81, 16),
        "H₀,₉":         Fraction(1, 9),
        "T_CMB,₉":      Fraction(81, 4),
        "sin₉²+cos₉²":  Fraction(80, 81),
        "¬₉(0)":        Fraction(8), 
        "i₉":           Fraction(0),
    })

    # ------------------------------------------------------------------
    # Trigonométricos — RETÍCULA CANÓNICA DE 36° (paso discreto)
    # Fuente de verdad: base9/trigonometria.py
    # ------------------------------------------------------------------
    try:
        from ..trigonometria import _TABLA_SIN9, _TABLA_COS9, _TABLA_TAN9
        for ang, v in _TABLA_SIN9.items():
            valores[f"sin₉({ang})"] = v
        for ang, v in _TABLA_COS9.items():
            valores[f"cos₉({ang})"] = v
        for ang, v in _TABLA_TAN9.items():
            valores[f"tan₉({ang})"] = v
    except ImportError:
        # Fallback: réplica exacta de la tabla del motor
        valores.update({
            "sin₉(0)":   Fraction(0),
            "sin₉(36)":  Fraction(4, 9),
            "sin₉(72)":  Fraction(8, 9),
            "sin₉(108)": Fraction(4, 9),
            "sin₉(144)": Fraction(0),
            "sin₉(180)": Fraction(-8, 9),
            "sin₉(216)": Fraction(-4, 9),
            "sin₉(252)": Fraction(-4, 9),
            "sin₉(288)": Fraction(8, 9),
            "sin₉(324)": Fraction(0),

            "cos₉(0)":   Fraction(8, 9),
            "cos₉(36)":  Fraction(8, 9),
            "cos₉(72)":  Fraction(4, 9),
            "cos₉(108)": Fraction(-4, 9),
            "cos₉(144)": Fraction(-8, 9),
            "cos₉(180)": Fraction(-4, 9),
            "cos₉(216)": Fraction(4, 9),
            "cos₉(252)": Fraction(-8, 9),
            "cos₉(288)": Fraction(4, 9),
            "cos₉(324)": Fraction(8, 9),

            "tan₉(0)":   Fraction(0),
            "tan₉(36)":  Fraction(1, 2),
            "tan₉(72)":  Fraction(2),
            "tan₉(108)": Fraction(-1),
            "tan₉(144)": Fraction(0),
            "tan₉(180)": Fraction(2),
            "tan₉(216)": Fraction(-1),
            "tan₉(252)": Fraction(1, 2),
            "tan₉(288)": Fraction(2),
            "tan₉(324)": Fraction(0),
        })

    _VALORES_CANONICOS_CACHE = valores
    return valores


# ============================================================
# PATRONES
# ============================================================

# ← CORREGIDO: añadido ¬ al inicio de la clase para capturar ¬₉(0)
PATRON_NOMBRE = re.compile(
    r"""
    [¬A-Za-zα-ωΑ-ΩφψδπℏΘ]              # letra inicial (incluye ¬)
    [A-Za-z0-9_₉₀₁₂₃₄₅₆₇₈]*           # resto: letras, dígitos, subíndices
    (?:\([^)]*\))?                     # argumento entre paréntesis opcional
    (?:,[₉0-9]+)?                      # sufijo tipo ",₉" opcional
    """,
    re.VERBOSE | re.UNICODE,
)

# Detección de operación principal
PATRON_OPERACIONES = [
    ("⊗", "⊗"),
    ("⊙", "⊙"),
    ("⊕", "⊕"),
    ("⊖", "⊖"),
    ("**", "**"),
    ("*", "*"),
    ("/", "/"),
    (" + ", "+"),
    (" - ", "-"),
]

# Detección de ángulo en nombres trigonométricos: sin₉(36) → 36
PATRON_ANGULO_TRIG = re.compile(r"(?:sin₉|cos₉|tan₉)\((\d+)\)")


# ============================================================
# GRAFO
# ============================================================

class GrafoCanon:
    """
    Grafo de conocimiento del canon Base 9.
    """

    def __init__(self):
        self.nodos = {}
        self.aristas = []

        self._por_valor = {}
        self._por_operacion = {}
        self._por_categoria = {}

        self._n_entradas_json = 0
        self._n_verificadas = 0
        self._n_refutadas = 0

        self.errores = []

        self._cargar_canon()

    # ------------------------------------------------------------
    # CARGA DEL CANON
    # ------------------------------------------------------------

    def _cargar_canon(self):
        valores = _cargar_valores_canonicos()
        for nombre, valor in valores.items():
            nodo = NodoCanon(nombre, categoria=self._categorizar(nombre))
            nodo.fijar_valor(valor)
            self.nodos[nombre] = nodo
            self._por_valor.setdefault(valor, set()).add(nombre)

    # ------------------------------------------------------------
    # CARGA DEL JSON
    # ------------------------------------------------------------

    def cargar_json(self, ruta):
        ruta = Path(ruta)
        if not ruta.exists():
            raise FileNotFoundError(f"No existe: {ruta}")

        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)

        self._n_entradas_json = len(datos)

        for i, entrada in enumerate(datos):
            try:
                self._procesar_entrada(entrada)
            except Exception as e:
                self.errores.append((i, entrada.get("Enunciado", "?"), str(e)))

        return self

    def _procesar_entrada(self, entrada):
        enunciado = entrada.get("Enunciado", "")
        izq_str = entrada.get("Fracción izq", "")
        der_str = entrada.get("Fracción der", "")
        estado = entrada.get("Estado", "")
        estrategia = entrada.get("Estrategia", "")
        categoria = entrada.get("Categoría", "desconocida")

        if estado != "verificada":
            self._n_refutadas += 1
            return

        # Rechazar aristas con ángulos fuera de la retícula de 36°
        for m in PATRON_ANGULO_TRIG.finditer(enunciado):
            ang = int(m.group(1))
            if ang not in RETICULA_36:
                self._n_refutadas += 1
                self.errores.append(
                    (0, enunciado, f"ángulo {ang}° fuera de la retícula de 36°")
                )
                return

        self._n_verificadas += 1

        try:
            izq = self._parsear_fraction(izq_str)
            der = self._parsear_fraction(der_str)
        except (ValueError, ZeroDivisionError):
            return

        if izq != der:
            return

        valor = izq

        lhs_nombres, rhs_nombres = self._extraer_nombres(enunciado)
        operacion = self._detectar_operacion(enunciado)

        for nombre in set(lhs_nombres + rhs_nombres):
            self._registrar_nodo(nombre)

        arista = AristaCanon(
            enunciado=enunciado,
            lhs_nombres=lhs_nombres,
            rhs_nombres=rhs_nombres,
            valor=valor,
            operacion=operacion,
            estrategia=estrategia,
            categoria=categoria,
        )
        self.aristas.append(arista)

        nombres_unicos = set(lhs_nombres + rhs_nombres)
        for nombre in nombres_unicos:
            nodo = self.nodos[nombre]
            for otro in nombres_unicos:
                nodo.agregar_arista(otro)

    # ------------------------------------------------------------
    # PARSEO
    # ------------------------------------------------------------

    @staticmethod
    def _parsear_fraction(s):
        s = s.strip()
        if not s:
            raise ValueError("vacío")
        if "/" in s:
            n, d = s.split("/")
            return Fraction(int(n), int(d))
        return Fraction(int(s), 1)

    @staticmethod
    def _extraer_nombres(enunciado):
        if "=" not in enunciado:
            return [], []
        partes = enunciado.split("=", 1)
        lhs_texto = partes[0]
        rhs_texto = partes[1]

        lhs_nombres = _normalizar_nombres(
            m.group(0) for m in PATRON_NOMBRE.finditer(lhs_texto)
            if not _es_numero_literal(m.group(0))
        )
        rhs_nombres = _normalizar_nombres(
            m.group(0) for m in PATRON_NOMBRE.finditer(rhs_texto)
            if not _es_numero_literal(m.group(0))
        )
        return lhs_nombres, rhs_nombres

    # ← CORREGIDO: solo busca operadores en el lado izquierdo del "="
    # para no confundir el "/" de una fracción con el operador división.
    @staticmethod
    def _detectar_operacion(enunciado):
        if "=" not in enunciado:
            return "="
        lhs = enunciado.split("=", 1)[0]
        for simbolo, nombre in PATRON_OPERACIONES:
            if simbolo in lhs:
                return nombre
        return "="

    # ------------------------------------------------------------
    # REGISTRO DE NODOS
    # ------------------------------------------------------------

    def _registrar_nodo(self, nombre):
        if nombre not in self.nodos:
            valor_canonico = self._resolver_valor_canonico(nombre)
            nodo = NodoCanon(nombre, categoria=self._categorizar(nombre))
            if valor_canonico is not None:
                nodo.fijar_valor(valor_canonico)
                self._por_valor.setdefault(valor_canonico, set()).add(nombre)
            self.nodos[nombre] = nodo

        self.nodos[nombre].incrementar_frecuencia()

    @staticmethod
    def _resolver_valor_canonico(nombre):
        valores = _cargar_valores_canonicos()
        return valores.get(nombre)

    @staticmethod
    def _categorizar(nombre):
        if nombre in ("φ₉", "ψ₉", "δ₉", "π₉", "T₉", "e₉", "N₀₉"):
            return "algebra"
        if nombre in ("Θ₉", "u₉"):
            return "geometrica"
        if nombre.startswith(("sin₉", "cos₉", "tan₉")):
            return "trigonometrica"
        if nombre in ("f₀", "c_s,9", "c₉", "ℏ₉", "H₉", "T_CMB,₉", "H₀,₉"):
            return "fisica"
        if nombre == "V₉":
            return "logica"
        return "desconocida"

    # ------------------------------------------------------------
    # ÍNDICES
    # ------------------------------------------------------------

    def _construir_indices(self):
        self._por_operacion = {}
        self._por_categoria = {}

        for a in self.aristas:
            self._por_operacion.setdefault(a.operacion, []).append(a)
            self._por_categoria.setdefault(a.categoria, []).append(a)

    # ------------------------------------------------------------
    # CONSULTAS BÁSICAS
    # ------------------------------------------------------------

    def obtener(self, nombre):
        return self.nodos.get(nombre)

    def valor_de(self, nombre):
        nodo = self.nodos.get(nombre)
        return nodo.valor if nodo else None

    def que_vale(self, valor):
        return self._por_valor.get(Fraction(valor), set())

    def aristas_de(self, nombre):
        return [a for a in self.aristas if a.toca(nombre)]

    # ------------------------------------------------------------
    # ESTADÍSTICAS
    # ------------------------------------------------------------

    def estadisticas(self):
        self._construir_indices()

        return {
            "entradas_json": self._n_entradas_json,
            "verificadas": self._n_verificadas,
            "refutadas": self._n_refutadas,
            "nodos": len(self.nodos),
            "nodos_con_valor": sum(1 for n in self.nodos.values() if n.tiene_valor),
            "aristas": len(self.aristas),
            "valores_distintos": len(self._por_valor),
            "operaciones": {
                op: len(ars) for op, ars in self._por_operacion.items()
            },
            "categorias": {
                cat: len(ars) for cat, ars in self._por_categoria.items()
            },
            "errores_parseo": len(self.errores),
        }

    # ------------------------------------------------------------
    # REPORTES
    # ------------------------------------------------------------

    def reporte(self, verbose=True):
        est = self.estadisticas()
        lineas = []
        lineas.append("=" * 64)
        lineas.append(" GRAFO CANON BASE 9 — REPORTE")
        lineas.append("=" * 64)
        lineas.append(f"  Entradas JSON:       {est['entradas_json']}")
        lineas.append(f"  Verificadas:         {est['verificadas']}")
        lineas.append(f"  Refutadas:           {est['refutadas']}")
        lineas.append(f"  Nodos:               {est['nodos']}")
        lineas.append(f"  Nodos con valor:     {est['nodos_con_valor']}")
        lineas.append(f"  Aristas:             {est['aristas']}")
        lineas.append(f"  Valores distintos:   {est['valores_distintos']}")
        lineas.append("")
        lineas.append("  Operaciones:")
        for op, n in sorted(est["operaciones"].items(), key=lambda x: -x[1]):
            lineas.append(f"    {op:6} → {n}")
        lineas.append("")
        lineas.append("  Categorías:")
        for cat, n in sorted(est["categorias"].items(), key=lambda x: -x[1]):
            lineas.append(f"    {cat:20} → {n}")
        lineas.append("")
        if est["errores_parseo"] > 0:
            lineas.append(f"  ⚠ Errores de parseo: {est['errores_parseo']}")
        lineas.append("=" * 64)

        texto = "\n".join(lineas)
        if verbose:
            print(texto)
        return texto

    def __repr__(self):
        return (
            f"GrafoCanon(nodos={len(self.nodos)}, "
            f"aristas={len(self.aristas)}, "
            f"valores={len(self._por_valor)})"
        )


# ============================================================
# UTILIDADES
# ============================================================

def _es_numero_literal(texto):
    if not texto:
        return False
    return texto[0].isdigit()


def _normalizar_nombres(nombres_iter):
    """
    Fusiona sin₉ + cos₉ consecutivos en "sin₉²+cos₉²".
    """
    nombres = list(nombres_iter)
    resultado = []
    i = 0
    while i < len(nombres):
        if (i + 1 < len(nombres)
                and nombres[i] == "sin₉"
                and nombres[i + 1] == "cos₉"):
            resultado.append("sin₉²+cos₉²")
            i += 2
        else:
            resultado.append(nombres[i])
            i += 1
    return resultado


__all__ = ["GrafoCanon", "RETICULA_36"]