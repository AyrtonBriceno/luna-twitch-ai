import ollama
import config

class AIClient:
    def get_response(self, historial_mensajes):
        print("Luna está pensando...")
        respuesta = ollama.chat(
            model=config.LLM_MODEL, 
            messages=historial_mensajes, 
            options={
                'temperature': config.LLM_TEMPERATURE,
                'num_predict': 80
            }
        )
        return respuesta['message']['content']