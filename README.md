# 🔢 Motor Matemático Base 9 — Canon NSils / Base 9 Mathematical Engine

**Sistema Helicoidal Matemático + Motor IA (Versión Cerrada / Closed Final Release)**

[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-red)](https://streamlit.io/)
[![Tests](https://img.shields.io/badge/Tests-2551%20passed-brightgreen)]()
[![Canon](https://img.shields.io/badge/Canon-Fraction%20puro-gold)]()
[![Status](https://img.shields.io/badge/Status-Closed%20%2F%20Final-lightgrey)]()
[![License](https://img.shields.io/badge/License-Strict%20Academic%20Only-darkred)](LICENSE)

🌐 **Idioma / Language:** [Español](#-versión-en-español) | [English](#-english-version)

---

# 🇪🇸 Versión en Español

## 📖 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Características Principales](#características-principales)
3. [Instalación y Ejecución](#instalación-y-ejecución)
4. [Estado Cerrado del Proyecto](#estado-cerrado-del-proyecto)
5. [Autor y Contacto](#autor-y-contacto)
6. [Licencia e Integridad del Sistema](#licencia-e-integridad-del-sistema)

---

## 🌟 Introducción

El **Motor Matemático Base 9** es una implementación completa, cerrada y autoconsistente del **Canon NSils**: una reformulación matemática alternativa al sistema euclidiano basada en:

- **Base numérica 9** (no 10)
- **Círculo pleno de 324°** ($9 \times 36^\circ$, no 360°)
- **Aritmética racional exacta** (`Fraction` puro, cero `float` en el núcleo)
- **Operadores helicoidales** ($\oplus, \ominus, \otimes, \odot$)
- **Constantes canónicas exactas** ($\varphi_9 = 16/9$, $\pi_9 = 256/81$, $T_9 = 1/3$, $f_0 = 40.5\text{ Hz}$)

El sistema integra tres componentes principales:

| Componente | Descripción |
|---|---|
| **`base9/`** | Núcleo matemático del canon (58 módulos matemáticos + 51 módulos de interfaz) |
| **`motor_base9_ia/`** | Motor simbólico y de razonamiento matemático |
| **`base9_lean`** | Motor y validador matemático del Canon Nsils Bse 9 |

---

## ✨ Características Principales

### 🧮 Núcleo Matemático (`base9/`)
- **Aritmética exacta (`Fraction` puro):** cero aproximaciones de punto flotante (`float`) en la lógica interna.
- **Sin dependencias euclidianas:** cero uso de `math` o `numpy` para las constantes y funciones fundamentales del canon.
- **Identidad pitagórica del canon:** $\sin_9^2 + \cos_9^2 = 80/81$ (no $1$).
- **Auditoría automática:** verificación de coherencia canónica en Python y regresión ejecutada al inicio.
- **Auditoría automática:** verificación de coherencia canónica en Lean .

### 🧠 Motor IA (`motor_base9_ia/`)
- **Verificador** multi-estrategia (4 modos)
- **Demostrador** paso a paso con justificación formal
- **Descubridor** de patrones y conjeturas (449 conjeturas encontradas)
- **Curador** de interés (alto / medio / bajo / trivial)
- **Razonador** de conjeturas a teoremas
- **Explorador** de conjeturas a teoremas
- **Explicador** de conjeturas a teoremas
- **Deductor** de conjeturas a teoremas
- **Promotor** de conjeturas a teoremas
- **Interfaz Streamlit** interactiva y REPL

---

## 🚀 Instalación y Ejecución

### Requisitos
- **Python 3.10+**
- **pip**

### Instalación de dependencias

```bash
pip install streamlit plotly numpy pillow imageio imageio-ffmpeg pytest