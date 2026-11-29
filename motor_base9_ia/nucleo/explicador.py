# -*- coding: utf-8 -*-
"""
Explicador pedagógico del motor IA.

Toma las demostraciones del DemostradorCanonico y las convierte en
explicaciones con niveles de detalle variables.

NIVELES:
    - "minimo":   Solo el resultado y el método.
    - "breve":    Pasos numerados sin justificación extendida.
    - "formal":   Pasos numerados + justificación técnica.
    - "tutorial": Pasos + justificación + analogía + contexto del canon.
    - "nino":     Lenguaje simple, sin notación técnica.

REGLA FUNDAMENTAL:
    - CERO cálculo aquí. Solo formateo.
    - El cálculo lo hace el demostrador.
    - Este módulo NO modifica proposiciones ni valores.
"""
from fractions import Fraction

from .demostrador import DemostradorCanonico, Demostracion
from ..conocimiento.axiomas import AXIOMAS, es_axioma, obtener_info


# ============================================================
# NIVELES
# ============================================================

NIVEL_MINIMO = "minimo"
NIVEL_BREVE = "breve"
NIVEL_FORMAL = "formal"
NIVEL_TUTORIAL = "tutorial"
NIVEL_NINO = "nino"

NIVELES = [NIVEL_MINIMO, NIVEL_BREVE, NIVEL_FORMAL, NIVEL_TUTORIAL, NIVEL_NINO]


# ============================================================
# GLOSARIO PEDAGÓGICO DEL CANON
# ============================================================

GLOSARIO = {
    "φ₉": "razón áurea helicoidal (16/9)",
    "ψ₉": "conjugado helicoidal (3/16)",
    "δ₉": "discriminante helicoidal (229/144)",
    "π₉": "π helicoidal (256/81)",
    "T₉": "constante temporal (1/3)",
    "e₉": "constante de escala (9)",
    "N₀₉": "factor de normalización (9/10)",
    "Θ₉": "círculo pleno (324°)",
    "u₉": "unidad angular (36°)",
    "f₀": "frecuencia fundamental (81/2 Hz)",
    "c_s,9": "velocidad del sonido (342 m/s = 420₉)",
    "c₉": "velocidad de la luz helicoidal (9)",
    "V₉": "valores de verdad LH9 (9)",
    "ℏ₉": "constante de Dirac helicoidal (81/16)",
    "H₉": "alias de ℏ₉",
    "H₀,₉": "constante de Hubble helicoidal (1/9)",
    "T_CMB,₉": "temperatura CMB helicoidal (81/4)",
}


# ============================================================
# EXPLICACIÓN
# ============================================================

