"""
Linguistica Helicoidal Base 9.
"""

from collections import Counter

VOCALES = set("aeiou") | set("áéíóúü")


def contar_silabas(palabra):
    palabra = palabra.lower()
    silabas = 0
    vocal_anterior = False
    for c in palabra:
        es_vocal = c in VOCALES
        if es_vocal and not vocal_anterior:
            silabas += 1
        vocal_anterior = es_vocal
    return max(silabas, 1)


def contar_fonemas(palabra):
    return len(palabra)


def es_aguda(palabra):
    if not palabra:
        return False
    return palabra[-1].lower() in VOCALES or palabra[-1].lower() in "ns"


def plural_es(palabra):
    if palabra[-1].lower() in "aeiou":
        return palabra + "s"
    return palabra + "es"


def genero_es(palabra):
    if palabra.endswith("a"):
        return "femenino"
    if palabra.endswith("o"):
        return "masculino"
    return "indeterminado"


def analizar_morfologia(palabra):
    return {
        "palabra": palabra,
        "raiz": palabra[:-2] if len(palabra) > 2 else palabra,
        "sufijo": palabra[-2:] if len(palabra) > 2 else "",
        "genero": genero_es(palabra),
    }


def analizar_oracion(oracion):
    palabras = oracion.split()
    return {
        "palabras": palabras,
        "num_palabras": len(palabras),
        "sujeto_estimado": palabras[0] if palabras else "",
        "verbo_estimado": palabras[1] if len(palabras) > 1 else "",
    }


def es_pregunta(oracion):
    return oracion.strip().endswith("?")


def es_exclamacion(oracion):
    return oracion.strip().endswith("!")


def similitud_jaccard(texto1, texto2):
    palabras1 = set(texto1.lower().split())
    palabras2 = set(texto2.lower().split())
    interseccion = palabras1 & palabras2
    union = palabras1 | palabras2
    return len(interseccion) / len(union) if union else 0


def frecuencia_palabras(texto):
    return dict(Counter(texto.lower().split()))


def palabras_mas_frecuentes(texto, n=10):
    frec = frecuencia_palabras(texto)
    return sorted(frec.items(), key=lambda x: x[1], reverse=True)[:n]


def longitud_media_palabras(texto):
    palabras = texto.split()
    return sum(len(p) for p in palabras) / len(palabras) if palabras else 0


def indice_legibilidad(texto):
    oraciones = texto.split(".")
    palabras = texto.split()
    if not oraciones or not palabras:
        return 0
    avg_oracion = len(palabras) / len(oraciones)
    return 206.835 - 1.015 * avg_oracion - 84.6 * 1.5


def diversidad_lexica(texto):
    palabras = texto.lower().split()
    if not palabras:
        return 0
    return len(set(palabras)) / len(palabras)


def entropia_texto(texto):
    import math
    palabras = texto.lower().split()
    if not palabras:
        return 0
    frec = Counter(palabras)
    total = len(palabras)
    H = 0
    for c in frec.values():
        p = c / total
        if p > 0:
            H -= p * math.log2(p)
    return H


def alfabeto_morse():
    return {
        "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
        "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
        "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
        "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
        "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
        "Z": "--..",
    }


def texto_a_morse(texto):
    morse = alfabeto_morse()
    return " ".join(morse.get(c.upper(), c) for c in texto)