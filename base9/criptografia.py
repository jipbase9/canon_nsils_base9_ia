# -*- coding: utf-8 -*-
"""
Criptografía Helicoidal Base 9.

DOS BLOQUES CLARAMENTE SEPARADOS:

    BLOQUE A — CRIPTOGRAFÍA DEL CANON (Fraction puro)
        - RSA₉: primos 9k±1, e₉=3, φ₉(n) exacto.
        - César helicoidal: alfabeto A-I, ángulos en {0°, 36°, ..., 288°}.
        - Vigenère helicoidal: matriz 9×9 basada en φ₉.
        - Hash φ₉: (Σ ord(c) · φ₉) mod π₉.
        - Curva elíptica en F₉: y² = x³ + ax + b mod 9.
        - DH₉: base π₉, exponente φ₉, módulo 9^k.
        - Raíz digital 9: rd₉(n) = n mod 8.

    BLOQUE B — COMPATIBILIDAD EUCLIDIANA [NO canon]
        - RSA clásico, DH clásico, César mod 26, Vigenère mod 26,
          XOR, hashes SHA/MD5, curvas elípticas mod p.

REGLA FUNDAMENTAL:
    - El Bloque A usa SOLO Fraction, sin float, sin math.
    - El Bloque B puede usar math/float (es compatibilidad).
    - El Bloque A respeta: raiz_digital_9(n) = n mod 8.
    - El Bloque A usa φ₉ = 16/9, π₉ = 256/81, Θ₉ = 324°.

RETROCOMPATIBILIDAD:
    Las funciones del Bloque B aceptan la firma antigua (4 args)
    y la nueva (5 args) para no romper módulos antiguos:
        - suma_puntos_curva_eliptica(P, Q, a, p)        → b=1
        - suma_puntos_curva_eliptica(P, Q, a, b, p)     → completa
        - multiplicacion_escalar_curva(k, P, a, p)      → b=1
        - multiplicacion_escalar_curva(k, P, a, b, p)   → completa
"""

import hashlib
from fractions import Fraction

from .constantes import PHI9, PSI9, PI9, T9, E9, U9, THETA9, F0
from .teoria_numeros import (
    es_primo,
    es_primo_helicoidal,
    gcd,
    mod_inverso,
    factorizar_helicoidal,
    phi_euler,
    raiz_digital_9,
    criba_eratostenes,
)


# ============================================================
# CONSTANTES DE CRIPTOGRAFÍA DEL CANON
# ============================================================

MODULO_9 = 9
RAIZ_MAX_9 = 8           # rd₉(n) ∈ [0, 8]
E_PUBLICO_9 = 3          # exponente público por defecto
ALFABETO_9 = "ABCDEFGHI"  # 9 letras del canon
DESPLAZAMIENTOS_ANGULARES = [0, 36, 72, 108, 144, 180, 216, 252, 288]

_CERO = Fraction(0)
_UNO = Fraction(1)


# ============================================================
# BLOQUE A — CRIPTOGRAFÍA DEL CANON (Fraction puro)
# ============================================================


# ------------------------------------------------------------
# A.1 — RSA₉ (RSA helicoidal con primos 9k±1)
# ------------------------------------------------------------

def primos_canon_hasta(n):
    """
    Primos del canon hasta n: p ≡ ±1 (mod 9), excluyendo múltiplos de 3.

    Args:
        n (int): Cota superior

    Returns:
        list[int]: Primos del canon
    """
    return [
        p for p in criba_eratostenes(n)
        if p == 3 or (p % 9 in (1, 8))
    ]


def generar_claves_rsa_9(p, q):
    """
    Genera claves RSA₉ con primos del canon.

    Args:
        p, q (int): Primos del canon, p ≠ q

    Returns:
        tuple: ((n, e), (n, d), phi) con n, e, d, phi como Fraction exacto.

    Raises:
        ValueError: Si p o q no son primos del canon.
    """
    if not (es_primo_helicoidal(p) and es_primo_helicoidal(q)):
        raise ValueError("p y q deben ser primos del canon (no múltiplos de 3)")
    if p == q:
        raise ValueError("p y q deben ser diferentes")

    n = p * q
    phi = (p - 1) * (q - 1)

    # e₉ = 3 por defecto; ajustar si no es coprimo con phi
    e = E_PUBLICO_9
    while gcd(e, phi) != 1:
        e += 2

    d = mod_inverso(e, phi)

    return (Fraction(n), Fraction(e)), (Fraction(n), Fraction(d)), Fraction(phi)


