# -*- coding: utf-8 -*-
"""
REPL interactivo del motor IA.

Compatible con:
    - PowerShell (Windows 10+)
    - CMD (con limitaciones de color)
    - Windows Terminal
    - Linux/Mac

NOTA IMPORTANTE:
    NO modificar sys.stdin/sys.stdout globalmente porque
    rompe pytest y otras herramientas. El wrapper se aplica
    solo en main() cuando se ejecuta directamente.
"""
import sys
import os


# ============================================================
# DETECCIÓN DE SOPORTE ANSI
# ============================================================
def _habilitar_ansi_windows():
    """
    Intenta habilitar Virtual Terminal Processing en Windows.

    Esto permite que PowerShell y CMD moderno interpreten
    códigos ANSI de color.

    Returns:
        bool: True si tuvo éxito
    """
    if os.name != "nt":
        return True  # Linux/Mac ya soportan ANSI

    try:
        import ctypes
        from ctypes import wintypes

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

        STD_OUTPUT_HANDLE = -11
        ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004

        handle = kernel32.GetStdHandle(STD_OUTPUT_HANDLE)
        if handle == -1:
            return False

        mode = wintypes.DWORD()
        if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            return False

        nuevo_mode = mode.value | ENABLE_VIRTUAL_TERMINAL_PROCESSING
        if not kernel32.SetConsoleMode(handle, nuevo_mode):
            return False

        return True
    except Exception:
        return False


# Variable global de soporte
_COLOR_ACTIVO = _habilitar_ansi_windows()


# ============================================================
# COLORES (o vacíos si no hay soporte)
# ============================================================
class Color:
    """Colores ANSI. Vacíos si no hay soporte."""

    if _COLOR_ACTIVO:
        VERDE = "\033[92m"
        ROJO = "\033[91m"
        AMARILLO = "\033[93m"
        AZUL = "\033[94m"
        CIAN = "\033[96m"
        GRIS = "\033[90m"
        NEGRITA = "\033[1m"
        RESET = "\033[0m"
    else:
        VERDE = ""
        ROJO = ""
        AMARILLO = ""
        AZUL = ""
        CIAN = ""
        GRIS = ""
        NEGRITA = ""
        RESET = ""


# ============================================================
# AYUDA
# ============================================================

AYUDA = """
======================================================================
  MOTOR IA - CANON BASE 9  |  v1.0.0
======================================================================

  COMANDOS DISPONIBLES:

    verificar <expr>     Verifica una proposición
    demostrar <expr>     Genera una demostración paso a paso
    eval <expr>          Evalúa una expresión (sin igualdad)
    axiomas              Lista todos los axiomas
    teoremas             Lista todos los teoremas
    info <simbolo>       Muestra info de un axioma
    categorias           Lista categorías
    ayuda / help         Muestra esta ayuda
    salir / exit / q     Sale del REPL

  EJEMPLOS:

    > verificar PI9 = PHI9 ** 2
    > verificar PHI9 * PSI9 = T9
    > demostrar PI9 = PHI9 ** 2
    > eval PHI9 + PSI9
    > info PHI9

  SIMBOLOS (notacion canon):

    PHI9    = phi9   = 16/9
    PSI9    = psi9   = 3/16
    DELTA9  = delta9 = 229/144
    PI9     = pi9    = 256/81
    T9               = 1/3
    E9               = 9
    N09     = N0_9   = 9/10
    THETA9  = Theta9 = 324
    U9               = 36
    F0      = f0     = 81/2
    CS9     = cs9    = 342

  OPERADORES (tanto Unicode como ASCII):

    x  o *    (multiplicacion)
    +         (suma)
    -         (resta)
    /         (division)
    **        (potencia)

  NOTA: Los simbolos Unicode (phi9, pi9) tambien funcionan
        si tu terminal los soporta.

======================================================================
"""


# ============================================================
# REPL
# ============================================================

