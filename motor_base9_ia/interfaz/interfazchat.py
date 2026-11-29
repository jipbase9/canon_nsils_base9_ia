"""
Chat conversacional con contexto.
"""
from ..nucleo import verificar, demostrar
from ..conocimiento.integrador import TEOREMAS_AVANZADOS
from .parser_grafico import parsear_comando

class ChatMotorIA:
    def __init__(self):
        self.historial = []
        self.contexto = {
            "ultimo_solido": None,
            "ultimo_color": None,
            "escena": [],
        }
    
    def procesar(self, texto):
        """Procesa un mensaje del usuario."""
        self.historial.append(("user", texto))
        
        # 1. Intentar parsear como comando gráfico
        comando = parsear_comando(texto)
        if comando["accion"] != "desconocido" and comando["solido"]:
            respuesta = self._ejecutar_comando_grafico(comando)
            self.historial.append(("ia", respuesta))
            return {"tipo": "grafico", "comando": comando, "respuesta": respuesta}
        
        # 2. Intentar verificar como teorema
        if self._es_consulta_teorema(texto):
            resultado = self._buscar_teorema(texto)
            self.historial.append(("ia", resultado))
            return {"tipo": "teorema", "respuesta": resultado}
        
        # 3. Respuesta genérica
        respuesta = "No entendí. Prueba con: 'dibuja un cubo rojo' o '¿cuánto es π₉?'"
        self.historial.append(("ia", respuesta))
        return {"tipo": "desconocido", "respuesta": respuesta}
    
    def _ejecutar_comando_grafico(self, comando):
        """Crea el objeto en la escena."""
        self.contexto["ultimo_solido"] = comando["solido"]
        self.contexto["ultimo_color"] = comando["color"]
        
        msg = f"✅ Creando {comando['solido']}"
        if comando["color"]:
            msg += f" de color {comando['color']}"
        if comando["tamaño"]:
            msg += f" de tamaño {comando['tamaño']}"
        
        return msg
    
    def _es_consulta_teorema(self, texto):
        return any(p in texto.lower() for p in ["cuánto", "cuanto", "verifica", "es"])
    
    def _buscar_teorema(self, texto):
        """Busca un teorema por similitud."""
        for nombre, info in TEOREMAS_AVANZADOS.items():
            if any(p in texto.lower() for p in nombre.split("_")):
                return f"📐 {info['nombre']}"
        return "No encontré ese teorema."