def cifrar_rsa_9(mensaje, clave_publica):
    """
    Cifra un entero con RSA₉. Usa enteros de Python (pow modular).

    Args:
        mensaje (int): Mensaje < n
        clave_publica (tuple): (n, e) como Fraction o int

    Returns:
        int: c = m^e mod n
    """
    n = int(clave_publica[0])
    e = int(clave_publica[1])
    m = int(mensaje) % n
    return pow(m, e, n)


def descifrar_rsa_9(cifrado, clave_privada):
    """
    Descifra con RSA₉.

    Args:
        cifrado (int): Mensaje cifrado
        clave_privada (tuple): (n, d)

    Returns:
        int: m = c^d mod n
    """
    n = int(clave_privada[0])
    d = int(clave_privada[1])
    c = int(cifrado) % n
    return pow(c, d, n)


def texto_a_entero_9(texto):
    """
    Convierte texto a entero usando base 9 (solo caracteres A-I).

    Args:
        texto (str): Texto con caracteres A-I

    Returns:
        int: Entero en base 9
    """
    texto = texto.upper().replace(" ", "")
    valor = 0
    for c in texto:
        if c not in ALFABETO_9:
            raise ValueError(f"Carácter no canónico: {c!r}. Solo A-I.")
        valor = valor * 9 + ALFABETO_9.index(c)
    return valor


def entero_a_texto_9(valor, longitud=None):
    """
    Convierte entero a texto base 9 (A-I).

    Args:
        valor (int): Entero
        longitud (int o None): Longitud fija (rellena con A)

    Returns:
        str: Texto A-I
    """
    valor = int(valor)
    if valor < 0:
        raise ValueError("valor debe ser >= 0")
    if valor == 0:
        return "A" * (longitud or 1)
    chars = []
    while valor > 0:
        chars.append(ALFABETO_9[valor % 9])
        valor //= 9
    texto = "".join(reversed(chars))
    if longitud and len(texto) < longitud:
        texto = "A" * (longitud - len(texto)) + texto
    return texto


def cifrar_texto_rsa_9(texto, clave_publica):
    """
    Cifra texto completo con RSA₉ (bloques de 1 carácter → entero).

    Args:
        texto (str): Texto A-I
        clave_publica (tuple): (n, e)

    Returns:
        list[int]: Lista de cifrados (uno por carácter)
    """
    n = int(clave_publica[0])
    resultados = []
    for c in texto.upper():
        if c not in ALFABETO_9:
            continue
        m = ALFABETO_9.index(c)
        if m >= n:
            raise ValueError(f"n={n} demasiado pequeño para cifrar {c}")
        resultados.append(cifrar_rsa_9(m, clave_publica))
    return resultados


def descifrar_texto_rsa_9(cifrados, clave_privada):
    """
    Descifra una lista de enteros RSA₉ a texto.

    Args:
        cifrados (list[int]): Lista de cifrados
        clave_privada (tuple): (n, d)

    Returns:
        str: Texto A-I
    """
    chars = []
    for c in cifrados:
        m = descifrar_rsa_9(c, clave_privada)
        if 0 <= m < 9:
            chars.append(ALFABETO_9[m])
        else:
            chars.append("?")
    return "".join(chars)


# ------------------------------------------------------------
# A.2 — César helicoidal (módulo 9, desplazamiento angular)
# ------------------------------------------------------------

def cifrado_cesar_9(mensaje, desplazamiento):
    """
    Cifrado César helicoidal: alfabeto A-I, módulo 9.

    Args:
        mensaje (str): Texto (A-I)
        desplazamiento (int): 0-8

    Returns:
        str: Texto cifrado
    """
    k = int(desplazamiento) % MODULO_9
    resultado = []
    for c in mensaje.upper():
        if c in ALFABETO_9:
            idx = ALFABETO_9.index(c)
            resultado.append(ALFABETO_9[(idx + k) % MODULO_9])
        else:
            resultado.append(c)
    return "".join(resultado)


