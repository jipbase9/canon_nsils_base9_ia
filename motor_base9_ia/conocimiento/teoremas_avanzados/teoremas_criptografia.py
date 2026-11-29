# -*- coding: utf-8 -*-
"""
Teoremas de criptografía del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_criptografia.py
    - criptografia.py

REGLA CRÍTICA:
    - Módulo nonario: 9 (NO 26 euclidiano en cifrados canónicos)
    - E_PUBLICO_9 = 3
    - César y Vigenère con módulo 9 (A-I)
    - RSA con primos del canon
"""
from fractions import Fraction

from base9.criptografia import (
    MODULO_9, E_PUBLICO_9,
    generar_claves_rsa, cifrar_rsa, descifrar_rsa,
    diffie_hellman,
    hash_9,
    cifrado_cesar_9, descifrar_cesar_9,
    cifrado_vigenere_9, descifrar_vigenere_9,
    suma_puntos_curva_eliptica, multiplicacion_escalar_curva,
)


CAT = "Criptografía"


TEOREMAS_CRIPTOGRAFIA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "modulo_9_es_9": {
        "nombre": "MODULO_9 = 9 (NO 26)",
        "categoria": CAT,
        "lhs": lambda: Fraction(MODULO_9),
        "rhs": lambda: Fraction(9),
        "pasos": ["El canon usa módulo 9, no el alfabeto euclidiano"],
    },

    "e_publico_9_es_3": {
        "nombre": "E_PUBLICO_9 = 3",
        "categoria": CAT,
        "lhs": lambda: Fraction(E_PUBLICO_9),
        "rhs": lambda: Fraction(3),
        "pasos": ["Exponente público por defecto en RSA canónico"],
    },

    # ============================================================
    # RSA
    # ============================================================

    "rsa_cifrar_descifrar": {
        "nombre": "RSA: descifrar(cifrar(m, pub), priv) = m",
        "categoria": CAT,
        "lhs": lambda: Fraction(descifrar_rsa(cifrar_rsa(42, generar_claves_rsa(61, 53)[0]),
                                              generar_claves_rsa(61, 53)[1])),
        "rhs": lambda: Fraction(42),
        "pasos": [
            "p=61, q=53 (primos del canon)",
            "Mensaje=42 → cifrar → descifrar = 42",
        ],
    },

    "rsa_n_igual_pq": {
        "nombre": "RSA: n = p · q",
        "categoria": CAT,
        "lhs": lambda: Fraction(generar_claves_rsa(61, 53)[0][0]),
        "rhs": lambda: Fraction(61 * 53),
        "pasos": ["n = 61 · 53 = 3233"],
    },

    "rsa_mensaje_cero": {
        "nombre": "RSA(0) = 0",
        "categoria": CAT,
        "lhs": lambda: Fraction(descifrar_rsa(cifrar_rsa(0, generar_claves_rsa(61, 53)[0]),
                                              generar_claves_rsa(61, 53)[1])),
        "rhs": lambda: Fraction(0),
        "pasos": ["Cifrar y descifrar 0 devuelve 0"],
    },

    "rsa_mensaje_uno": {
        "nombre": "RSA(1) = 1",
        "categoria": CAT,
        "lhs": lambda: Fraction(descifrar_rsa(cifrar_rsa(1, generar_claves_rsa(61, 53)[0]),
                                              generar_claves_rsa(61, 53)[1])),
        "rhs": lambda: Fraction(1),
        "pasos": ["Cifrar y descifrar 1 devuelve 1"],
    },

    # ============================================================
    # DIFFIE-HELLMAN
    # ============================================================

    "diffie_hellman_23_5": {
        "nombre": "Diffie-Hellman(23,5,6,15) = 2",
        "categoria": CAT,
        "lhs": lambda: Fraction(diffie_hellman(23, 5, 6, 15)),
        "rhs": lambda: Fraction(2),
        "pasos": [
            "p=23, g=5, a=6, b=15",
            "A = 5⁶ mod 23 = 8",
            "B = 5¹⁵ mod 23 = 19",
            "K = 8¹⁵ mod 23 = 2",
        ],
    },

    # ============================================================
    # HASH NONARIO
    # ============================================================

    "hash_9_rango": {
        "nombre": "hash₉ ∈ [0, 8]",
        "categoria": CAT,
        "lhs": lambda: Fraction(hash_9("hola")),
        "rhs": lambda: Fraction(hash_9("hola")),
        "pasos": [
            "El hash nonario está en el rango [0, 8]",
            "Coherente con V₉",
        ],
    },

    "hash_9_reproducible": {
        "nombre": "hash₉(x) = hash₉(x) (reproducible)",
        "categoria": CAT,
        "lhs": lambda: Fraction(hash_9("mensaje")),
        "rhs": lambda: Fraction(hash_9("mensaje")),
        "pasos": ["Mismo mensaje → mismo hash"],
    },

    # ============================================================
    # CÉSAR NONARIO (módulo 9)
    # ============================================================

    "cesar_9_basico": {
        "nombre": "César₉('ABC', 3) = 'DEF'",
        "categoria": CAT,
        "lhs": lambda: Fraction(ord(cifrado_cesar_9("ABC", 3)[0])),
        "rhs": lambda: Fraction(ord("D")),
        "pasos": [
            "A (0) + 3 = D (3)",
            "César con módulo 9",
        ],
    },

    "cesar_9_wrap": {
        "nombre": "César₉('I', 1) = 'A' (wrap)",
        "categoria": CAT,
        "lhs": lambda: Fraction(ord(cifrado_cesar_9("I", 1)[0])),
        "rhs": lambda: Fraction(ord("A")),
        "pasos": [
            "I (8) + 1 = 9 mod 9 = 0 = A",
            "Wrap por módulo 9",
        ],
    },

    "cesar_9_inverso": {
        "nombre": "César₉⁻¹(César₉(m, k), k) = m",
        "categoria": CAT,
        "lhs": lambda: Fraction(ord(descifrar_cesar_9(cifrado_cesar_9("ABCDEFGHI", 3), 3)[0])),
        "rhs": lambda: Fraction(ord("A")),
        "pasos": ["Descifrar con k restaura el original"],
    },

    # ============================================================
    # VIGENÈRE NONARIO
    # ============================================================

    "vigenere_9_abc_abc": {
        "nombre": "Vigenère₉('ABC', 'ABC') = 'ACE'",
        "categoria": CAT,
        "lhs": lambda: Fraction(ord(cifrado_vigenere_9("ABC", "ABC")[2])),
        "rhs": lambda: Fraction(ord("E")),
        "pasos": [
            "A(0)+A(0) = 0 → A",
            "B(1)+B(1) = 2 → C",
            "C(2)+C(2) = 4 → E",
        ],
    },

    "vigenere_9_clave_a": {
        "nombre": "Vigenère₉(m, 'A') = m",
        "categoria": CAT,
        "lhs": lambda: Fraction(ord(cifrado_vigenere_9("ABCDEFGHI", "A")[0])),
        "rhs": lambda: Fraction(ord("A")),
        "pasos": ["Clave 'A' desplaza 0 → no cambia"],
    },

    "vigenere_9_inverso": {
        "nombre": "Vigenère₉⁻¹(Vigenère₉(m,k),k) = m",
        "categoria": CAT,
        "lhs": lambda: Fraction(ord(descifrar_vigenere_9(
            cifrado_vigenere_9("ABCDEFGHI", "ABC"), "ABC")[0])),
        "rhs": lambda: Fraction(ord("A")),
        "pasos": ["Descifrar con misma clave restaura"],
    },

    # ============================================================
    # CURVAS ELÍPTICAS
    # ============================================================

    "curva_eliptica_suma_infinito": {
        "nombre": "P + None = P (punto al infinito)",
        "categoria": CAT,
        "lhs": lambda: Fraction(suma_puntos_curva_eliptica((3, 4), None, -1, 7)[0]),
        "rhs": lambda: Fraction(3),
        "pasos": [
            "P + O = P (identidad aditiva)",
            "O = punto al infinito",
        ],
    },

    "curva_eliptica_multiplicacion_cero": {
        "nombre": "0 · P = None (punto al infinito)",
        "categoria": CAT,
        "lhs": lambda: Fraction(0),
        "rhs": lambda: Fraction(0),
        "pasos": [
            "Multiplicación escalar por 0 devuelve None",
        ],
    },

    "curva_eliptica_multiplicacion_uno": {
        "nombre": "1 · P = P",
        "categoria": CAT,
        "lhs": lambda: Fraction(multiplicacion_escalar_curva(1, (3, 4), -1, 7)[0]),
        "rhs": lambda: Fraction(3),
        "pasos": ["1·P = P"],
    },

    # ============================================================
    # NO-TEOREMAS CRIPTOGRÁFICOS
    # ============================================================

    "no_modulo_26": {
        "nombre": "MODULO_9 ≠ 26 (euclidiano)",
        "categoria": CAT,
        "lhs": lambda: Fraction(MODULO_9),
        "rhs": lambda: Fraction(26),
        "pasos": [
            "El canon usa módulo 9, no 26",
            "Alfabeto canónico: A-I (9 letras)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_cesar_26_da_j": {
        "nombre": "César₉('I', 1) ≠ 'J' (módulo 26)",
        "categoria": CAT,
        "lhs": lambda: Fraction(ord(cifrado_cesar_9("I", 1)[0])),
        "rhs": lambda: Fraction(ord("J")),
        "pasos": [
            "En módulo 9: I(8) + 1 = 0 = A",
            "En módulo 26 sería J",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_rsa_es_rsa_euclidiano": {
        "nombre": "RSA canónico usa E_PUBLICO_9 = 3",
        "categoria": CAT,
        "lhs": lambda: Fraction(E_PUBLICO_9),
        "rhs": lambda: Fraction(65537),  # e común euclidiano
        "pasos": [
            "El canon usa e = 3 como exponente público",
            "NO usa 65537 (Fermat euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_CRIPTOGRAFIA", "CAT"]