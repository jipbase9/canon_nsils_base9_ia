"""
Módulo de voz: STT (voz→texto) y TTS (texto→voz).
"""
import io
import tempfile

# STT
def transcribir_audio(audio_bytes):
    """
    Convierte bytes de audio a texto.
    Usa faster-whisper si está instalado.
    """
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel("tiny", device="cpu", compute_type="int8")
        
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            f.write(audio_bytes)
            path = f.name
        
        segments, _ = model.transcribe(path, language="es")
        return " ".join(s.text for s in segments)
    except ImportError:
        raise ImportError("Instala: pip install faster-whisper")


# TTS
def generar_audio(texto, voz="es-ES-AlvaroNeural"):
    """
    Convierte texto a bytes de audio MP3.
    Usa edge-tts (voces neuronales de Microsoft).
    """
    try:
        import asyncio
        import edge_tts
        
        async def _generar():
            communicate = edge_tts.Communicate(texto, voz)
            audio_bytes = b""
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    audio_bytes += chunk["data"]
            return audio_bytes
        
        return asyncio.run(_generar())
    except ImportError:
        raise ImportError("Instala: pip install edge-tts")