def descifrar_cesar_9(mensaje, desplazamiento):
    """Descifrado César helicoidal."""
    return cifrado_cesar_9(mensaje, -int(desplazamiento))


def cifrado_cesar_angular(mensaje, angulo):
    """
    Cifrado César con desplazamiento ANGULAR (en grados del canon).

    Args:
        mensaje (str): Texto A-I
        angulo (int): Ángulo en {0, 36, 72, ..., 288}

    Returns:
        str: Texto cifrado

    Raises:
        ValueError: Si el ángulo no es múltiplo de 36 en [0, 288].
    """
    angulo = int(angulo)
    if angulo not in DESPLAZAMIENTOS_ANGULARES:
        raise ValueError(
            f"Ángulo debe estar en {DESPLAZAMIENTOS_ANGULARES}, recibido {angulo}"
        )
    k = angulo // 36
    return cifrado_cesar_9(mensaje, k)


# ------------------------------------------------------------
# A.3 — Vigenère helicoidal (matriz 9×9 basada en φ₉)
# ------------------------------------------------------------

def _matriz_vigenere_9():
    """
    Construye la matriz de sustitución 9×9.

    La fila i es el alfabeto A-I desplazado i posiciones.
    """
    return [
        [ALFABETO_9[(i + j) % MODULO_9] for j in range(MODULO_9)]
        for i in range(MODULO_9)
    ]


MATRIZ_VIGENERE_9 = _matriz_vigenere_9()


def cifrado_vigenere_9(mensaje, clave):
    """
    Cifrado Vigenère helicoidal (módulo 9).

    Args:
        mensaje (str): Texto A-I
        clave (str): Clave A-I (no vacía)

    Returns:
        str: Texto cifrado

    Raises:
        ValueError: Si la clave está vacía o contiene caracteres no canónicos.
    """
    if not clave:
        raise ValueError("La clave no puede estar vacía")
    clave = clave.upper()
    for c in clave:
        if c not in ALFABETO_9:
            raise ValueError(f"Clave contiene carácter no canónico: {c!r}. Solo A-I.")

    resultado = []
    j = 0
    for c in mensaje.upper():
        if c in ALFABETO_9:
            idx_msg = ALFABETO_9.index(c)
            idx_key = ALFABETO_9.index(clave[j % len(clave)])
            resultado.append(MATRIZ_VIGENERE_9[idx_key][idx_msg])
            j += 1
        else:
            resultado.append(c)
    return "".join(resultado)


def descifrar_vigenere_9(mensaje, clave):
    """
    Descifrado Vigenère helicoidal.

    Args:
        mensaje (str): Texto cifrado A-I
        clave (str): Clave A-I

    Returns:
        str: Texto original
    """
    if not clave:
        raise ValueError("La clave no puede estar vacía")
    clave = clave.upper()
    for c in clave:
        if c not in ALFABETO_9:
            raise ValueError(f"Clave contiene carácter no canónico: {c!r}.")

    resultado = []
    j = 0
    for c in mensaje.upper():
        if c in ALFABETO_9:
            idx_key = ALFABETO_9.index(clave[j % len(clave)])
            fila = MATRIZ_VIGENERE_9[idx_key]
            try:
                idx_msg = fila.index(c)
            except ValueError:
                resultado.append("?")
                j += 1
                continue
            resultado.append(ALFABETO_9[idx_msg])
            j += 1
        else:
            resultado.append(c)
    return "".join(resultado)


# ------------------------------------------------------------
# A.4 — Hash φ₉ (con Fraction puro)
# ------------------------------------------------------------

def hash_phi9(mensaje):
    """
    Hash helicoidal basado en φ₉ y π₉.

    Fórmula:
        h₉(m) = ((Σ ord(c) · φ₉) mod π₉) · 9  →  [0, 8]

    Args:
        mensaje (str o bytes): Mensaje

    Returns:
        int: Hash en [0, 8]
    """
    if isinstance(mensaje, str):
        mensaje = mensaje.encode("utf-8")

    suma = _CERO
    for b in mensaje:
        suma += Fraction(b) * PHI9

    # h = (suma mod π₉) — pero π₉ = 256/81 es > 3, así que primero
    # reducimos: h = (suma · 9) mod (π₉ · 9) = (suma·9) mod 256
    # Esto garantiza que h esté en un rango de 9 valores.
    h = (suma * E9) % (PI9 * E9)
    # h = Fraction(h); lo llevamos a [0, 8]
    h_int = int(h) % MODULO_9
    return h_int


