"""
Exportación de datos del Motor Base 9.
CSV, PNG, PDF.
"""

import csv
import os


def exportar_csv(datos, ruta):
    """
    Exporta una lista de diccionarios a CSV.
    """
    if not datos:
        return
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=datos[0].keys())
        writer.writeheader()
        writer.writerows(datos)


def exportar_matriz_frecuencial(ruta="matriz_frecuencial.csv"):
    """
    Exporta la matriz frecuencial completa a CSV.
    """
    from .frecuencia import matriz_completa, NOTAS
    matriz = matriz_completa()
    datos = []
    for octava in range(6):
        for i, nota in enumerate(NOTAS):
            datos.append({
                "octava": octava,
                "nota": nota,
                "indice": i,
                "frecuencia_hz": matriz[octava][i],
            })
    exportar_csv(datos, ruta)
    return ruta


def exportar_constantes(ruta="constantes_base9.csv"):
    """
    Exporta las constantes del canon a CSV.
    """
    from .constantes import PHI9, PI9, T9, E9, N09, F0, CS9, C9, U9, THETA9
    datos = [
        {"constante": "φ9", "valor_exacto": "16/9", "valor_decimal": float(PHI9)},
        {"constante": "π9", "valor_exacto": "256/81", "valor_decimal": float(PI9)},
        {"constante": "T9", "valor_exacto": "1/3", "valor_decimal": float(T9)},
        {"constante": "e9", "valor_exacto": "9", "valor_decimal": float(E9)},
        {"constante": "0.9", "valor_exacto": "9/10", "valor_decimal": float(N09)},
        {"constante": "f0", "valor_exacto": "40.5 Hz", "valor_decimal": F0},
        {"constante": "c_s9", "valor_exacto": "420_9 m/s", "valor_decimal": CS9},
        {"constante": "c9", "valor_exacto": "9", "valor_decimal": C9},
        {"constante": "u9", "valor_exacto": "36°", "valor_decimal": U9},
        {"constante": "Θ9", "valor_exacto": "324°", "valor_decimal": THETA9},
    ]
    exportar_csv(datos, ruta)
    return ruta


def exportar_pdf_matriz(ruta="matriz_frecuencial.pdf"):
    """
    Exporta la matriz frecuencial a PDF con reportlab.
    """
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        from reportlab.lib.units import cm
    except ImportError:
        raise ImportError("Instala reportlab: pip install reportlab")
    
    from .frecuencia import matriz_completa, NOTAS
    
    c = canvas.Canvas(ruta, pagesize=A4)
    width, height = A4
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * cm, height - 2 * cm, "Matriz Frecuencial Base 9")
    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, height - 2.7 * cm, "6 octavas × 12 notas = 72 valores")
    
    matriz = matriz_completa()
    y = height - 4 * cm
    c.setFont("Helvetica-Bold", 9)
    c.drawString(2 * cm, y, "Oct")
    for i, nota in enumerate(NOTAS):
        c.drawString((3 + i * 1.3) * cm, y, nota)
    
    c.setFont("Helvetica", 8)
    y -= 0.6 * cm
    for octava in range(6):
        c.drawString(2 * cm, y, str(octava))
        for i in range(12):
            c.drawString((3 + i * 1.3) * cm, y, f"{matriz[octava][i]:.1f}")
        y -= 0.5 * cm
    
    c.save()
    return ruta