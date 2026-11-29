# -*- coding: utf-8 -*-
"""
Teoremas de biología del canon Base 9.

Extraídos LITERALMENTE de:
    - tests/test_biologia.py
    - biologia.py

REGLA CRÍTICA:
    - F_CARDIACA_9 = 81 latidos/min
    - F_RESPIRATORIA_9 = 81/2 resp/min
    - C_S9_TEJIDO = 342 m/s (velocidad del sonido en tejido)
    - F_ADN_9 = 81/2 Hz
    - φ₉ = 16/9
    - NO se usa c_s = 1540 m/s (tejido euclidiano)
    - NO se usa ln euclidiano
    - TODOS los valores son Fraction
"""
from fractions import Fraction

from base9.biologia import (
    F_CARDIACA_9, F_RESPIRATORIA_9, C_S9_TEJIDO, F_ADN_9, E9_BIO,
    estructura_adn,
    apareamiento_bases, complementario, transcripcion, traduccion_codones,
    energia_plegamiento, ecuacion_michaelis_menten,
    frecuencia_resonancia_proteina,
    frecuencia_alelica, ecuacion_crecimiento_logistico,
    tiempo_duplicacion_poblacion,
    frecuencia_cardiaca_base9, frecuencia_respiratoria_base9,
    frecuencia_cardiaca_octava, ritmo_circadiano,
    fotosintesis, respiracion_celular, eficiencia_energetica,
    potencial_membrana, ecuacion_hodgkin_huxley, potencial_accion,
    velocidad_sonido_tejido, velocidad_sonido_agua,
    velocidad_sonido_hueso, impedancia_acustica_tejido,
)


CAT = "Biología"


# ============================================================
# HELPERS (sin math, sin float)
# ============================================================

def _f_cardiaca_9():
    return F_CARDIACA_9


def _f_respiratoria_9():
    return F_RESPIRATORIA_9


def _c_s9_tejido():
    return C_S9_TEJIDO


def _f_adn_9():
    return F_ADN_9


def _e9_bio():
    return E9_BIO


def _estructura_adn_9():
    """La doble hélice tiene 9 puntos por defecto."""
    h1, h2 = estructura_adn()
    return Fraction(len(h1) + len(h2))


def _apareamiento_at():
    """A↔T"""
    return Fraction(int(apareamiento_bases("A") == "T" and
                        apareamiento_bases("T") == "A"))


def _apareamiento_gc():
    """G↔C"""
    return Fraction(int(apareamiento_bases("G") == "C" and
                        apareamiento_bases("C") == "G"))


def _complementario_atgc():
    """ATGC → TACG"""
    return Fraction(int(complementario("ATGC") == "TACG"))


def _transcripcion_atgc():
    """ATGC → AUGC"""
    return Fraction(int(transcripcion("ATGC") == "AUGC"))


def _traduccion_auguuu():
    """AUG UUU → [Met, Phe]"""
    return Fraction(int(traduccion_codones("AUGUUU") == ["Met", "Phe"]))


def _traduccion_stop():
    """AUG UAA UUU → [Met]"""
    return Fraction(int(traduccion_codones("AUGUAAUUU") == ["Met"]))


def _energia_plegamiento_6():
    """E = 1 + 2 + 3 = 6"""
    return energia_plegamiento(1, 2, 3)


def _michaelis_menten_6():
    """v = 10·3/(2+3) = 6"""
    return ecuacion_michaelis_menten(10, 2, 3)


def _resonancia_proteina_72():
    """f = f₀·n·φ₉ = (81/2)·1·(16/9) = 72"""
    return frecuencia_resonancia_proteina(1)


def _hardy_weinberg():
    """p=q=1/2 → (1/4, 1/2, 1/4)"""
    AA, Aa, aa = frecuencia_alelica(Fraction(1, 2), Fraction(1, 2))
    return Fraction(int(AA == Fraction(1, 4) and
                        Aa == Fraction(1, 2) and
                        aa == Fraction(1, 4)))


def _crecimiento_logistico_5():
    """dN/dt = 2·5·(1-5/10) = 5"""
    return ecuacion_crecimiento_logistico(2, 10, 5)


def _tiempo_duplicacion():
    """t = log₉(2)/r ≈ (1/3)/1 = 1/3"""
    return tiempo_duplicacion_poblacion(1)


