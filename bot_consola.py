"""
Chatbot de Barbería El Corte - Versión consola.
Corré este script para chatear con el bot desde la terminal.
"""

import os
from groq import Groq
from dotenv import load_dotenv
from personalidad import PROMPT_SISTEMA

# Cargamos la API key desde .env
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Modelo a usar (rápido y bueno para chat)
MODELO = "llama-3.3-70b-versatile"


def chat():
    """Bucle principal del chat."""
    print("=" * 60)
    print("  💈 BARBERÍA EL CORTE - Asistente Virtual")
    print("=" * 60)
    print("Escribí tu mensaje. Para salir escribí 'salir'.")
    print("-" * 60)

    # Historial de la conversación (para que el bot recuerde el contexto)
    historial = [
        {"role": "system", "content": PROMPT_SISTEMA}
    ]

    # Mensaje inicial del bot
    respuesta_inicial = enviar_mensaje(historial, "Hola")
    print(f"\n🤖 Bot: {respuesta_inicial}\n")
    historial.append({"role": "user", "content": "Hola"})
    historial.append({"role": "assistant", "content": respuesta_inicial})

    # Bucle de conversación
    while True:
        mensaje_usuario = input("👤 Vos: ").strip()

        if not mensaje_usuario:
            continue

        if mensaje_usuario.lower() in ["salir", "exit", "chau", "adios"]:
            print("\n🤖 Bot: ¡Hasta pronto! Cualquier consulta, escribinos.\n")
            break

        # Agregamos el mensaje del usuario al historial
        historial.append({"role": "user", "content": mensaje_usuario})

        # Pedimos respuesta al bot
        respuesta = enviar_mensaje(historial, mensaje_usuario)

        # Agregamos la respuesta al historial
        historial.append({"role": "assistant", "content": respuesta})

        print(f"\n🤖 Bot: {respuesta}\n")


def enviar_mensaje(historial, mensaje_nuevo):
    """Envía el historial + mensaje nuevo a Groq y devuelve la respuesta."""
    try:
        respuesta = client.chat.completions.create(
            model=MODELO,
            messages=historial,
            temperature=0.7,
            max_tokens=500,
        )
        return respuesta.choices[0].message.content
    except Exception as e:
        return f"Ups, tuvimos un problema técnico ({e}). Intentá de nuevo o escribinos al (261) 555-1234."


if __name__ == "__main__":
    if not os.getenv("GROQ_API_KEY"):
        print("✗ ERROR: Falta la API key en el archivo .env")
        print("  Creá un archivo .env con: GROQ_API_KEY=tu_key")
    else:
        chat()