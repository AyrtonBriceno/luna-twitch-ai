from twitchio.ext import commands
import config
from domain.memory import LunaMemory
from infrastructure.ai_client import AIClient
from infrastructure.voice_client import VoiceClient  

class LunaTwitchBot(commands.Bot):
    def __init__(self):
        super().__init__(
            token=config.TWITCH_TOKEN, 
            prefix='!', 
            initial_channels=[config.TWITCH_CHANNEL]
        )
        self.memory = LunaMemory()
        self.ai = AIClient()
        self.voice = VoiceClient()
        
        # SEMÁFORO: Controla si Luna está ocupada pensando o hablando
        self.luna_ocupada = False 

    async def event_ready(self):
        print(f'✅ Conectado a Twitch como: {self.nick}')
        print(f'🎧 Escuchando el chat en el canal: {config.TWITCH_CHANNEL}')

    async def event_message(self, message):
        # Ignorar mensajes del propio bot
        if message.echo:
            return

        # EL SEMÁFORO EN ACCIÓN: Si está en rojo, ignoramos el mensaje y salimos
        if self.luna_ocupada:
            return

        # Ponemos el semáforo en rojo para bloquear a los demás
        self.luna_ocupada = True 

        try:
            usuario = message.author.name
            texto_chat = message.content
            print(f"\n[Twitch] {usuario}: {texto_chat}")

            # 1. Guardamos lo que dijo el usuario
            self.memory.add_user_message(usuario, texto_chat)

            # 2. Luna piensa su respuesta
            texto_luna = self.ai.get_response(self.memory.get_history())
            print(f"Luna: {texto_luna}")

            # 3. Escribimos los subtítulos para OBS
            with open("subtitulos.txt", "w", encoding="utf-8") as archivo_texto:
                archivo_texto.write(texto_luna)
                
            # 4. Luna habla (esperamos a que termine el audio)
            await self.voice.speak(texto_luna)
            
            # 5. Limpiamos los subtítulos cuando termina de hablar
            with open("subtitulos.txt", "w", encoding="utf-8") as archivo_texto:
                archivo_texto.write("")

            # 6. Guardamos su respuesta en la memoria
            self.memory.add_ai_message(texto_luna)

        finally:
            # SÚPER IMPORTANTE: Pase lo que pase (incluso si la API de voz o Gemini fallan),
            # el semáforo SIEMPRE vuelve a ponerse en verde para el siguiente mensaje.
            self.luna_ocupada = False