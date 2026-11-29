"""
API REST del Motor Base 9 con FastAPI.
Ejecutar con: uvicorn api.main:app --reload
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from base9 import (
    H9, PHI9, PI9, T9, E9, N09,
    F0, CS9, C9, U9, THETA9,
    a_base9, a_base10,
    neg9, and9, or9, imp9, iff9,
    sin9, cos9, tan9,
    frecuencia_mi, frecuencia_nota, matriz_completa, NOTAS,
    espiral_logaritmica, poligono_helicoidal,
    cuadratura_circulo, area_circulo_helicoidal,
    derivada_helicoidal, integral_helicoidal,
    onda_helicoidal, energia_cinetica,
    radio_plano, radio_esferico, verificar_invariancia,
)

# ============================================================
# CONFIGURACIÓN
# ============================================================

app = FastAPI(
    title="Motor Base 9 API",
    description="API REST del Sistema Matemático Helicoidal Base 9 (Canon NSils)",
    version="0.4.0",
    contact={
        "name": "J. Inostroza P.",
    },
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# MODELOS
# ============================================================

class OperacionRequest(BaseModel):
    a: int = Field(..., description="Primer operando (entero)")
    b: int = Field(..., description="Segundo operando (entero)")
    operacion: str = Field(..., description="multiplicar | sumar | restar | dividir")


class TrigRequest(BaseModel):
    theta: float = Field(..., description="Ángulo en grados")


class LogicaRequest(BaseModel):
    a: int = Field(..., ge=0, le=8, description="Valor de verdad (0-8)")
    b: int = Field(..., ge=0, le=8, description="Valor de verdad (0-8)")
    operacion: str = Field(..., description="neg9 | and9 | or9 | imp9 | iff9")


# ============================================================
# ENDPOINTS
# ============================================================

@app.get("/")
def raiz():
    """Información de la API."""
    return {
        "nombre": "Motor Base 9 API",
        "version": "0.4.0",
        "autor": "J. Inostroza P.",
        "docs": "/docs",
        "constantes": {
            "φ9": "16/9",
            "π9": "256/81",
            "T9": "1/3",
            "e9": "9",
            "f0": f"{F0} Hz",
            "c_s9": f"{CS9} m/s9",
            "u9": f"{U9}°",
            "Θ9": f"{THETA9}°",
        },
    }


@app.get("/constantes")
def constantes():
    """Devuelve las constantes del canon."""
    return {
        "phi9": {"exacto": "16/9", "decimal": float(PHI9)},
        "pi9": {"exacto": "256/81", "decimal": float(PI9)},
        "t9": {"exacto": "1/3", "decimal": float(T9)},
        "e9": {"exacto": "9", "decimal": float(E9)},
        "n09": {"exacto": "9/10", "decimal": float(N09)},
        "f0": {"valor": F0, "unidad": "Hz"},
        "cs9": {"valor": CS9, "unidad": "m/s9"},
        "c9": {"valor": C9},
        "u9": {"valor": U9, "unidad": "°"},
        "theta9": {"valor": THETA9, "unidad": "°"},
    }


@app.post("/operar")
def operar(req: OperacionRequest):
    """Realiza una operación helicoidal."""
    ha = H9(a=req.a)
    hb = H9(a=req.b)
    
    if req.operacion == "multiplicar":
        res = ha * hb
    elif req.operacion == "sumar":
        res = ha + hb
    elif req.operacion == "restar":
        res = ha - hb
    elif req.operacion == "dividir":
        if req.b == 0:
            raise HTTPException(status_code=400, detail="División por cero")
        res = ha / hb
    else:
        raise HTTPException(status_code=400, detail=f"Operación desconocida: {req.operacion}")
    
    return {
        "operacion": req.operacion,
        "a": req.a,
        "b": req.b,
        "resultado_base10": res.a_float(),
        "resultado_representacion": str(res),
    }


@app.get("/conversion/base9/{n}")
def conv_base9(n: int):
    """Convierte un entero base 10 a base 9."""
    return {"base10": n, "base9": a_base9(n)}


@app.get("/conversion/base10/{s}")
def conv_base10(s: str):
    """Convierte un string base 9 a base 10."""
    try:
        return {"base9": s, "base10": a_base10(s)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/trigonometria/sin9")
def trig_sin9(req: TrigRequest):
    """Calcula sin9(θ)."""
    return {"theta": req.theta, "sin9": str(sin9(req.theta))}


@app.post("/trigonometria/cos9")
def trig_cos9(req: TrigRequest):
    """Calcula cos9(θ)."""
    return {"theta": req.theta, "cos9": str(cos9(req.theta))}


@app.post("/trigonometria/tan9")
def trig_tan9(req: TrigRequest):
    """Calcula tan9(θ)."""
    try:
        return {"theta": req.theta, "tan9": str(tan9(req.theta))}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/logica/evaluar")
def logica_evaluar(req: LogicaRequest):
    """Evalúa una operación lógica LH9."""
    a, b = req.a, req.b
    
    if req.operacion == "neg9":
        resultado = neg9(a)
    elif req.operacion == "and9":
        resultado = and9(a, b)
    elif req.operacion == "or9":
        resultado = or9(a, b)
    elif req.operacion == "imp9":
        resultado = imp9(a, b)
    elif req.operacion == "iff9":
        resultado = iff9(a, b)
    else:
        raise HTTPException(status_code=400, detail=f"Operación desconocida: {req.operacion}")
    
    return {
        "a": a,
        "b": b,
        "operacion": req.operacion,
        "resultado": resultado,
        "es_verdadero": resultado >= 4,
    }


@app.get("/frecuencia/mi/{octava}")
def freq_mi(octava: int):
    """Frecuencia MI en una octava."""
    if octava < 0 or octava > 5:
        raise HTTPException(status_code=400, detail="Octava debe estar en [0, 5]")
    return {"octava": octava, "frecuencia_hz": frecuencia_mi(octava)}


@app.get("/frecuencia/matriz")
def freq_matriz():
    """Matriz frecuencial completa (72 valores)."""
    m = matriz_completa()
    return {
        "notas": NOTAS,
        "octavas": [
            {"octava": i, "frecuencias": m[i]} for i in range(6)
        ]
    }


@app.get("/geometria/espiral")
def geo_espiral(r0: float = 1.0, n_puntos: int = 100):
    """Espiral logarítmica helicoidal."""
    xs, ys = espiral_logaritmica(r0=r0, n_puntos=n_puntos)
    return {"x": xs, "y": ys, "n_puntos": n_puntos}


@app.get("/geometria/poligono/{n_lados}")
def geo_poligono(n_lados: int, r0: float = 1.0):
    """Polígono helicoidal."""
    if n_lados < 3 or n_lados > 9:
        raise HTTPException(status_code=400, detail="n_lados debe estar en [3, 9]")
    vertices = poligono_helicoidal(n_lados, r0)
    return {"n_lados": n_lados, "vertices": vertices}


@app.get("/geometria/cuadratura")
def geo_cuadratura(diametro: float = 9.0):
    """Cuadratura del círculo helicoidal."""
    L = cuadratura_circulo(diametro)
    A = area_circulo_helicoidal(diametro)
    return {"diametro": diametro, "lado_cuadrado": L, "area_circulo": A}


@app.get("/dualidad/invariancia")
def dualidad_invariancia(theta: float = 36, phi: float = 0):
    """Verifica la invariancia plano/esfera."""
    plano, esferico, ok = verificar_invariancia(theta, phi)
    return {
        "theta": theta,
        "phi": phi,
        "plano": plano,
        "esferico": esferico,
        "invariancia_ok": ok,
    }


@app.get("/fisica/onda")
def fisica_onda(A: float = 1.0, k: float = 1.0, omega: float = 1.0,
                x: float = 1.0, t: float = 0.0):
    """Evalúa una onda helicoidal."""
    psi = onda_helicoidal(A, k, omega, x, t)
    return {"A": A, "k": k, "omega": omega, "x": x, "t": t, "psi": psi}