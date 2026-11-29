# -*- coding: utf-8 -*-
"""
Gráficos del motor IA.

REGLA FUNDAMENTAL:
    - La lógica de datos es Fraction puro.
    - Solo la presentación usa Plotly (float).
    - Los gráficos se generan en la capa de UI.
"""
from fractions import Fraction


# ============================================================
# GRÁFICO: CONSTANTES DEL CANON
# ============================================================

def grafico_constantes_canon():
    """
    Gráfico de barras con las constantes del canon.

    Returns:
        plotly.graph_objects.Figure
    """
    import plotly.graph_objects as go

    from ..conocimiento.axiomas import AXIOMAS

    # Extraer datos (conversión a float SOLO para Plotly)
    simbolos = []
    valores = []
    categorias = []

    for simbolo, info in AXIOMAS.items():
        simbolos.append(info["simbolo"])
        valores.append(float(info["valor"]))
        categorias.append(info["categoria"])

    # Colores por categoría
    colores_map = {
        "algebraica": "#4ecdc4",
        "fisica": "#ffd700",
        "angular": "#ff6b6b",
        "derivada": "#a29bfe",
    }
    colores = [colores_map.get(c, "#888") for c in categorias]

    fig = go.Figure(data=[
        go.Bar(
            x=simbolos,
            y=valores,
            marker_color=colores,
            text=[f"{v:.4f}" for v in valores],
            textposition="outside",
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Valor: %{y:.6f}<br>"
                "<extra></extra>"
            ),
        )
    ])

    fig.update_layout(
        title="Constantes del Canon Base 9",
        xaxis_title="Símbolo",
        yaxis_title="Valor (decimal, solo presentación)",
        height=500,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e0e0e0"),
    )

    return fig


# ============================================================
# GRÁFICO: RELACIONES ENTRE CONSTANTES
# ============================================================

def grafico_relaciones():
    """
    Gráfico de red con las relaciones entre constantes del canon.

    Returns:
        plotly.graph_objects.Figure
    """
    import plotly.graph_objects as go

    # Nodos (constantes)
    nodos = {
        "φ₉": (0, 0),
        "ψ₉": (-1, 1),
        "δ₉": (1, 1),
        "π₉": (0, 2),
        "T₉": (-2, 0),
        "e₉": (2, 0),
        "N₀₉": (3, 1),
        "f₀": (2, 2),
        "Θ₉": (-1, -1),
        "u₉": (0, -2),
    }

    # Aristas (relaciones)
    aristas = [
        ("φ₉", "ψ₉", "φ₉ · ψ₉ = T₉"),
        ("φ₉", "π₉", "π₉ = φ₉²"),
        ("φ₉", "δ₉", "δ₉ = φ₉ - ψ₉"),
        ("ψ₉", "δ₉", "δ₉ = φ₉ - ψ₉"),
        ("e₉", "f₀", "f₀ = e₉²/2"),
        ("e₉", "N₀₉", "N₀₉ = e₉/10"),
        ("Θ₉", "u₉", "u₉ = Θ₉/9"),
    ]

    # Trazar aristas
    edge_x, edge_y = [], []
    for origen, destino, _ in aristas:
        x0, y0 = nodos[origen]
        x1, y1 = nodos[destino]
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])

    fig = go.Figure()

    # Aristas
    fig.add_trace(go.Scatter(
        x=edge_x, y=edge_y,
        mode="lines",
        line=dict(width=2, color="#888"),
        hoverinfo="none",
    ))

    # Nodos
    node_x = [pos[0] for pos in nodos.values()]
    node_y = [pos[1] for pos in nodos.values()]
    labels = list(nodos.keys())

    fig.add_trace(go.Scatter(
        x=node_x, y=node_y,
        mode="markers+text",
        marker=dict(size=40, color="#4ecdc4",
                    line=dict(width=2, color="white")),
        text=labels,
        textposition="middle center",
        textfont=dict(color="white", size=12),
        hoverinfo="text",
        hovertext=[f"<b>{n}</b>" for n in labels],
    ))

    fig.update_layout(
        title="Relaciones entre Constantes del Canon",
        showlegend=False,
        height=600,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e0e0e0"),
    )

    return fig


# ============================================================
# GRÁFICO: DISTRIBUCIÓN DE TEOREMAS
# ============================================================

def grafico_teoremas_por_categoria():
    """
    Gráfico de torta con la distribución de teoremas por categoría.

    Returns:
        plotly.graph_objects.Figure
    """
    import plotly.graph_objects as go

    from ..conocimiento.teoremas import TEOREMAS

    # Contar por categoría
    conteo = {}
    for nombre, info in TEOREMAS.items():
        cat = info["categoria"]
        conteo[cat] = conteo.get(cat, 0) + 1

    fig = go.Figure(data=[
        go.Pie(
            labels=list(conteo.keys()),
            values=list(conteo.values()),
            hole=0.4,
            marker=dict(colors=["#4ecdc4", "#ffd700", "#ff6b6b",
                                 "#a29bfe", "#74b9ff", "#55efc4",
                                 "#fd79a8", "#e17055"]),
        )
    ])

    fig.update_layout(
        title="Teoremas por Categoría",
        height=500,
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e0e0e0"),
    )

    return fig


# ============================================================
# GRÁFICO: HISTOGRAMA DE VALORES
# ============================================================

def grafico_histograma_constantes():
    """
    Histograma de los valores de las constantes.

    Returns:
        plotly.graph_objects.Figure
    """
    import plotly.graph_objects as go

    from ..conocimiento.axiomas import AXIOMAS

    valores = [float(info["valor"]) for info in AXIOMAS.values()]

    fig = go.Figure(data=[
        go.Histogram(
            x=valores,
            nbinsx=15,
            marker_color="#4ecdc4",
            opacity=0.8,
        )
    ])

    fig.update_layout(
        title="Distribución de Valores de las Constantes",
        xaxis_title="Valor (decimal)",
        yaxis_title="Frecuencia",
        height=400,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e0e0e0"),
    )

    return fig


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    "grafico_constantes_canon",
    "grafico_relaciones",
    "grafico_teoremas_por_categoria",
    "grafico_histograma_constantes",
]