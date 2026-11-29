"""Operaciones, trigonometría y frecuencia."""
import streamlit as st


def mostrar_operaciones():
    st.markdown("""
    ### 🧮 Operaciones Helicoidales

    | Operador | Nombre |
    |----------|--------|
    | **⊗** | Multiplicación helicoidal |
    | **⊕** | Suma helicoidal |
    | **⊖** | Resta helicoidal |
    | **⊙** | División helicoidal |

    ### 🎯 Axiomas

    **No existe el cero absoluto:**
    $$0_9 = \\lim_{\\theta \\to 0} \\phi_9^{\\theta/324} = 1$$

    ```python
    from base9 import H9
    a = H9(a=9)
    b = H9(a=3)
    print(a + b)  # Suma helicoidal
    print(a * b)  # Multiplicación