def hash_phi9_verbose(mensaje):
    """
    Hash φ₉ con información detallada del cálculo.

    Returns:
        dict: {"hash": int, "suma": Fraction, "mod": Fraction}
    """
    if isinstance(mensaje, str):
        mensaje = mensaje.encode("utf-8")

    suma = _CERO
    for b in mensaje:
        suma += Fraction(b) * PHI9

    mod_val = (suma * E9) % (PI9 * E9)
    return {
        "hash": int(mod_val) % MODULO_9,
        "suma": suma,
        "mod": mod_val,
    }


# ------------------------------------------------------------
# A.5 — Curva elíptica en F₉
# ------------------------------------------------------------

def suma_puntos_f9(P, Q, a, b):
    """
    Suma de puntos en y² = x³ + ax + b (mod 9).

    Args:
        P, Q (tuple o None): Puntos (x, y) o None (punto al infinito)
        a, b (int): Coeficientes de la curva

    Returns:
        tuple o None: P + Q
    """
    m = MODULO_9
    if P is None:
        return Q
    if Q is None:
        return P

    x1, y1 = int(P[0]) % m, int(P[1]) % m
    x2, y2 = int(Q[0]) % m, int(Q[1]) % m

    if x1 == x2 and (y1 + y2) % m == 0 and y1 != 0:
        return None

    if x1 == x2 and y1 == y2:
        if y1 == 0:
            return None
        # Comprobar que el punto está en la curva
        if (y1 * y1 - (x1 ** 3 + a * x1 + b)) % m != 0:
            raise ValueError(f"P={P} no está en la curva")
        # Buscar inverso de 2·y1 mod 9
        den = (2 * y1) % m
        g = gcd(den, m)
        if g != 1:
            raise ValueError(f"2·y1={den} no invertible mod 9")
        inv = mod_inverso(den, m)
        lam = ((3 * x1 * x1 + a) * inv) % m
    else:
        den = (x2 - x1) % m
        g = gcd(den, m)
        if g != 1:
            raise ValueError(f"x2-x1={den} no invertible mod 9")
        inv = mod_inverso(den, m)
        lam = ((y2 - y1) * inv) % m

    x3 = (lam * lam - x1 - x2) % m
    y3 = (lam * (x1 - x3) - y1) % m
    return (x3, y3)


def multiplicacion_escalar_f9(k, P, a, b):
    """
    Multiplicación escalar k·P en F₉.

    Args:
        k (int): Escalar
        P (tuple o None): Punto
        a, b (int): Coeficientes

    Returns:
        tuple o None: k·P
    """
    k = int(k) % MODULO_9 if k >= 0 else int(k)
    resultado = None
    addend = P
    while k > 0:
        if k & 1:
            resultado = suma_puntos_f9(resultado, addend, a, b)
        addend = suma_puntos_f9(addend, addend, a, b)
        k >>= 1
    return resultado


def puntos_curva_f9(a, b):
    """
    Lista los puntos (x, y) ∈ F₉ × F₉ que satisfacen y² = x³ + ax + b mod 9.

    Args:
        a, b (int): Coeficientes

    Returns:
        list[tuple[int, int]]: Puntos válidos
    """
    m = MODULO_9
    puntos = []
    for x in range(m):
        rhs = (x ** 3 + a * x + b) % m
        for y in range(m):
            if (y * y) % m == rhs:
                puntos.append((x, y))
    return puntos


# ------------------------------------------------------------
# A.6 — Diffie-Hellman helicoidal (DH₉)
# ------------------------------------------------------------

