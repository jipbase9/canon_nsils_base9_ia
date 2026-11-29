"""
Teoría de Categorías Helicoidal Base 9.
Objetos, morfismos, funtores y transformaciones naturales.
"""


# ============================================================
# CATEGORÍAS
# ============================================================

class CategoriaHelicoidal:
    """
    Categoría helicoidal (Ob, Hom, ∘).
    Ob: conjunto de objetos
    Hom: morfismos entre objetos
    ∘: composición
    """

    def __init__(self, nombre, objetos, morfismos):
        self.nombre = nombre
        self.objetos = set(objetos)
        self.morfismos = morfismos  # dict: (origen, destino) -> lista de morfismos
        self.identidades = {}

    def agregar_identidad(self, objeto, identidad):
        self.identidades[objeto] = identidad

    def agregar_morfismo(self, origen, destino, morfismo):
        if (origen, destino) not in self.morfismos:
            self.morfismos[(origen, destino)] = []
        self.morfismos[(origen, destino)].append(morfismo)

    def morfismos_entre(self, origen, destino):
        return self.morfismos.get((origen, destino), [])

    def __repr__(self):
        return f"CategoriaHelicoidal({self.nombre}, |Ob|={len(self.objetos)})"


# ============================================================
# FUNCTORES
# ============================================================

class FunctorHelicoidal:
    """
    Functor F: C → D entre categorías.
    """

    def __init__(self, nombre, C, D, mapeo_objetos, mapeo_morfismos):
        self.nombre = nombre
        self.C = C
        self.D = D
        self.mapeo_objetos = mapeo_objetos  # objeto en C -> objeto en D
        self.mapeo_morfismos = mapeo_morfismos  # morfismo en C -> morfismo en D

    def aplicar_objeto(self, objeto):
        return self.mapeo_objetos(objeto)

    def aplicar_morfismo(self, morfismo):
        return self.mapeo_morfismos(morfismo)

    def __repr__(self):
        return f"FunctorHelicoidal({self.nombre}: {self.C.nombre} → {self.D.nombre})"


# ============================================================
# TRANSFORMACIONES NATURALES
# ============================================================

class TransformacionNaturalHelicoidal:
    """
    Transformación natural η: F ⇒ G entre funtores.
    """

    def __init__(self, nombre, F, G, componentes):
        self.nombre = nombre
        self.F = F
        self.G = G
        self.componentes = componentes  # objeto X -> morfismo η_X

    def componente(self, X):
        return self.componentes(X)

    def __repr__(self):
        return f"TransformacionNaturalHelicoidal({self.nombre}: {self.F.nombre} ⇒ {self.G.nombre})"


# ============================================================
# CATEGORÍAS ESPECÍFICAS
# ============================================================

def categoria_conjuntos():
    """Categoría Set (conjuntos y funciones)."""
    return CategoriaHelicoidal(
        "Set",
        objetos=["A", "B", "C"],
        morfismos={}
    )


def categoria_grupos_helicoidal():
    """Categoría Grp (grupos y homomorfismos)."""
    return CategoriaHelicoidal(
        "Grp",
        objetos=["Z/2Z", "Z/3Z", "Z/5Z"],
        morfismos={}
    )


def functor_identidad(C):
    """Functor identidad sobre una categoría."""
    return FunctorHelicoidal(
        "Id",
        C, C,
        mapeo_objetos=lambda x: x,
        mapeo_morfismos=lambda f: f
    )


# ============================================================
# PRODUCTO Y COPRODUCTO
# ============================================================

def producto_categorico(a, b):
    """
    Producto categórico (A × B).
    """
    return (a, b)


def coproducto_categorico(a, b):
    """
    Coproducto categórico (A ⊔ B).
    """
    return (a, b)


# ============================================================
# LÍMITES Y COLÍMITES
# ============================================================

def limite_categorico(objetos, morfismos):
    """
    Límite categórico (concepto abstracto).
    """
    return {"objetos": objetos, "morfismos": morfismos, "tipo": "límite"}


def colimite_categorico(objetos, morfismos):
    """
    Colímite categórico (concepto abstracto).
    """
    return {"objetos": objetos, "morfismos": morfismos, "tipo": "colímite"}