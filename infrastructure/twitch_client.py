from twitchio.ext import commands
import config
from domain.memory import LunaMemory
from infrastructure.ai_client import AIClient
from infrastructure.voice_client import VoiceClient  # NUEVO: Importamos la voz

class LunaTwitchBot(commands.Bot):
    def __init__(self):
        super().__init__(
            token=config.TWITCH_TOKEN, 
            prefix='!', 
            initial_channels=[config.TWITCH_CHANNEL]
        )
        self.memory = LunaMemory()
        self.ai = AIClient()
        self.voice = VoiceClient() # NUEVO

    async def event_ready(self):
        print(f'✅ Conectado a Twitch como: {self.nick}')
        print(f'🎧 Escuchando el chat en el canal: {config.TWITCH_CHANNEL}')

    async def event_message(self, message):
        if message.echo:
            return

        usuario = message.author.name
        texto_chat = message.content
        print(f"\n[Twitch] {usuario}: {texto_chat}")

        self.memory.add_user_message(usuario, texto_chat)

        # Generar respuesta con la llama
        texto_luna = self.ai.get_response(self.memory.get_history())
        print(f"Luna: {texto_luna}")

        # Enviar el texto al chat de Twitch
        await message.channel.send(texto_luna)
        
        # NUEVO
        await self.voice.speak(texto_luna)

        self.memory.add_ai_message(texto_luna)