def diffie_hellman_9(a_priv, b_priv, g9=None, p9=None):
    """
    Diffie-Hellman con constantes del canon.

    Base por defecto: g₉ = 9 (entero del canon).
    Módulo por defecto: p₉ = 3^9 = 19683 (primo del canon).

    Args:
        a_priv (int): Clave privada de Alice
        b_priv (int): Clave privada de Bob
        g9 (int): Base (default 9)
        p9 (int): Módulo primo (default 3^9)

    Returns:
        dict: {"A", "B", "K", "g9", "p9"}
    """
    if g9 is None:
        g9 = 9
    if p9 is None:
        p9 = 3 ** 9  # = 19683, primo del canon

    g = int(g9) % p9
    a = int(a_priv)
    b = int(b_priv)

    A = pow(g, a, p9)
    B = pow(g, b, p9)
    K_alice = pow(B, a, p9)
    K_bob = pow(A, b, p9)
    if K_alice != K_bob:
        raise RuntimeError("DH₉: claves compartidas no coinciden")

    return {"A": A, "B": B, "K": K_alice, "g9": g, "p9": p9}


def cifrar_con_clave_dh_9(mensaje_int, clave_K, p9=None):
    """
    Cifra un entero XOR-eándolo con la clave DH₉.

    Args:
        mensaje_int (int): Entero a cifrar
        clave_K (int): Clave compartida DH₉
        p9 (int): Módulo (default 3^9)

    Returns:
        int: Cifrado
    """
    if p9 is None:
        p9 = 3 ** 9
    return (int(mensaje_int) + clave_K) % p9


def descifrar_con_clave_dh_9(cifrado_int, clave_K, p9=None):
    """Descifra un entero cifrado con DH₉."""
    if p9 is None:
        p9 = 3 ** 9
    return (int(cifrado_int) - clave_K) % p9


# ------------------------------------------------------------
# A.7 — Raíz digital 9 (respeta n mod 8)
# ------------------------------------------------------------

def hash_raiz_digital_9(mensaje):
    """
    Hash basado en la raíz digital del canon: rd₉(n) = n mod 8.

    Args:
        mensaje (str): Mensaje

    Returns:
        int: rd₉(suma_ascii) ∈ [0, 8]
    """
    if isinstance(mensaje, str):
        mensaje = mensaje.encode("utf-8")
    return raiz_digital_9(sum(mensaje))


# ============================================================
# BLOQUE B — COMPATIBILIDAD EUCLIDIANA [NO canon]
# ============================================================

# ------------------------------------------------------------
# B.1 — RSA clásico
# ------------------------------------------------------------

def generar_claves_rsa(p, q):
    """RSA clásico euclidiano [NO canon]."""
    if not (es_primo(p) and es_primo(q)):
        raise ValueError("p y q deben ser primos")
    if p == q:
        raise ValueError("p y q deben ser diferentes")

    n = p * q
    phi = (p - 1) * (q - 1)
    e = E_PUBLICO_9
    while gcd(e, phi) != 1:
        e += 2
    d = mod_inverso(e, phi)
    return (n, e), (n, d)


def cifrar_rsa(mensaje, clave_publica):
    """RSA clásico [NO canon]."""
    n, e = clave_publica
    return pow(int(mensaje), int(e), int(n))


def descifrar_rsa(cifrado, clave_privada):
    """RSA clásico [NO canon]."""
    n, d = clave_privada
    return pow(int(cifrado), int(d), int(n))


# ------------------------------------------------------------
# B.2 — Diffie-Hellman clásico
# ------------------------------------------------------------

def diffie_hellman(p, g, a, b):
    """DH clásico [NO canon]."""
    A = pow(g, a, p)
    B = pow(g, b, p)
    K_alice = pow(B, a, p)
    K_bob = pow(A, b, p)
    assert K_alice == K_bob
    return K_alice


# ------------------------------------------------------------
# B.3 — Hashes universales
# ------------------------------------------------------------

def hash_sha256(mensaje):
    """SHA-256 [universal]."""
    if isinstance(mensaje, str):
        mensaje = mensaje.encode()
    return hashlib.sha256(mensaje).hexdigest()


def hash_sha512(mensaje):
    """SHA-512 [universal]."""
    if isinstance(mensaje, str):
        mensaje = mensaje.encode()
    return hashlib.sha512(mensaje).hexdigest()


def hash_md5(mensaje):
    """MD5 [universal, obsoleto]."""
    if isinstance(mensaje, str):
        mensaje = mensaje.encode()
    return hashlib.md5(mensaje).hexdigest()


# ------------------------------------------------------------
# B.4 — César mod 26
# ------------------------------------------------------------

