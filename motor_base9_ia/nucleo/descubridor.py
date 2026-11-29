# -*- coding: utf-8 -*-
"""
Descubridor de patrones del canon Base 9.

Detecta patrones matemáticos en las constantes y operaciones
del canon. Genera nuevas conjeturas y las clasifica por interés.

NOVEDAD v2.0:
    - Modo de Descubrimiento Dirigido (Heurístico).
    - Modo de Descubrimiento desde Semillas (2ª Generación).
    - Usa el Índice Unificado para no repetir conjeturas conocidas.

REGLA FUNDAMENTAL:
    - Lógica en Fraction puro.
    - CERO float.
"""
from fractions import Fraction

from ..conocimiento.axiomas import AXIOMAS, obtener_valor
from ..conocimiento.teoremas import TEOREMAS
from ..conocimiento.indice import obtener_indice
from .explorador import ExploradorCanonico, OPERADORES
from .conjetura import Conjetura, LibroConjeturas, ESTADO_VERIFICADA


# ============================================================
# TIPOS DE PATRONES
# ============================================================

PATRON_MI_9 = "múltiplo de 9"
PATRON_FRACCION_9 = "fracción de 9"
PATRON_PHI9 = "relación φ₉"
PATRON_PI9 = "relación π₉"
PATRON_T9 = "relación T₉"
PATRON_POTENCIA = "potencia"
PATRON_INVERSO = "inverso"


# ============================================================
# DESCUBRIDOR
# ============================================================

