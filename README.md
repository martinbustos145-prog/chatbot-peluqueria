# 💈 Chatbot con IA para Barbería

Chatbot inteligente para atender clientes de una barbería 24/7. Responde consultas sobre horarios, precios, servicios, promociones y turnos usando IA generativa.

**Ideal para PyMEs** que quieren automatizar la primera línea de atención al cliente sin perder calidad ni personalidad.

---

## ✨ Características

- 🤖 **IA conversacional** con contexto del negocio
- 💬 **Interfaz web moderna** estilo WhatsApp
- 📱 **Diseño responsive** (funciona en celular y desktop)
- 💾 **Guardado de conversaciones** para análisis posterior por el dueño
- ⚡ **Respuestas en menos de 1 segundo** (usa Groq)
- 🎨 **Fácil personalización**: cambiando un solo archivo se adapta a cualquier negocio
- 🔒 **Manejo seguro de credenciales** (variables de entorno)
- 🚫 **No inventa información**: si no sabe, deriva al WhatsApp humano

---

## 🛠️ Tecnologías

- **Python 3.10+**
- **Groq API** — modelo Llama 3.3 70B (respuesta ultrarrápida)
- **Flask** — servidor web
- **HTML + CSS + JavaScript** — interfaz de chat

---

## 📦 Instalación

```bash
# 1. Cloná el repositorio
git clone https://github.com/martinbustos145-prog/chatbot-peluqueria.git
cd chatbot-peluqueria

# 2. Instalá las dependencias
pip install -r requirements.txt

# 3. Configurá tu API key de Groq
# - Obtené una gratis en: https://console.groq.com
# - Copiá .env.example a .env y pegá tu key
cp .env.example .env
```

Editá el archivo `.env` y reemplazá `tu_api_key_de_groq_aca` con tu key real.

---

## 🚀 Uso

### Modo web (recomendado para clientes)

```bash
python app.py
```

Abrí en el navegador: **http://localhost:5000**

### Modo consola (para debugging)

```bash
python bot_consola.py
```

---

## 🎨 Personalización

Todo el "cerebro" del bot (información del negocio + personalidad) está en `personalidad.py`. Editando ese único archivo, el mismo bot se adapta a cualquier tipo de negocio:

- Peluquerías, barberías, salones de belleza
- Restaurantes con delivery
- Gimnasios y estudios
- Consultorios médicos y dentistas
- Talleres, ferreterías
- Cualquier PyME que atienda clientes

---

## 📊 Ejemplo de conversación
Usuario: ¿A qué hora abren mañana?
Bot: Depende del día. De lunes a viernes abrimos de 9:00 a 20:00,
y los sábados de 9:00 a 18:00. Estamos cerrados los domingos.

Usuario: ¿Cuánto sale un corte con barba?
Bot: Un corte con barba sale $12.000. También tenemos un combo que
incluye corte, barba y cejas por $14.000.

Usuario: ¿Hacen manicura?
Bot: Eso lo tenés que consultar directamente al (261) 555-1234.
No tengo información sobre ese servicio.

---

## 📁 Estructura del proyecto
---

## 💼 Casos de uso comerciales

- **Barberías / peluquerías**: atención 24/7, reserva de turnos
- **Restaurantes**: consultas de menú, delivery, reservas
- **Consultorios**: horarios, turnos, servicios
- **Ecommerce**: consultas de productos, envíos, políticas
- **Servicios profesionales**: primera línea de atención

---

## 📄 Licencia

MIT License — libre para uso personal y comercial.

---

## 👨‍💻 Autor

**Martin Bustos**  
Desarrollador especializado en **automatización con IA para PyMEs**.

- GitHub: [@martinbustos145-prog](https://github.com/martinbustos145-prog)
- Ubicación: Mendoza, Argentina

Si necesitás un chatbot adaptado a tu negocio, contactame.