class REPL:
    """REPL interactivo del motor IA."""

    def __init__(self):
        self.activo = True
        self._cargar_motor()

    def _cargar_motor(self):
        """Carga el motor IA con manejo de errores."""
        try:
            from ..nucleo import verificar, demostrar
            from ..conocimiento.axiomas import (
                AXIOMAS, obtener_info, listar_axiomas,
                listar_por_categoria, categorias,
            )
            from ..conocimiento.teoremas import (
                TEOREMAS, listar_teoremas, verificar_todos,
            )
            from ..lenguaje import evaluar_texto

            self.verificar = verificar
            self.demostrar = demostrar
            self.AXIOMAS = AXIOMAS
            self.obtener_info = obtener_info
            self.listar_axiomas = listar_axiomas
            self.listar_por_categoria = listar_por_categoria
            self.categorias = categorias
            self.TEOREMAS = TEOREMAS
            self.listar_teoremas = listar_teoremas
            self.verificar_todos = verificar_todos
            self.evaluar_texto = evaluar_texto

            self.motor_ok = True
        except ImportError as e:
            print(f"ERROR al cargar el motor: {e}")
            self.motor_ok = False

    def ejecutar(self):
        """Bucle principal del REPL."""
        self._banner()

        while self.activo:
            try:
                entrada = input(f"{Color.CIAN}motor>{Color.RESET} ").strip()
                if not entrada:
                    continue
                self._procesar(entrada)
            except KeyboardInterrupt:
                print(f"\n{Color.AMARILLO}Interrumpido. Escribe 'salir' para salir.{Color.RESET}")
            except EOFError:
                print(f"\n{Color.GRIS}Fin de entrada.{Color.RESET}")
                break

    def _banner(self):
        """Muestra el banner inicial."""
        print()
        print(f"{Color.NEGRITA}{Color.AZUL}{'=' * 70}{Color.RESET}")
        print(f"{Color.NEGRITA}{Color.AZUL}  MOTOR IA - CANON BASE 9  |  v1.0.0{Color.RESET}")
        print(f"{Color.NEGRITA}{Color.AZUL}{'=' * 70}{Color.RESET}")

        if self.motor_ok:
            print(f"{Color.VERDE}[OK] Motor cargado correctamente{Color.RESET}")
            print(f"{Color.GRIS}     Axiomas: {len(self.AXIOMAS)}  |  "
                  f"Teoremas: {len(self.TEOREMAS)}{Color.RESET}")
        else:
            print(f"{Color.ROJO}[ERROR] Motor NO cargado{Color.RESET}")

        print(f"{Color.GRIS}     Escribe 'ayuda' para ver los comandos.{Color.RESET}")
        print()

    def _procesar(self, entrada):
        """Procesa un comando."""
        # Detectar igualdad sin comando
        if "=" in entrada and not any(
            entrada.lower().startswith(cmd)
            for cmd in ["verificar", "demostrar", "eval", "info",
                        "axiomas", "teoremas", "categorias", "ayuda",
                        "help", "salir", "exit", "q", "?"]
        ):
            self._cmd_verificar(entrada)
            return

        # Detectar comando
        partes = entrada.split(maxsplit=1)
        comando = partes[0].lower()
        argumento = partes[1] if len(partes) > 1 else ""

        comandos = {
            "verificar": self._cmd_verificar,
            "verifica": self._cmd_verificar,
            "v": self._cmd_verificar,
            "demostrar": self._cmd_demostrar,
            "demuestra": self._cmd_demostrar,
            "d": self._cmd_demostrar,
            "eval": self._cmd_eval,
            "evaluar": self._cmd_eval,
            "axiomas": self._cmd_axiomas,
            "teoremas": self._cmd_teoremas,
            "info": self._cmd_info,
            "categorias": self._cmd_categorias,
            "ayuda": self._cmd_ayuda,
            "help": self._cmd_ayuda,
            "?": self._cmd_ayuda,
            "salir": self._cmd_salir,
            "exit": self._cmd_salir,
            "q": self._cmd_salir,
        }

        if comando in comandos:
            comandos[comando](argumento)
        else:
            self._cmd_verificar(entrada)

    # ------------------------------------------------------------
    # COMANDOS
    # ------------------------------------------------------------

    def _cmd_verificar(self, expr):
        """Verifica una proposición."""
        if not expr:
            print(f"{Color.AMARILLO}Uso: verificar <proposición>{Color.RESET}")
            return

        try:
            r = self.verificar(expr)
            if r.resultado:
                print(f"{Color.VERDE}[OK] VERDADERO{Color.RESET}")
                print(f"     {Color.GRIS}Estrategia: {r.estrategia}{Color.RESET}")
                if r.valor_izq is not None:
                    print(f"     {Color.GRIS}Valor izq: {r.valor_izq}{Color.RESET}")
                if r.valor_der is not None:
                    print(f"     {Color.GRIS}Valor der: {r.valor_der}{Color.RESET}")
            else:
                print(f"{Color.ROJO}[FALSO] FALSO{Color.RESET}")
                if r.valor_izq is not None and r.valor_der is not None:
                    print(f"     {Color.GRIS}Valor izq: {r.valor_izq}{Color.RESET}")
                    print(f"     {Color.GRIS}Valor der: {r.valor_der}{Color.RESET}")
                if r.error:
                    print(f"     {Color.GRIS}Error: {r.error}{Color.RESET}")
        except Exception as e:
            print(f"{Color.ROJO}Error: {e}{Color.RESET}")

    def _cmd_demostrar(self, expr):
        """Genera una demostración."""
        if not expr:
            print(f"{Color.AMARILLO}Uso: demostrar <proposición>{Color.RESET}")
            return

        try:
            dem = self.demostrar(expr)
            print()
            print(f"{Color.CIAN}{dem.imprimir()}{Color.RESET}")
            print()
        except Exception as e:
            print(f"{Color.ROJO}Error: {e}{Color.RESET}")

    def _cmd_eval(self, expr):
        """Evalúa una expresión."""
        if not expr:
            print(f"{Color.AMARILLO}Uso: eval <expresión>{Color.RESET}")
            return

        try:
            valor = self.evaluar_texto(expr)
            print(f"{Color.VERDE}Resultado: {valor}{Color.RESET}")
        except Exception as e:
            print(f"{Color.ROJO}Error: {e}{Color.RESET}")

    def _cmd_axiomas(self, _):
        """Lista los axiomas."""
        print()
        print(f"{Color.NEGRITA}AXIOMAS DEL CANON ({len(self.AXIOMAS)}){Color.RESET}")
        print(f"{Color.GRIS}{'-' * 70}{Color.RESET}")

        por_cat = {}
        for simbolo, info in self.AXIOMAS.items():
            cat = info["categoria"]
            por_cat.setdefault(cat, []).append((simbolo, info))

        for cat in sorted(por_cat.keys()):
            print(f"\n{Color.AMARILLO}>> {cat.upper()}{Color.RESET}")
            for simbolo, info in por_cat[cat]:
                print(f"   {Color.CIAN}{info['simbolo']:10s}{Color.RESET} = "
                      f"{str(info['valor']):15s} {Color.GRIS}({info['descripcion']}){Color.RESET}")
        print()

    def _cmd_teoremas(self, _):
        """Lista los teoremas."""
        print()
        print(f"{Color.NEGRITA}TEOREMAS DEL CANON ({len(self.TEOREMAS)}){Color.RESET}")
        print(f"{Color.GRIS}{'-' * 70}{Color.RESET}")

        por_cat = {}
        for nombre, info in self.TEOREMAS.items():
            cat = info["categoria"]
            por_cat.setdefault(cat, []).append((nombre, info))

        for cat in sorted(por_cat.keys()):
            print(f"\n{Color.AMARILLO}>> {cat.upper()}{Color.RESET}")
            for nombre, info in por_cat[cat]:
                print(f"   {Color.CIAN}{info['nombre']}{Color.RESET}")
        print()

    def _cmd_info(self, simbolo):
        """Muestra info de un axioma."""
        if not simbolo:
            print(f"{Color.AMARILLO}Uso: info <símbolo>{Color.RESET}")
            return

        try:
            info = self.obtener_info(simbolo.strip())
            print()
            print(f"{Color.NEGRITA}{info['simbolo']}{Color.RESET}")
            print(f"   {Color.GRIS}Valor:      {Color.RESET}{info['valor']}")
            print(f"   {Color.GRIS}Tipo:       {Color.RESET}{info['tipo'].__name__}")
            print(f"   {Color.GRIS}Categoría:  {Color.RESET}{info['categoria']}")
            print(f"   {Color.GRIS}Descripción:{Color.RESET} {info['descripcion']}")
            print(f"   {Color.GRIS}Origen:     {Color.RESET}{info['origen']}")
            print(f"   {Color.GRIS}Fórmula:    {Color.RESET}{info['formula']}")
            print()
        except Exception as e:
            print(f"{Color.ROJO}Error: {e}{Color.RESET}")

    def _cmd_categorias(self, _):
        """Lista las categorías."""
        print()
        print(f"{Color.NEGRITA}CATEGORÍAS DE AXIOMAS{Color.RESET}")
        for cat in self.categorias():
            axiomas_cat = self.listar_por_categoria(cat)
            print(f"   {Color.CIAN}>> {cat}{Color.RESET} ({len(axiomas_cat)}): "
                  f"{', '.join(axiomas_cat)}")
        print()

    def _cmd_ayuda(self, _=None):
        """Muestra la ayuda."""
        print(AYUDA)

    def _cmd_salir(self, _=None):
        """Sale del REPL."""
        print(f"{Color.CIAN}Hasta luego!{Color.RESET}")
        self.activo = False


# ============================================================
# MAIN
# ============================================================

def main():
    """Punto de entrada del REPL."""
    # Configurar encoding SOLO cuando se ejecuta como script
    # (NO globalmente, para no romper pytest)
    if sys.platform == "win32":
        try:
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    repl = REPL()
    repl.ejecutar()


if __name__ == "__main__":
    main()