class DescubridorCanonico:
    """
    Descubre patrones y conjeturas en el canon.
    """

    def __init__(self):
        self.explorador = ExploradorCanonico()
        self.libro = LibroConjeturas()
        self.patrones = {}
        self.indice = obtener_indice()

    # ------------------------------------------------------------
    # DESCUBRIMIENTO CIEGO (EL ORIGINAL)
    # ------------------------------------------------------------

    def descubrir(self, verbose=True):
        """
        Ejecuta todas las exploraciones ciegas (todas las combinaciones).
        """
        if verbose:
            print("=" * 60)
            print(" DESCUBRIDOR CIEGO - CANON BASE 9")
            print("=" * 60)
            print()

        resumen = self.explorador.explorar_todo(verbose=verbose)
        self.libro = self.explorador.libro
        self._clasificar_patrones()

        if verbose:
            print()
            print("=" * 60)
            print(" DESCUBRIMIENTO COMPLETO")
            print("=" * 60)
            print(f"  Conjeturas totales:    {resumen['resumen']['total']}")
            print(f"  Verificadas:           {resumen['resumen']['verificadas']}")
            print(f"  Refutadas:             {resumen['resumen']['refutadas']}")
            print(f"  Patrones detectados:   {len(self.patrones)}")
            print()

        return self.libro

    # ------------------------------------------------------------
    # DESCUBRIMIENTO DIRIGIDO (HUÉRFANAS)
    # ------------------------------------------------------------

    def descubrir_dirigido(self, verbose=True):
        """
        Explora el canon de forma inteligente.
        - Consulta el Índice para no repetir conjeturas.
        - Prioriza las constantes menos conectadas.
        """
        if verbose:
            print("=" * 60)
            print(" DESCUBRIDOR DIRIGIDO - CANON BASE 9")
            print("=" * 60)

        # 1. Encontrar las constantes "huérfanas"
        conteo_conexiones = {}
        for const in AXIOMAS:
            conteo_conexiones[const] = len(self.indice.teoremas_con(const))

        constantes_ordenadas = sorted(conteo_conexiones.items(), key=lambda x: x[1])
        
        if verbose:
            print("Constantes menos exploradas (Huérfanas):")
            for c, n in constantes_ordenadas[:5]:
                print(f"  - {c}: {n} conexiones")
            print("-" * 60)

        nuevas = 0
        descartadas_por_indice = 0

        # 2. Explorar priorizando las huérfanas
        huerfanas = [c for c, _ in constantes_ordenadas[:15]]
        todas = list(AXIOMAS.keys())

        for const_a in huerfanas:
            for const_b in todas:
                if const_a == const_b:
                    continue
                
                val_a = AXIOMAS[const_a]["valor"]
                val_b = AXIOMAS[const_b]["valor"]

                for op_nombre, op_func in OPERADORES.items():
                    try:
                        resultado = op_func(val_a, val_b)
                        if resultado is None:
                            continue
                    except Exception:
                        continue

                    enunciado = f"{const_a} {op_nombre} {const_b} = {resultado}"

                    if self.indice.buscar_teorema(enunciado):
                        descartadas_por_indice += 1
                        continue

                    c = Conjetura(
                        enunciado=enunciado,
                        valor_izq=resultado,
                        valor_der=resultado,
                        estrategia=f"búsqueda dirigida ({op_nombre})",
                        categoria="Álgebra"
                    )
                    if self.libro.agregar(c):
                        nuevas += 1
                        if verbose and nuevas <= 10:
                            print(f"  🌟 Nueva conjetura: {enunciado}")

        if verbose:
            print("-" * 60)
            print(f"Resultados de la exploración dirigida:")
            print(f"  Nuevas conjeturas encontradas: {nuevas}")
            print(f"  Descartadas (ya existían en el Índice): {descartadas_por_indice}")
            print("=" * 60)

        self._clasificar_patrones()
        return self.libro

    # ------------------------------------------------------------
    # DESCUBRIMIENTO DESDE SEMILLAS (2ª GENERACIÓN)
    # ------------------------------------------------------------

    def descubrir_desde_semillas(self, semillas, verbose=True):
        """
        Explora a partir de una lista de semillas (enunciados de joyas).
        
        Args:
            semillas: Lista de strings (enunciados de teoremas)
            verbose: Si True, imprime progreso
        """
        if verbose:
            print("=" * 60)
            print(" DESCUBRIMIENTO DESDE SEMILLAS (2ª Generación)")
            print("=" * 60)
            print(f" Semillas iniciales: {len(semillas)}")
            print("-" * 60)

        # 1. Extraer las constantes únicas de las semillas
        constantes_semilla = set()
        for enunciado in semillas:
            for const in AXIOMAS.keys():
                if const in enunciado:
                    constantes_semilla.add(const)

        if verbose:
            print(f" Constantes detectadas en las semillas: {len(constantes_semilla)}")
            if constantes_semilla:
                print(f"   {list(constantes_semilla)[:10]}...")

        # 2. Explorar combinaciones entre esas constantes y todas las demás
        nuevas = 0
        descartadas = 0
        todas = list(AXIOMAS.keys())

        for const_a in constantes_semilla:
            for const_b in todas:
                if const_a == const_b:
                    continue
                
                val_a = AXIOMAS[const_a]["valor"]
                val_b = AXIOMAS[const_b]["valor"]

                for op_nombre, op_func in OPERADORES.items():
                    try:
                        resultado = op_func(val_a, val_b)
                        if resultado is None:
                            continue
                    except Exception:
                        continue

                    enunciado = f"{const_a} {op_nombre} {const_b} = {resultado}"

                    # Filtro de memoria: ¿Ya lo conocemos?
                    if self.indice.buscar_teorema(enunciado):
                        descartadas += 1
                        continue

                    c = Conjetura(
                        enunciado=enunciado,
                        valor_izq=resultado,
                        valor_der=resultado,
                        estrategia=f"búsqueda desde semilla ({op_nombre})",
                        categoria="Álgebra"
                    )
                    if self.libro.agregar(c):
                        nuevas += 1
                        if verbose and nuevas <= 10:
                            print(f"  🌟 Nueva: {enunciado}")

        if verbose:
            print("-" * 60)
            print(f" Resultados de la 2ª generación:")
            print(f"   Nuevas conjeturas encontradas: {nuevas}")
            print(f"   Descartadas (ya existían): {descartadas}")
            print("=" * 60)

        self._clasificar_patrones()
        return self.libro

    # ------------------------------------------------------------
    # CLASIFICACIÓN DE PATRONES
    # ------------------------------------------------------------

    def _clasificar_patrones(self):
        self.patrones = {
            PATRON_MI_9: [], PATRON_FRACCION_9: [], PATRON_PHI9: [],
            PATRON_PI9: [], PATRON_T9: [], PATRON_POTENCIA: [], PATRON_INVERSO: [],
        }
        for c in self.libro.obtener_verificadas():
            self._detectar_patron(c)

    def _detectar_patron(self, conjetura):
        enunciado = conjetura.enunciado
        if "**" in enunciado: self.patrones[PATRON_POTENCIA].append(conjetura)
        if "φ₉" in enunciado or "PHI9" in enunciado: self.patrones[PATRON_PHI9].append(conjetura)
        if "π₉" in enunciado or "PI9" in enunciado: self.patrones[PATRON_PI9].append(conjetura)
        if "T₉" in enunciado or "T9" in enunciado: self.patrones[PATRON_T9].append(conjetura)
        if conjetura.valor_izq.denominator == 1 and conjetura.valor_izq.numerator % 9 == 0:
            self.patrones[PATRON_MI_9].append(conjetura)
        
        den = conjetura.valor_izq.denominator
        if den > 1:
            n, d = 0, den
            while d % 9 == 0:
                d //= 9
                n += 1
            if d == 1 and n > 0:
                self.patrones[PATRON_FRACCION_9].append(conjetura)

        if "/" in enunciado: self.patrones[PATRON_INVERSO].append(conjetura)

    # ------------------------------------------------------------
    # REPORTES Y EXPORTACIÓN
    # ------------------------------------------------------------

    def reporte_patrones(self, formato="ambos", ejemplos=5):
        print("\n" + "=" * 60)
        print(" PATRONES DETECTADOS")
        print("=" * 60)
        for patron, conjeturas in self.patrones.items():
            if conjeturas:
                print(f"\n▸ {patron.upper()} ({len(conjeturas)})")
                for c in conjeturas[:ejemplos]:
                    print(f"   • {c.enunciado}  [{c.valor_izq} == {c.valor_der}]")
                if len(conjeturas) > ejemplos:
                    print(f"   ... y {len(conjeturas) - ejemplos} más")

    def exportar_tabla(self, solo_verificadas=True):
        return self.libro.exportar_tabla(solo_verificadas=solo_verificadas)


# ============================================================
# API PÚBLICA
# ============================================================

def descubrir(verbose=True):
    d = DescubridorCanonico()
    d.descubrir(verbose=verbose)
    return d

def descubrir_dirigido(verbose=True):
    d = DescubridorCanonico()
    d.descubrir_dirigido(verbose=verbose)
    return d

def descubrir_desde_semillas(semillas, verbose=True):
    d = DescubridorCanonico()
    d.descubrir_desde_semillas(semillas, verbose=verbose)
    return d

__all__ = [
    "DescubridorCanonico",
    "descubrir",
    "descubrir_dirigido",
    "descubrir_desde_semillas",
    "PATRON_MI_9", "PATRON_FRACCION_9", "PATRON_PHI9",
    "PATRON_PI9", "PATRON_T9", "PATRON_POTENCIA", "PATRON_INVERSO",
]