"""
Núcleo del motor IA.

Expone:
    - Verificador
    - Demostrador
    - Explorador
    - Descubridor
    - Curador
    - Promotor
    - Conjetura
"""
from .verificador import (
    VerificadorCanonico,
    ResultadoVerificacion,
    verificar,
    es_verdadero,
    es_falso,
)

from .demostrador import (
    DemostradorCanonico,
    Demostracion,
    PasoDemostracion,
    demostrar,
    demostrar_y_mostrar,
)

from .conjetura import (
    Conjetura,
    LibroConjeturas,
    ESTADO_PENDIENTE,
    ESTADO_VERIFICADA,
    ESTADO_REFUTADA,
    ESTADO_INTERESANTE,
)

from .explorador import (
    ExploradorCanonico,
    explorar_canon,
)

from .descubridor import (
    DescubridorCanonico,
    descubrir,
)

from .curador import (
    CuradorCanonico,
    curar,
    filtrar_interesantes,
    INTERES_ALTO,
    INTERES_MEDIO,
    INTERES_BAJO,
    INTERES_TRIVIAL,
)

from .promotor import (
    PromotorCanonico,
    promover,
)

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
]