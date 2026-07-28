"""
Servidor web del chatbot de Barbería El Corte.
Corré este script y abrí http://localhost:5000 en el navegador.
"""

import os
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv
from personalidad import PROMPT_SISTEMA

load_dotenv()

app = Flask(__name__)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODELO = "llama-3.3-70b-versatile"
CARPETA_LOGS = "conversaciones"


# ============================================================
# GUARDADO DE CONVERSACIONES
# ============================================================
def guardar_conversacion(session_id, mensajes):
    """Guarda la conversación en un JSON para que el dueño la revise."""
    os.makedirs(CARPETA_LOGS, exist_ok=True)
    fecha = datetime.now().strftime("%Y-%m-%d")
    ruta = os.path.join(CARPETA_LOGS, f"conversaciones_{fecha}.json")

    # Cargamos las conversaciones existentes del día
    if os.path.exists(ruta):
        with open(ruta, "r", encoding="utf-8") as f:
            try:
                datos = json.load(f)
            except json.JSONDecodeError:
                datos = {}
    else:
        datos = {}

    datos[session_id] = {
        "ultima_actualizacion": datetime.now().isoformat(),
        "mensajes": mensajes,
    }

    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)


# ============================================================
# RUTAS
# ============================================================
@app.route("/")
def index():
    """Página principal con el chat."""
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """Endpoint que recibe un mensaje y devuelve la respuesta del bot."""
    data = request.get_json()
    mensaje_usuario = data.get("mensaje", "").strip()
    historial = data.get("historial", [])
    session_id = data.get("session_id", "anonimo")

    if not mensaje_usuario:
        return jsonify({"error": "Mensaje vacío"}), 400

    # Reconstruimos los mensajes en formato Groq
    mensajes = [{"role": "system", "content": PROMPT_SISTEMA}]
    for m in historial:
        mensajes.append({"role": m["role"], "content": m["content"]})
    mensajes.append({"role": "user", "content": mensaje_usuario})

    try:
        respuesta = client.chat.completions.create(
            model=MODELO,
            messages=mensajes,
            temperature=0.7,
            max_tokens=500,
        )
        contenido = respuesta.choices[0].message.content

        # Guardamos la conversación (sin el system prompt)
        historial_a_guardar = historial + [
            {"role": "user", "content": mensaje_usuario, "hora": datetime.now().strftime("%H:%M")},
            {"role": "assistant", "content": contenido, "hora": datetime.now().strftime("%H:%M")},
        ]
        guardar_conversacion(session_id, historial_a_guardar)

        return jsonify({"respuesta": contenido})

    except Exception as e:
        return jsonify({
            "respuesta": f"Ups, tuvimos un problema técnico. Escribinos al (261) 555-1234."
        }), 500


if __name__ == "__main__":
    print("=" * 60)
    print("  💈 BARBERÍA EL CORTE - Chatbot Web")
    print("=" * 60)
    print("Servidor corriendo en: http://localhost:5000")
    print("Abrí ese link en tu navegador.")
    print("Para detener el servidor: Ctrl+C")
    print("=" * 60)
    app.run(debug=True, port=5000)