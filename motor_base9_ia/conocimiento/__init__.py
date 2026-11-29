"""
Base de conocimiento del motor IA.

Expone:
    - AXIOMAS: constantes del canon
    - TEOREMAS: teoremas base
    - Teoremas aprendidos (persistentes, carga PEREZOSA)
    - Teoremas avanzados (carga PEREZOSA)

NOTA:
    `teoremas_aprendidos` y `teoremas_avanzados` NO se importan al
    cargar este paquete. Se cargan bajo demanda via `__getattr__`.
    Esto evita bloquear el import durante ~3s cuando el JSON de
    teoremas aprendidos es grande.
"""
from . import axiomas
from . import teoremas

from .axiomas import (
    AXIOMAS, ALIAS_A_SIMBOLO,
    obtener_valor, obtener_info, listar_axiomas,
    listar_por_categoria as axiomas_por_categoria,
    categorias as categorias_axiomas,
    es_axioma,
)

from .teoremas import (
    TEOREMAS, listar_teoremas, obtener_teorema,
    buscar_por_enunciado,
    listar_por_categoria as teoremas_por_categoria,
    categorias as categorias_teoremas,
    verificar_teorema, verificar_todos,
)


# ============================================================
# CARGA PEREZOSA DE SUBMÓDULOS PESADOS
# ============================================================

def __getattr__(name):
    """
    Carga perezosa de:
        - teoremas_aprendidos (JSON grande, ~3s al cargar)
        - teoremas_avanzados (módulo grande)
        - Símbolos re-exportados de teoremas_aprendidos
    """
    if name == "teoremas_aprendidos":
        from . import teoremas_aprendidos as mod
        return mod
    if name == "teoremas_avanzados":
        from . import teoremas_avanzados as mod
        return mod
    if name in ("TeoremaAprendido", "BaseTeoremasAprendidos", "obtener_base"):
        from . import teoremas_aprendidos as mod
        return getattr(mod, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    # Axiomas
    "AXIOMAS", "ALIAS_A_SIMBOLO",
    "obtener_valor", "obtener_info", "listar_axiomas",
    "axiomas_por_categoria", "categorias_axiomas", "es_axioma",
    # Teoremas base
    "TEOREMAS", "listar_teoremas", "obtener_teorema",
    "buscar_por_enunciado", "teoremas_por_categoria",
    "categorias_teoremas", "verificar_teorema", "verificar_todos",
    # Teoremas aprendidos (lazy)
    "teoremas_aprendidos",
    "TeoremaAprendido", "BaseTeoremasAprendidos", "obtener_base",
    # Teoremas avanzados (lazy)
    "teoremas_avanzados",
    # Módulos directos
    "axiomas", "teoremas",
]