def _f_cardiaca_162():
    """f(m=1) = 81·2 = 162"""
    return frecuencia_cardiaca_octava(1)


def _ritmo_circadiano_576():
    """T = 324·φ₉ = 324·16/9 = 576"""
    return ritmo_circadiano()


def _fotosintesis_glucosa():
    """6CO₂ + 6H₂O → 1 glucosa"""
    r = fotosintesis(6, 6, 1)
    return r["glucosa"]


def _fotosintesis_o2():
    """6CO₂ + 6H₂O → 6 O₂"""
    r = fotosintesis(6, 6, 1)
    return r["O2"]


def _respiracion_atp():
    """C₆H₁₂O₆ + 6O₂ → 36 ATP"""
    r = respiracion_celular(1, 6)
    return r["ATP"]


def _eficiencia_1_9():
    """η = (36/108)·(1/3) = 1/9"""
    return eficiencia_energetica(36, 108)


def _potencial_membrana_1():
    """V = (1·1/1)·log₉(9/1) = 1"""
    return potencial_membrana(1, 1, 1, 9, 1)


def _hodgkin_huxley_neg5():
    """1·2 - 3 - 4 = -5"""
    return ecuacion_hodgkin_huxley(1, 2, 3, 4)


def _potencial_accion_100_9():
    """V(t) = 0 + 100·9^(-1) = 100/9"""
    return potencial_accion(0, 100, 1, 1)


def _velocidad_tejido_342():
    """c_s,9 = 342 m/s"""
    return velocidad_sonido_tejido(1)


def _velocidad_agua_342():
    """c_s,9 = 342 m/s"""
    return velocidad_sonido_agua()


def _velocidad_hueso_342():
    """c_s,9 = 342 m/s"""
    return velocidad_sonido_hueso()


def _impedancia_342():
    """Z = 1·342 = 342"""
    return impedancia_acustica_tejido(1, 342)


# ============================================================
# TEOREMAS
# ============================================================

