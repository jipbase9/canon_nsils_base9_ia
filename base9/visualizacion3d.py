"""
Visualización 3D del Sistema Base 9 con plotly.
"""


def _importar_plotly():
    try:
        import plotly.graph_objects as go
        return go
    except ImportError:
        raise ImportError(
            "Necesitas instalar plotly:\n"
            "  pip install plotly"
        )


def grafico_espiral_3d(r0=1.0, theta_max=324, phi_max=324, n_puntos=80):
    """
    Devuelve una figura plotly con la espiral esférica 3D.
    """
    go = _importar_plotly()
    from .dualidad import generar_espiral_esferica
    
    X, Y, Z = generar_espiral_esferica(r0, theta_max, phi_max, n_puntos)
    
    fig = go.Figure(data=[
        go.Surface(x=X, y=Y, z=Z, colorscale="Viridis", showscale=False)
    ])
    fig.update_layout(
        title="Espiral Esférica Helicoidal (Base 9)",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="cube",
        ),
        width=800,
        height=700,
    )
    return fig


def grafico_espiral_plana(r0=1.0, theta_max=324, n_puntos=500):
    """
    Devuelve una figura plotly con la espiral plana 2D.
    """
    go = _importar_plotly()
    from .dualidad import generar_espiral_plana
    
    xs, ys, _ = generar_espiral_plana(r0, theta_max, n_puntos)
    
    fig = go.Figure(data=[
        go.Scatter(x=xs, y=ys, mode="lines",
                   line=dict(color="steelblue", width=2))
    ])
    fig.update_layout(
        title="Espiral Plana Helicoidal (Base 9)",
        xaxis_title="X",
        yaxis_title="Y",
        width=700,
        height=700,
        yaxis=dict(scaleanchor="x", scaleratio=1),
    )
    return fig


def grafico_matriz_frecuencial_3d():
    """
    Matriz frecuencial como superficie 3D.
    """
    go = _importar_plotly()
    from .frecuencia import matriz_completa, NOTAS
    import numpy as np
    
    matriz = matriz_completa()
    Z = np.array(matriz)
    x = list(range(12))
    y = list(range(6))
    
    fig = go.Figure(data=[
        go.Surface(z=Z, x=x, y=y, colorscale="Plasma")
    ])
    fig.update_layout(
        title="Matriz Frecuencial Base 9 (72 valores)",
        scene=dict(
            xaxis=dict(title="Nota", tickvals=x, ticktext=NOTAS),
            yaxis_title="Octava",
            zaxis_title="Frecuencia (Hz)",
        ),
        width=900,
        height=700,
    )
    return fig


def grafico_onda_3d(A=1.0, k=1.0, omega=1.0, x_range=(0, 10),
                    t_range=(0, 5), n_puntos=100):
    """
    Onda helicoidal como superficie 3D.
    """
    go = _importar_plotly()
    import numpy as np
    from .fisica import onda_helicoidal
    
    x = np.linspace(x_range[0], x_range[1], n_puntos)
    t = np.linspace(t_range[0], t_range[1], n_puntos)
    X, T = np.meshgrid(x, t)
    Z = np.zeros_like(X)
    for i in range(n_puntos):
        for j in range(n_puntos):
            Z[i, j] = onda_helicoidal(A, k, omega, X[i, j], T[i, j])
    
    fig = go.Figure(data=[
        go.Surface(x=X, y=T, z=Z, colorscale="RdBu")
    ])
    fig.update_layout(
        title="Onda Helicoidal ψ(x, t)",
        scene=dict(
            xaxis_title="x",
            yaxis_title="t",
            zaxis_title="ψ",
        ),
        width=900,
        height=700,
    )
    return fig