"""
Motor IA del canon Base 9.
"""
# ============================================================
# RE-EXPORTAR TODO DESDE NUCLEO
# ============================================================
from .nucleo import (
    # Verificador
    VerificadorCanonico,
    ResultadoVerificacion,
    verificar,
    es_verdadero,
    es_falso,
    # Demostrador
    DemostradorCanonico,
    Demostracion,
    PasoDemostracion,
    demostrar,
    demostrar_y_mostrar,
    # Conjetura
    Conjetura,
    LibroConjeturas,
    ESTADO_PENDIENTE,
    ESTADO_VERIFICADA,
    ESTADO_REFUTADA,
    ESTADO_INTERESANTE,
    # Explorador
    ExploradorCanonico,
    explorar_canon,
    # Descubridor
    DescubridorCanonico,
    descubrir,
    # Curador
    CuradorCanonico,
    curar,
    filtrar_interesantes,
    INTERES_ALTO,
    INTERES_MEDIO,
    INTERES_BAJO,
    INTERES_TRIVIAL,
    # Promotor
    PromotorCanonico,
    promover,
)

# Submódulos (acceso como motor_base9_ia.conocimiento, etc.)
from . import conocimiento
from . import lenguaje
from . import interfaz

__version__ = "1.1.0"
__author__ = "J. Inostroza P."
__canon__ = "Base 9 Helicoidal — Canon NSils"

__all__ = [
    # Verificador
    "VerificadorCanonico", "ResultadoVerificacion",
    "verificar", "es_verdadero", "es_falso",
    # Demostrador
    "DemostradorCanonico", "Demostracion", "PasoDemostracion",
    "demostrar", "demostrar_y_mostrar",
    # Conjetura
    "Conjetura", "LibroConjeturas",
    "ESTADO_PENDIENTE", "ESTADO_VERIFICADA",
    "ESTADO_REFUTADA", "ESTADO_INTERESANTE",
    # Explorador
    "ExploradorCanonico", "explorar_canon",
    # Descubridor
    "DescubridorCanonico", "descubrir",
    # Curador
    "CuradorCanonico", "curar", "filtrar_interesantes",
    "INTERES_ALTO", "INTERES_MEDIO",
    "INTERES_BAJO", "INTERES_TRIVIAL",
    # Promotor
    "PromotorCanonico", "promover",
    # Submódulos
    "conocimiento", "lenguaje", "interfaz",
]