TEOREMAS_BIOLOGIA = {

    # ============================================================
    # CONSTANTES
    # ============================================================

    "f_cardiaca_9_81": {
        "nombre": "F_CARDIACA_9 = 81",
        "categoria": CAT,
        "lhs": _f_cardiaca_9,
        "rhs": lambda: Fraction(81),
        "pasos": ["Frecuencia cardíaca = 9² latidos/min"],
    },

    "f_respiratoria_9_81_2": {
        "nombre": "F_RESPIRATORIA_9 = 81/2",
        "categoria": CAT,
        "lhs": _f_respiratoria_9,
        "rhs": lambda: Fraction(81, 2),
        "pasos": ["Frecuencia respiratoria = f₀ resp/min"],
    },

    "c_s9_tejido_342": {
        "nombre": "C_S9_TEJIDO = 342 m/s",
        "categoria": CAT,
        "lhs": _c_s9_tejido,
        "rhs": lambda: Fraction(342),
        "pasos": ["c_s,9 = 420₉ m/s = 342₁₀ m/s"],
    },

    "f_adn_9_81_2": {
        "nombre": "F_ADN_9 = 81/2 Hz",
        "categoria": CAT,
        "lhs": _f_adn_9,
        "rhs": lambda: Fraction(81, 2),
        "pasos": ["Frecuencia fundamental del ADN"],
    },

    "e9_bio_9": {
        "nombre": "E9_BIO = 9",
        "categoria": CAT,
        "lhs": _e9_bio,
        "rhs": lambda: Fraction(9),
        "pasos": ["Constante exponencial biológica"],
    },

    # ============================================================
    # ADN
    # ============================================================

    "estructura_adn_18": {
        "nombre": "estructura_adn() = 18 puntos",
        "categoria": CAT,
        "lhs": _estructura_adn_9,
        "rhs": lambda: Fraction(18),
        "pasos": [
            "9 puntos por hélice",
            "2 hélices → 18 puntos",
        ],
    },

    "apareamiento_at": {
        "nombre": "A ↔ T",
        "categoria": CAT,
        "lhs": _apareamiento_at,
        "rhs": lambda: Fraction(1),
        "pasos": ["Adenina ↔ Timina"],
    },

    "apareamiento_gc": {
        "nombre": "G ↔ C",
        "categoria": CAT,
        "lhs": _apareamiento_gc,
        "rhs": lambda: Fraction(1),
        "pasos": ["Guanina ↔ Citosina"],
    },

    "complementario_atgc": {
        "nombre": "ATGC → TACG",
        "categoria": CAT,
        "lhs": _complementario_atgc,
        "rhs": lambda: Fraction(1),
        "pasos": ["Complementario de ATGC = TACG"],
    },

    "transcripcion_atgc": {
        "nombre": "ATGC → AUGC",
        "categoria": CAT,
        "lhs": _transcripcion_atgc,
        "rhs": lambda: Fraction(1),
        "pasos": ["Transcripción: T → U"],
    },

    "traduccion_auguuu": {
        "nombre": "AUG UUU → [Met, Phe]",
        "categoria": CAT,
        "lhs": _traduccion_auguuu,
        "rhs": lambda: Fraction(1),
        "pasos": ["AUG = Met, UUU = Phe"],
    },

    "traduccion_stop": {
        "nombre": "AUG UAA UUU → [Met]",
        "categoria": CAT,
        "lhs": _traduccion_stop,
        "rhs": lambda: Fraction(1),
        "pasos": ["UAA = STOP → detiene traducción"],
    },

    # ============================================================
    # PROTEÍNAS
    # ============================================================

    "energia_plegamiento_6": {
        "nombre": "E_plegamiento(1,2,3) = 6",
        "categoria": CAT,
        "lhs": _energia_plegamiento_6,
        "rhs": lambda: Fraction(6),
        "pasos": ["E = 1 + 2 + 3 = 6"],
    },

    "michaelis_menten_6": {
        "nombre": "v(10,2,3) = 6",
        "categoria": CAT,
        "lhs": _michaelis_menten_6,
        "rhs": lambda: Fraction(6),
        "pasos": ["v = 10·3/(2+3) = 30/5 = 6"],
    },

    "resonancia_proteina_72": {
        "nombre": "f_resonancia(n=1) = 72",
        "categoria": CAT,
        "lhs": _resonancia_proteina_72,
        "rhs": lambda: Fraction(72),
        "pasos": [
            "f = f₀·n·φ₉",
            "= (81/2)·1·(16/9) = 72",
        ],
    },

    # ============================================================
    # EVOLUCIÓN
    # ============================================================

    "hardy_weinberg_1_4_1_2_1_4": {
        "nombre": "Hardy-Weinberg p=q=1/2",
        "categoria": CAT,
        "lhs": _hardy_weinberg,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "AA = p² = 1/4",
            "Aa = 2pq = 1/2",
            "aa = q² = 1/4",
        ],
    },

    "crecimiento_logistico_5": {
        "nombre": "dN/dt(2,10,5) = 5",
        "categoria": CAT,
        "lhs": _crecimiento_logistico_5,
        "rhs": lambda: Fraction(5),
        "pasos": ["dN/dt = 2·5·(1-5/10) = 5"],
    },

    "tiempo_duplicacion_1_3": {
        "nombre": "t_doblar(r=1) = 1/3",
        "categoria": CAT,
        "lhs": _tiempo_duplicacion,
        "rhs": lambda: Fraction(1, 3),
        "pasos": [
            "t = log₉(2)/r ≈ (1/3)/1 = 1/3",
        ],
    },

    # ============================================================
    # SISTEMAS
    # ============================================================

    "f_cardiaca_162": {
        "nombre": "f_cardiaca(m=1) = 162",
        "categoria": CAT,
        "lhs": _f_cardiaca_162,
        "rhs": lambda: Fraction(162),
        "pasos": ["f(1) = 81·2 = 162"],
    },

    "ritmo_circadiano_576": {
        "nombre": "T_circadiano = 576",
        "categoria": CAT,
        "lhs": _ritmo_circadiano_576,
        "rhs": lambda: Fraction(576),
        "pasos": [
            "T = 324·φ₉",
            "= 324·16/9 = 576",
        ],
    },

    # ============================================================
    # FOTOSÍNTESIS Y RESPIRACIÓN
    # ============================================================

    "fotosintesis_glucosa_1": {
        "nombre": "Fotosíntesis: glucosa = 1",
        "categoria": CAT,
        "lhs": _fotosintesis_glucosa,
        "rhs": lambda: Fraction(1),
        "pasos": ["6CO₂ + 6H₂O + luz → 1 glucosa"],
    },

    "fotosintesis_o2_6": {
        "nombre": "Fotosíntesis: O₂ = 6",
        "categoria": CAT,
        "lhs": _fotosintesis_o2,
        "rhs": lambda: Fraction(6),
        "pasos": ["6CO₂ → 6O₂"],
    },

    "respiracion_atp_36": {
        "nombre": "Respiración: ATP = 36",
        "categoria": CAT,
        "lhs": _respiracion_atp,
        "rhs": lambda: Fraction(36),
        "pasos": ["C₆H₁₂O₆ + 6O₂ → 36 ATP"],
    },

    "eficiencia_1_9": {
        "nombre": "η(36,108) = 1/9",
        "categoria": CAT,
        "lhs": _eficiencia_1_9,
        "rhs": lambda: Fraction(1, 9),
        "pasos": ["η = (36/108)·(1/3) = 1/9"],
    },

    # ============================================================
    # BIOFÍSICA
    # ============================================================

    "potencial_membrana_1": {
        "nombre": "V_Nernst(9,1) = 1",
        "categoria": CAT,
        "lhs": _potencial_membrana_1,
        "rhs": lambda: Fraction(1),
        "pasos": [
            "V = (R·T/F)·log₉(K_ext/K_int)",
            "= 1·log₉(9) = 1",
        ],
    },

    "hodgkin_huxley_neg5": {
        "nombre": "Hodgkin-Huxley = -5",
        "categoria": CAT,
        "lhs": _hodgkin_huxley_neg5,
        "rhs": lambda: Fraction(-5),
        "pasos": ["1·2 - 3 - 4 = -5"],
    },

    "potencial_accion_100_9": {
        "nombre": "V(t=1,tau=1) = 100/9",
        "categoria": CAT,
        "lhs": _potencial_accion_100_9,
        "rhs": lambda: Fraction(100, 9),
        "pasos": [
            "V = 0 + 100·9^(-1)",
            "= 100/9",
        ],
    },

    # ============================================================
    # VELOCIDAD DEL SONIDO EN TEJIDO
    # ============================================================

    "velocidad_tejido_342": {
        "nombre": "c_s(tejido) = 342",
        "categoria": CAT,
        "lhs": _velocidad_tejido_342,
        "rhs": lambda: Fraction(342),
        "pasos": ["c_s,9 = 342 m/s₁₀ = 420₉"],
    },

    "velocidad_agua_342": {
        "nombre": "c_s(agua) = 342",
        "categoria": CAT,
        "lhs": _velocidad_agua_342,
        "rhs": lambda: Fraction(342),
        "pasos": ["c_s,9 = 342 m/s en agua"],
    },

    "velocidad_hueso_342": {
        "nombre": "c_s(hueso) = 342",
        "categoria": CAT,
        "lhs": _velocidad_hueso_342,
        "rhs": lambda: Fraction(342),
        "pasos": ["c_s,9 = 342 m/s en hueso"],
    },

    "impedancia_342": {
        "nombre": "Z(ρ=1, c=342) = 342",
        "categoria": CAT,
        "lhs": _impedancia_342,
        "rhs": lambda: Fraction(342),
        "pasos": ["Z = ρ·c = 1·342 = 342"],
    },

    # ============================================================
    # NO-TEOREMAS
    # ============================================================

    "no_c_s_tejido_euclidiano": {
        "nombre": "c_s,9 ≠ 1540 m/s",
        "categoria": CAT,
        "lhs": _c_s9_tejido,
        "rhs": lambda: Fraction(1540),
        "pasos": [
            "El canon usa c_s,9 = 342 m/s",
            "NO usa 1540 m/s (tejido euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },

    "no_f_cardiaca_euclidiana": {
        "nombre": "F_CARDIACA_9 ≠ 72",
        "categoria": CAT,
        "lhs": _f_cardiaca_9,
        "rhs": lambda: Fraction(72),
        "pasos": [
            "El canon usa F_CARDIACA_9 = 81",
            "NO usa 72 latidos/min (euclidiano)",
        ],
        "tipo": "no_teorema_euclidiano",
    },
}


__all__ = ["TEOREMAS_BIOLOGIA", "CAT"]