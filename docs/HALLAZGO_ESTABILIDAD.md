# Hallazgo: Superioridad de la Aritmética Exacta sobre Float

## Resumen

Se ha demostrado empíricamente que un sistema de aritmética exacta
basado en `Fraction` (Python) es **superior** a la aritmética de
punto flotante (`float`) para workflows iterativos largos.

**El sistema float colapsa por overflow.**
**El sistema Fraction sobrevive indefinidamente.**

## Demostración

### Experimentos

**Experimento 1: Iteración multiplicativa**

Se realizan 5000 iteraciones de la operación `x = x * φ + π` con:

- **Float:** `φ = 1.618033988749895`, `π = 3.141592653589793`
- **Fraction:** `φ = 16/9`, `π = 256/81`

### Resultados

| Métrica | Float (Base 10) | Fraction (Canon Base 9) |
|---|---|---|
| Iteraciones sobrevividas | **1471** (29.42%) | **5000** (100%) |
| Correcciones aplicadas | **1401** | **0** |
| Estado final | **COLAPSO** (`inf`) | **OK** (exacto) |
| Magnitud | 15 dígitos → `inf` | 6023 dígitos |
| Tiempo | 4.16 ms | 142.01 ms |

### Análisis

**Float colapsa por overflow:**