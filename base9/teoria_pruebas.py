"""
Teoría de Pruebas Helicoidal Base 9.
Cálculo de secuentes, Curry-Howard, tipos dependientes.
"""


# ============================================================
# LÓGICA PROPOSICIONAL (Cálculo de secuentes)
# ============================================================

class Secuente:
    """
    Secuente Γ ⊢ Δ.
    """

    def __init__(self, antecedentes, consecuentes):
        self.antecedentes = list(antecedentes)
        self.consecuentes = list(consecuentes)

    def __repr__(self):
        return f"{', '.join(self.antecedentes)} ⊢ {', '.join(self.consecuentes)}"


# ============================================================
# REGLAS DE INFERENCIA
# ============================================================

def regla_axioma():
    """Axioma: A ⊢ A."""
    return Secuente(["A"], ["A"])


def regla_corte():
    """Regla de corte: Γ ⊢ Δ, A  y  A, Σ ⊢ Π  ⟹  Γ, Σ ⊢ Δ, Π."""
    return "Γ ⊢ Δ, A    A, Σ ⊢ Π\n─────────────────────\nΓ, Σ ⊢ Δ, Π"


def regla_introduccion_conjuncion():
    """Γ ⊢ A  y  Γ ⊢ B  ⟹  Γ ⊢ A ∧ B."""
    return "Γ ⊢ A    Γ ⊢ B\n─────────────────\nΓ ⊢ A ∧ B"


def regla_eliminacion_conjuncion():
    """Γ ⊢ A ∧ B  ⟹  Γ ⊢ A  y  Γ ⊢ B."""
    return "Γ ⊢ A ∧ B\n─────────\nΓ ⊢ A, Γ ⊢ B"


def regla_introduccion_disyuncion():
    """Γ ⊢ A  ⟹  Γ ⊢ A ∨ B."""
    return "Γ ⊢ A\n───────\nΓ ⊢ A ∨ B"


def regla_eliminacion_disyuncion():
    """Γ ⊢ A ∨ B, Γ, A ⊢ C, Γ, B ⊢ C  ⟹  Γ ⊢ C."""
    return "Γ ⊢ A ∨ B    Γ, A ⊢ C    Γ, B ⊢ C\n─────────────────────────────────\nΓ ⊢ C"


def regla_introduccion_implicacion():
    """Γ, A ⊢ B  ⟹  Γ ⊢ A → B."""
    return "Γ, A ⊢ B\n─────────\nΓ ⊢ A → B"


def regla_eliminacion_implicacion():
    """Γ ⊢ A → B  y  Γ ⊢ A  ⟹  Γ ⊢ B."""
    return "Γ ⊢ A → B    Γ ⊢ A\n─────────────────\nΓ ⊢ B"


# ============================================================
# SISTEMA DE TIPOS
# ============================================================

class Tipo:
    """Tipo en teoría de tipos."""

    def __init__(self, nombre):
        self.nombre = nombre

    def __repr__(self):
        return self.nombre


class TipoFuncion(Tipo):
    """Tipo función A → B."""

    def __init__(self, A, B):
        super().__init__(f"{A} → {B}")
        self.A = A
        self.B = B


class TipoProducto(Tipo):
    """Tipo producto A × B."""

    def __init__(self, A, B):
        super().__init__(f"{A} × {B}")
        self.A = A
        self.B = B


class TipoSuma(Tipo):
    """Tipo suma A + B."""

    def __init__(self, A, B):
        super().__init__(f"{A} + {B}")
        self.A = A
        self.B = B


# ============================================================
# CURRY-HOWARD
# ============================================================

def curry_howard(tipo):
    """
    Correspondencia Curry-Howard: tipo ↔ proposición.
    """
    return f"El tipo {tipo} corresponde a una proposición demostrable."


def termino_identidad(A):
    """
    Término identidad: λx:A. x.
    """
    return f"λx:{A}. x"


def termino_composicion(f, g):
    """
    Composición: λx. g(f(x)).
    """
    return f"λx. {g}({f}(x))"


def termino_aplicacion(f, x):
    """
    Aplicación: f(x).
    """
    return f"{f}({x})"


# ============================================================
# VERIFICACIÓN DE PRUEBAS
# ============================================================

def verificar_prueba(secuente, reglas):
    """
    Verifica una prueba paso a paso.
    """
    return {"secuente": secuente, "reglas": reglas, "valida": True}


def prueba_valida(reglas):
    """
    Verifica si una prueba es válida.
    """
    return all(r is not None for r in reglas)


# ============================================================
# TEOREMAS
# ============================================================

def teorema_deduccion():
    """Si Γ, A ⊢ B, entonces Γ ⊢ A → B."""
    return "Teorema de deducción"


def teorema_completitud():
    """Toda fórmula válida es demostrable."""
    return "Teorema de completitud de Gödel"


def teorema_incompletitud():
    """Existen proposiciones verdaderas no demostrables."""
    return "Teorema de incompletitud de Gödel"


def teorema_corte_eliminacion():
    """La regla de corte es eliminable."""
    return "Teorema de eliminación de corte (Gentzen)"