def cifrado_cesar(mensaje, desplazamiento):
    """César mod 26 [NO canon]."""
    resultado = []
    for c in mensaje:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            resultado.append(chr((ord(c) - base + desplazamiento) % 26 + base))
        else:
            resultado.append(c)
    return "".join(resultado)


def descifrar_cesar(mensaje, desplazamiento):
    """Descifrado César mod 26 [NO canon]."""
    return cifrado_cesar(mensaje, -desplazamiento)


# ------------------------------------------------------------
# B.5 — XOR
# ------------------------------------------------------------

def cifrado_xor(mensaje, clave):
    """XOR [universal]."""
    if isinstance(mensaje, str):
        mensaje = mensaje.encode()
    if isinstance(clave, str):
        clave = clave.encode()
    if not clave:
        raise ValueError("Clave XOR vacía")
    return bytes([m ^ clave[i % len(clave)] for i, m in enumerate(mensaje)])


# ------------------------------------------------------------
# B.6 — Vigenère mod 26
# ------------------------------------------------------------

def cifrado_vigenere(mensaje, clave):
    """Vigenère mod 26 [NO canon]."""
    if not clave:
        raise ValueError("Clave vacía")
    resultado = []
    clave = clave.lower()
    j = 0
    for c in mensaje:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            d = ord(clave[j % len(clave)]) - ord('a')
            resultado.append(chr((ord(c) - base + d) % 26 + base))
            j += 1
        else:
            resultado.append(c)
    return "".join(resultado)


def descifrar_vigenere(mensaje, clave):
    """Descifrado Vigenère mod 26 [NO canon]."""
    if not clave:
        raise ValueError("Clave vacía")
    resultado = []
    clave = clave.lower()
    j = 0
    for c in mensaje:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            d = ord(clave[j % len(clave)]) - ord('a')
            resultado.append(chr((ord(c) - base - d) % 26 + base))
            j += 1
        else:
            resultado.append(c)
    return "".join(resultado)


# ------------------------------------------------------------
# B.7 — Curvas elípticas mod p (euclidianas)
# ------------------------------------------------------------

def suma_puntos_curva_eliptica(P, Q, a, b=1, p=None):
    """
    Suma de puntos en y² = x³ + ax + b mod p [NO canon].

    FIRMA RETROCOMPATIBLE:
        suma_puntos_curva_eliptica(P, Q, a, p)        # b=1 por defecto
        suma_puntos_curva_eliptica(P, Q, a, b, p)     # firma completa

    Args:
        P, Q (tuple o None): Puntos (x, y) o None (punto al infinito)
        a (int): Coeficiente lineal
        b (int): Coeficiente constante. Si `p` es None, se interpreta
                 como el módulo (compatibilidad con firma antigua).
        p (int): Módulo primo.

    Returns:
        tuple o None: P + Q
    """
    # ---- Compatibilidad con firma antigua (4 args) ----
    # Si p no se pasó explícitamente, el 4º argumento (b) es en realidad p.
    if p is None:
        p = b
        b = 1

    if P is None:
        return Q
    if Q is None:
        return P

    x1, y1 = P
    x2, y2 = Q

    if x1 == x2 and (y1 + y2) % p == 0:
        return None

    if x1 == x2 and y1 == y2:
        if y1 == 0:
            return None
        lam = (3 * x1 * x1 + a) * mod_inverso(2 * y1, p) % p
    else:
        lam = (y2 - y1) * mod_inverso((x2 - x1) % p, p) % p

    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def multiplicacion_escalar_curva(k, P, a, b=1, p=None):
    """
    Multiplicación escalar k·P [NO canon].

    FIRMA RETROCOMPATIBLE:
        multiplicacion_escalar_curva(k, P, a, p)        # b=1 por defecto
        multiplicacion_escalar_curva(k, P, a, b, p)     # firma completa

    Args:
        k (int): Escalar
        P (tuple o None): Punto
        a (int): Coeficiente lineal
        b (int): Coeficiente constante. Si `p` es None, se interpreta
                 como el módulo (compatibilidad con firma antigua).
        p (int): Módulo primo.

    Returns:
        tuple o None: k·P
    """
    # ---- Compatibilidad con firma antigua (4 args) ----
    if p is None:
        p = b
        b = 1

    resultado = None
    addend = P
    k = int(k)
    while k > 0:
        if k & 1:
            resultado = suma_puntos_curva_eliptica(resultado, addend, a, b, p)
        addend = suma_puntos_curva_eliptica(addend, addend, a, b, p)
        k >>= 1
    return resultado


