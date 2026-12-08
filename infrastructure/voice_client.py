import edge_tts
import pygame
import asyncio
import os

class VoiceClient:
    def __init__(self):
        #audio initializer
        pygame.mixer.init()
        
        # 'es-MX-DaliaNeural'
        # es-CO-SalomeNeural  es-ES-ElviraNeural  es-PE-CamilaNeural  es-AR-ElenaNeural  es-VE-PaolaNeural
        self.voice = 'es-MX-DaliaNeural' 
        self.audio_file = "luna_voice.mp3"

    async def speak(self, text):
        try:
            print("🔊 Luna está hablando...")
            
            #audio con edge-tts
            communicate = edge_tts.Communicate(text, self.voice, rate='+20%', pitch='+15Hz', volume='+75%')
            await communicate.save(self.audio_file)
            
            #reproductor de sonido
            pygame.mixer.music.load(self.audio_file)
            pygame.mixer.music.play()
            
            #esperar a que termine de hablar antes de continuar
            while pygame.mixer.music.get_busy():
                await asyncio.sleep(0.1)
                
            #limpiar el archivo de audio para no saturar la memoria con mp3s viejos
            pygame.mixer.music.unload()
            
        except Exception as e:
            print(f"!!!!!!! Error en la voz: {e}")