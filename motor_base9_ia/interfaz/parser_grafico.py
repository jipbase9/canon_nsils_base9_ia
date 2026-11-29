"""
Parser de comandos gráficos en lenguaje natural.
Traduce texto del usuario a comandos del motor gráfico.
"""

# Vocabulario de sólidos
SOLIDOS = {
    "tetraedro": "eneatetraedro",
    "cubo": "eneatacubo",
    "octaedro": "eneataoctaedro",
    "dodecaedro": "eneatadodecaedro",
    "icosaedro": "eneataicosaedro",
}

COLORES = {
    "rojo": (8, 0, 0),
    "naranja": (8, 4, 0),
    "amarillo": (8, 8, 0),
    "verde": (0, 8, 0),
    "cian": (0, 8, 8),
    "azul": (0, 0, 8),
    "violeta": (4, 0, 8),
    "magenta": (8, 0, 8),
    "rosa": (8, 4, 4),
    "blanco": (8, 8, 8),
    "negro": (0, 0, 0),
    "gris": (4, 4, 4),
}

COMANDOS = {
    "dibujar": "crear",
    "crear": "crear",
    "hacer": "crear",
    "mostrar": "crear",
    "borrar": "borrar",
    "eliminar": "borrar",
    "limpiar": "limpiar",
    "rotar": "rotar",
    "acercar": "zoom_in",
    "alejar": "zoom_out",
}

def parsear_comando(texto):
    """
    Convierte texto en un comando estructurado.
    
    Returns:
        dict: {
            "accion": "crear" | "borrar" | "limpiar" | ...,
            "solido": "eneatacubo" | None,
            "color": (8, 0, 0) | None,
            "tamaño": int | None,
            "texto_original": str,
        }
    """
    texto_lower = texto.lower()
    resultado = {"accion": None, "solido": None, "color": None,
                 "tamaño": None, "texto_original": texto}
    
    # Detectar acción
    for verbo, accion in COMANDOS.items():
        if verbo in texto_lower:
            resultado["accion"] = accion
            break
    
    if not resultado["accion"]:
        resultado["accion"] = "crear"  # default
    
    # Detectar sólido
    for nombre, canonico in SOLIDOS.items():
        if nombre in texto_lower:
            resultado["solido"] = canonico
            break
    
    # Detectar color
    for nombre, rgb in COLORES.items():
        if nombre in texto_lower:
            resultado["color"] = rgb
            break
    
    # Detectar tamaño (número)
    import re
    numeros = re.findall(r'\d+', texto)
    if numeros:
        resultado["tamaño"] = int(numeros[0])
    
    return resultado