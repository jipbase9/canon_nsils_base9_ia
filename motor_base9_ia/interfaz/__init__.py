"""
Interfaz del motor IA.

Expone:
    - REPL interactivo (consola)
    - Streamlit UI (gráfica)
    - Gráficos del canon
"""
from .repl import REPL, main as repl_main
from . import graficos
from . import streamlit_ui

__all__ = [
    "REPL",
    "repl_main",
    "graficos",
    "streamlit_ui",
]