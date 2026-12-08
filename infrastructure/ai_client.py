import google.generativeai as genai
import config
from domain.memory import LunaMemory

class AIClient:
    def __init__(self):
        memoria = LunaMemory()
        
        self.model = genai.GenerativeModel(
            model_name="gemini-3-flash-preview",
            generation_config=config.generation_config,
            system_instruction=memoria.texto_personalidad
        )

    def get_response(self, historial_mensajes):
        print("Luna está pensando...")
        try:
            respuesta = self.model.generate_content(historial_mensajes)
            return respuesta.text
        except Exception as e:
            print(f"Error en el motor de IA: {e}")
            return "uy mis circuitos no quisieron procesar eso... mejor hablemos de otra cosa xd"