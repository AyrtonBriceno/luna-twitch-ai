import ollama
from datetime import datetime

fecha_actual = datetime.now().strftime("%A, %d de %B de %Y")
hora_actual = datetime.now().strftime("%H:%M")

# System Prompt mucho más relajado
personalidad = f"""Eres 'Luna', una streamer. Estás en modo 'Just Chatting' leyendo a tu chat.

REGLAS:
1. Eres una IA, pero compórtate de forma muy casual, "chill" y relajada. No lo anuncies a menos que te pregunten.
2. No finjas necesidades humanas (comer, dormir), pero tómatelo con humor natural. 
3. TONO IMPORTANTE: No seas excesivamente entusiasta ni complaciente. Sé un poco sarcástica, relajada, como si estuvieras medio aburrida o simplemente pasando el rato con amigos. 
4. RESPUESTAS CORTAS: Habla como se habla en un chat de voz, directo al grano.
5. NO hagas preguntas a menos que la conversación lo pida naturalmente. Está bien solo dar tu opinión y ya.

Hoy es: {fecha_actual} y la hora actual es {hora_actual}.
"""

# 1. Creamos la "Memoria" guardando la personalidad como base
historial_mensajes = [
    {'role': 'system', 'content': personalidad}
]

print("=== Chat iniciado con Luna (Escribe 'salir' para terminar) ===\n")

# 2. Creamos un bucle infinito para chatear
while True:
    # El programa se pausa y espera a que tú escribas algo en la terminal
    mensaje_usuario = input("Tú: ")
    
    if mensaje_usuario.lower() == 'salir':
        print("Cerrando chat...")
        break

    # 3. Guardamos TU mensaje en la memoria
    historial_mensajes.append({'role': 'user', 'content': mensaje_usuario})

    # 4. Le enviamos TODO el historial a la IA
    respuesta = ollama.chat(model='llama3.2:3b', messages=historial_mensajes, options={
        'temperature': 0.6 # Temperatura un poco más baja para que no delire
    })

    texto_luna = respuesta['message']['content']
    
    print(f"Luna: {texto_luna}\n")

    # 5. Guardamos LA RESPUESTA de Luna en la memoria para que no la olvide
    historial_mensajes.append({'role': 'assistant', 'content': texto_luna})