class Explicacion:
    """Resultado de explicar una proposición."""

    def __init__(self, proposicion, demostracion, nivel):
        self.proposicion = proposicion
        self.demostracion = demostracion
        self.nivel = nivel
        self.axiomas = self._detectar_axiomas()
        self.es_axioma = self.axiomas[0] if self.axiomas else None
        self.contextos = {
            s: GLOSARIO.get(s) for s in self.axiomas if s in GLOSARIO
        }

    def _detectar_axiomas(self):
        """
        Devuelve la lista de axiomas presentes en la proposición.

        Orden: por longitud descendente para evitar capturar
        substrings ("sin₉" cuando hay "sin₉²+cos₉²").
        """
        encontrados = []
        simbolos_ordenados = sorted(AXIOMAS.keys(), key=len, reverse=True)
        ya_capturados = []
        for simbolo in simbolos_ordenados:
            if simbolo in self.proposicion:
                # Evitar substrings de un axioma ya capturado
                if any(simbolo in cap for cap in ya_capturados):
                    continue
                encontrados.append(simbolo)
                ya_capturados.append(simbolo)
        return encontrados

    def texto(self):
        """Devuelve el texto formateado según el nivel."""
        if self.nivel == NIVEL_MINIMO:
            return self._texto_minimo()
        if self.nivel == NIVEL_BREVE:
            return self._texto_breve()
        if self.nivel == NIVEL_FORMAL:
            return self._texto_formal()
        if self.nivel == NIVEL_TUTORIAL:
            return self._texto_tutorial()
        if self.nivel == NIVEL_NINO:
            return self._texto_nino()
        return self._texto_formal()

    # ------------------------------------------------------------
    # FORMATOS
    # ------------------------------------------------------------

    def _texto_minimo(self):
        dem = self.demostracion
        estado = "✓ Verdadero" if dem.resultado else "✗ No demostrado"
        return f"{self.proposicion}\n{estado} ({dem.metodo})"

    def _texto_breve(self):
        lineas = [f"Proposición: {self.proposicion}", ""]
        for paso in self.demostracion.pasos:
            lineas.append(f"  {paso.numero}. {paso.enunciado}")
        lineas.append("")
        lineas.append("Q.E.D." if self.demostracion.resultado else "No demostrado.")
        return "\n".join(lineas)

    def _texto_formal(self):
        lineas = []
        lineas.append("=" * 64)
        lineas.append(f"  DEMOSTRACIÓN: {self.proposicion}")
        lineas.append("=" * 64)
        lineas.append("")

        if self.axiomas:
            lineas.append("  Tipo: Proposición con axiomas fundacionales.")
            lineas.append("  Símbolos involucrados:")
            for simbolo in self.axiomas:
                desc = self.contextos.get(simbolo, "—")
                lineas.append(f"    - {simbolo}  →  {desc}")
            lineas.append("")

        lineas.append("  Pasos:")
        lineas.append("")
        for paso in self.demostracion.pasos:
            lineas.append(f"    {paso.numero:2}. {paso.enunciado}")
            lineas.append(f"        [{paso.justificacion}]")
        lineas.append("")
        lineas.append("  " + "-" * 60)

        if self.demostracion.resultado:
            lineas.append(f"  ✓ Q.E.D.  ({self.demostracion.metodo})")
        else:
            lineas.append(f"  ✗ No demostrado  ({self.demostracion.metodo})")

        return "\n".join(lineas)

    def _texto_tutorial(self):
        lineas = []
        lineas.append("╔" + "═" * 62 + "╗")
        lineas.append(f"║  EXPLICACIÓN: {self.proposicion:<44} ║")
        lineas.append("╚" + "═" * 62 + "╝")
        lineas.append("")

        if self.axiomas:
            lineas.append("TIPO: Proposición con axiomas fundacionales.")
            lineas.append("")
            lineas.append("SÍMBOLOS INVOLUCRADOS:")
            for simbolo in self.axiomas:
                desc = self.contextos.get(simbolo, "—")
                lineas.append(f"  - {simbolo} = {desc}")
        else:
            lineas.append("TIPO: Proposición derivada (sin axiomas directos).")
        lineas.append("")

        lineas.append("DEMOSTRACIÓN:")
        lineas.append("")
        for paso in self.demostracion.pasos:
            lineas.append(f"  {paso.numero:2}. {paso.enunciado}")
            lineas.append(f"      ↳ {paso.justificacion}")
        lineas.append("")

        lineas.append("─" * 64)
        if self.demostracion.resultado:
            lineas.append(f"✓ VERDADERO  ·  Método: {self.demostracion.metodo}")
        else:
            lineas.append(f"✗ NO DEMOSTRADO  ·  Método: {self.demostracion.metodo}")
        lineas.append("")

        if self.axiomas:
            lineas.append("NOTA PEDAGÓGICA:")
            if len(self.axiomas) == 1:
                lineas.append(
                    "  Esta proposición se apoya en un axioma fundacional."
                )
            else:
                lineas.append(
                    f"  Esta proposición relaciona {len(self.axiomas)} axiomas."
                )
            lineas.append(
                "  Los axiomas son fundacionales: no se deducen de otros."
            )

        return "\n".join(lineas)

    def _texto_nino(self):
        lineas = []
        lineas.append("─" * 60)
        lineas.append(f"📐 Vamos a ver: {self.proposicion}")
        lineas.append("─" * 60)
        lineas.append("")

        for paso in self.demostracion.pasos:
            lineas.append(f"  Paso {paso.numero}: {paso.enunciado}")
            lineas.append(f"            (porque {paso.justificacion.lower()})")
            lineas.append("")

        if self.demostracion.resultado:
            lineas.append("✅ ¡Listo! Ambos lados son iguales.")
        else:
            lineas.append("❌ Hmm, no pudimos probarlo esta vez.")

        return "\n".join(lineas)


# ============================================================
# API PRINCIPAL
# ============================================================

def explicar(proposicion, nivel=NIVEL_FORMAL):
    """
    Explica una proposición del canon.

    Args:
        proposicion (str): Ej: "φ₉ * ψ₉ = T₉"
        nivel (str): "minimo", "breve", "formal", "tutorial" o "nino"

    Returns:
        Explicacion: Objeto con .texto() para imprimir.
    """
    if nivel not in NIVELES:
        raise ValueError(f"Nivel desconocido: {nivel}. Usa uno de {NIVELES}.")

    dem = DemostradorCanonico().demostrar(proposicion)
    return Explicacion(proposicion, dem, nivel)


def explicar_y_mostrar(proposicion, nivel=NIVEL_FORMAL):
    """Explica e imprime directamente."""
    e = explicar(proposicion, nivel=nivel)
    print(e.texto())
    return e


def comparar_niveles(proposicion):
    """Muestra la misma proposición en todos los niveles."""
    for nivel in NIVELES:
        print()
        print("┌" + "─" * 62 + "┐")
        print(f"│ NIVEL: {nivel:<54} │")
        print("└" + "─" * 62 + "┘")
        print(explicar(proposicion, nivel=nivel).texto())
        print()


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "Explicacion",
    "explicar",
    "explicar_y_mostrar",
    "comparar_niveles",
    "GLOSARIO",
    "NIVEL_MINIMO", "NIVEL_BREVE", "NIVEL_FORMAL",
    "NIVEL_TUTORIAL", "NIVEL_NINO", "NIVELES",
]