# ============================================================
# ALIASES DE COMPATIBILIDAD (v2.x → v3.x)
# ============================================================
#
# Estos nombres existían en la versión anterior del módulo y
# son importados por otros módulos del motor (test_integracion,
# teoremas_criptografia, etc.). Se mantienen como delegados a
# las funciones canónicas nuevas.

def hash_9(mensaje):
    """
    Hash nonario simple (alias de compatibilidad, v2.x).

    Delega a `hash_raiz_digital_9`, que computa Σ ord(c) mod 8.
    Compatible con módulos antiguos que importaban `hash_9`.

    Args:
        mensaje (str o bytes): Mensaje

    Returns:
        int: Hash en [0, 8]
    """
    return hash_raiz_digital_9(mensaje)


# Alias del hash no criptográfico (por si algún módulo lo busca)
hash_nonario = hash_9


# Alias de nombres antiguos para constantes
# (algunos módulos hacen `from base9.criptografia import MODULO_9`)
modulo_9 = MODULO_9
e_publico_9 = E_PUBLICO_9
alfabeto_9 = ALFABETO_9


# ============================================================
# CONSTANTES DE CRIPTOGRAFÍA
# ============================================================

def constantes_criptografia():
    """Constantes del canon para criptografía."""
    return {
        "MODULO_9": {"valor": str(MODULO_9), "descripcion": "Módulo nonario"},
        "RAIZ_MAX_9": {"valor": str(RAIZ_MAX_9), "descripcion": "rd₉ máx (mod 8)"},
        "E_PUBLICO_9": {"valor": str(E_PUBLICO_9), "descripcion": "Exponente RSA₉"},
        "ALFABETO_9": {"valor": ALFABETO_9, "descripcion": "9 letras del canon"},
        "PHI9": {"valor": str(PHI9), "descripcion": "φ₉ = 16/9"},
        "PI9": {"valor": str(PI9), "descripcion": "π₉ = 256/81"},
        "THETA9": {"valor": str(THETA9), "descripcion": "Θ₉ = 324°"},
        "ANGULOS": {
            "valor": str(DESPLAZAMIENTOS_ANGULARES),
            "descripcion": "Ángulos del César helicoidal",
        },
    }


# ============================================================
# EXPORTS
# ============================================================

__all__ = [
    # Constantes
    "MODULO_9", "RAIZ_MAX_9", "E_PUBLICO_9",
    "ALFABETO_9", "DESPLAZAMIENTOS_ANGULARES",
    "MATRIZ_VIGENERE_9",

    # BLOQUE A — Canon
    "primos_canon_hasta",
    "generar_claves_rsa_9", "cifrar_rsa_9", "descifrar_rsa_9",
    "texto_a_entero_9", "entero_a_texto_9",
    "cifrar_texto_rsa_9", "descifrar_texto_rsa_9",
    "cifrado_cesar_9", "descifrar_cesar_9", "cifrado_cesar_angular",
    "cifrado_vigenere_9", "descifrar_vigenere_9",
    "hash_phi9", "hash_phi9_verbose", "hash_raiz_digital_9",
    "suma_puntos_f9", "multiplicacion_escalar_f9", "puntos_curva_f9",
    "diffie_hellman_9", "cifrar_con_clave_dh_9", "descifrar_con_clave_dh_9",

    # BLOQUE B — Euclidiano
    "generar_claves_rsa", "cifrar_rsa", "descifrar_rsa",
    "diffie_hellman",
    "hash_sha256", "hash_sha512", "hash_md5",
    "cifrado_cesar", "descifrar_cesar",
    "cifrado_xor",
    "cifrado_vigenere", "descifrar_vigenere",
    "suma_puntos_curva_eliptica", "multiplicacion_escalar_curva",

    # Alias de compatibilidad (v2.x)
    "hash_9", "hash_nonario",
    "modulo_9", "e_publico_9", "alfabeto_9",

    # Constantes
    "constantes_criptografia",
]