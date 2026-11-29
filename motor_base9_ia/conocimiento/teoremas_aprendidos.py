# -*- coding: utf-8 -*-
"""
Teoremas aprendidos por el motor IA.

Persistencia de los teoremas descubiertos automáticamente.
Se guardan en un archivo JSON junto a este módulo.

REGLA FUNDAMENTAL:
    - Lógica en Fraction puro.
    - CERO float en el núcleo.
    - Persistencia en JSON (representación de Fraction como str).

CARGA PEREZOSA:
    El JSON NO se carga al importar. Solo se carga la primera vez
    que se accede a `self.teoremas` (o al llamar `contar()`, `listar()`,
    `obtener()`, `agregar()`, etc.).
    Esto evita bloquear el import de `motor_base9_ia` durante ~3s
    cuando el JSON es grande (1700+ teoremas).
"""
import json
from fractions import Fraction
from pathlib import Path
from datetime import datetime


RUTA_TEOREMAS = Path(__file__).parent / "teoremas_aprendidos.json"


def _str_a_fraction(s):
    if "/" in str(s):
        num, den = s.split("/")
        return Fraction(int(num), int(den))
    return Fraction(int(s))


def _fraction_a_str(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return f"{f.numerator}/{f.denominator}"


class TeoremaAprendido:
    def __init__(self, nombre, enunciado, valor_izq, valor_der,
                 categoria="Aprendido", pasos=None, origen="descubridor",
                 timestamp=None):
        self.nombre = nombre
        self.enunciado = enunciado
        self.valor_izq = Fraction(valor_izq)
        self.valor_der = Fraction(valor_der)
        self.categoria = categoria
        self.pasos = pasos or []
        self.origen = origen
        self.timestamp = timestamp or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    def es_verdadero(self):
        return self.valor_izq == self.valor_der

    def como_dict(self):
        return {
            "nombre": self.nombre,
            "enunciado": self.enunciado,
            "valor_izq": _fraction_a_str(self.valor_izq),
            "valor_der": _fraction_a_str(self.valor_der),
            "categoria": self.categoria,
            "pasos": self.pasos,
            "origen": self.origen,
            "timestamp": self.timestamp,
        }

    @classmethod
    def desde_dict(cls, d):
        return cls(
            nombre=d["nombre"],
            enunciado=d["enunciado"],
            valor_izq=_str_a_fraction(d["valor_izq"]),
            valor_der=_str_a_fraction(d["valor_der"]),
            categoria=d.get("categoria", "Aprendido"),
            pasos=d.get("pasos", []),
            origen=d.get("origen", "descubridor"),
            timestamp=d.get("timestamp"),
        )

    def __repr__(self):
        return f"TeoremaAprendido({self.nombre!r})"


class BaseTeoremasAprendidos:
    """
    Base de teoremas aprendidos.

    CARGA PEREZOSA: el JSON solo se lee la primera vez que se accede
    a `self.teoremas`. Hasta entonces, `_cargado = False`.
    """

    def __init__(self, ruta=None):
        self.ruta = ruta or RUTA_TEOREMAS
        self._teoremas = {}       # almacén interno
        self._cargado = False     # bandera de carga

    @property
    def teoremas(self):
        """Acceso perezoso: carga el JSON solo cuando se pide."""
        if not self._cargado:
            self._cargar()
            self._cargado = True
        return self._teoremas

    def _cargar(self):
        if not self.ruta.exists():
            return
        try:
            with open(self.ruta, "r", encoding="utf-8") as f:
                data = json.load(f)
            for nombre, info in data.get("teoremas", {}).items():
                self._teoremas[nombre] = TeoremaAprendido.desde_dict(info)
        except Exception as e:
            print(f"[BaseTeoremasAprendidos] Error al cargar: {e}")

    def guardar(self):
        # Forzar carga antes de guardar para no perder nada
        _ = self.teoremas
        data = {
            "version": "1.0.0",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total": len(self._teoremas),
            "teoremas": {
                nombre: t.como_dict()
                for nombre, t in self._teoremas.items()
            },
        }
        with open(self.ruta, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return self.ruta

    def agregar(self, teorema):
        if teorema.nombre in self.teoremas:
            return False
        self._teoremas[teorema.nombre] = teorema
        return True

    def agregar_muchos(self, teoremas):
        agregados = 0
        for t in teoremas:
            if self.agregar(t):
                agregados += 1
        return agregados

    def obtener(self, nombre):
        return self.teoremas.get(nombre)

    def listar(self):
        return list(self.teoremas.keys())

    def contar(self):
        return len(self.teoremas)

    def limpiar(self):
        self._teoremas = {}
        self._cargado = True

    def listar_por_categoria(self, categoria):
        return [t for t in self.teoremas.values() if t.categoria == categoria]

    def categorias(self):
        return sorted(set(t.categoria for t in self.teoremas.values()))

    def __repr__(self):
        return f"BaseTeoremasAprendidos({len(self._teoremas)} teoremas)"


_BASE = None


def obtener_base():
    """Obtiene la base (singleton). NO carga el JSON hasta que se accede."""
    global _BASE
    if _BASE is None:
        _BASE = BaseTeoremasAprendidos()
    return _BASE


__all__ = [
    "TeoremaAprendido",
    "BaseTeoremasAprendidos",
    "obtener_base",
    "RUTA_TEOREMAS",
]