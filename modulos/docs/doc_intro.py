"""Introducción y constantes."""
import streamlit as st
from base9.constantes import PHI9, PI9, THETA9, F0, CS9, C9, E9, T9, U9, N09


def mostrar_introduccion():
    st.markdown("""
    ### 🌟 ¿Qué es el Sistema Base 9 Helicoidal?

    El **Sistema Base 9 Helicoidal** es un canon matemático alternativo al
    sistema euclidiano (Base 10).

    ### 📜 Fundamentos

    1. **El Papiro Rhind** (1650 a.C.) — π₉ = 256/81
    2. **La matriz frecuencial** — 6 octavas, MI = 40.5 Hz
    3. **La espiral logarítmica** — r(θ) = r₀ · φ₉^(θ/36)

    ### ⚠️ Regla fundamental

    > **Los sistemas Base 9 y Base 10 NO se mezclan.**

    ### 🎯 Diferencias clave

    | Aspecto | Base 10 | Base 9 |
    |---------|---------|--------|
    | Razón áurea | φ = 1.618... | φ₉ = 16/9 |
    | π | 3.14159... | π₉ = 256/81 |
    | e | 2.71828... | e₉ = 9 |
    | Ángulo pleno | 360° | Θ₉ = 324° |
    | Fibonacci | F(n)=F(n-1)+F(n-2) | F₉(n)=(16/9)ⁿ |
    """)


def mostrar_constantes():
    st.markdown("### 🔢 Constantes Fundamentales")

    st.markdown("#### Algebraicas (exactas)")
    st.markdown(f"""
    | Constante | Valor | Descripción |
    |-----------|-------|-------------|
    | φ₉ | {PHI9} | Razón áurea |
    | π₉ | {PI9} | π helicoidal = φ₉² |
    | e₉ | {E9} | Constante exponencial |
    | T₉ | {T9} | Constante temporal |
    | N₀₉ | {N09} | Factor de normalización |
    """)

    st.markdown("#### Físicas")
    st.markdown(f"""
    | Constante | Valor | Descripción |
    |-----------|-------|-------------|
    | f₀ | {float(F0)} Hz | Frecuencia fundamental |
    | c_s,9 | {CS9}₉ m/s | Velocidad del sonido |
    | c₉ | {C9} | Velocidad de la luz |
    | u₉ | {U9}° | Unidad angular |
    | Θ₉ | {THETA9}° | Círculo pleno |
    """)