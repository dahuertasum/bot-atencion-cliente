# =========================================================
# bot.py
#
# Bot de atencion al cliente para Telegram, usando la API
# de Anthropic (Claude) para responder preguntas basandose
# en la informacion del negocio definida en business_info.py
# =========================================================

import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
from anthropic import Anthropic

from business_info import NOMBRE_NEGOCIO, INFO_NEGOCIO, INSTRUCCIONES_TONO

# ---------- Configuracion inicial ----------

load_dotenv()  # Carga las variables desde el archivo .env

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

if not TELEGRAM_TOKEN or not ANTHROPIC_API_KEY:
    raise ValueError(
        "Faltan variables de entorno. Revisa que tu archivo .env tenga "
        "TELEGRAM_BOT_TOKEN y ANTHROPIC_API_KEY definidos."
    )

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

client = Anthropic(api_key=ANTHROPIC_API_KEY)

# Guardamos el historial de conversacion por usuario (en memoria)
# Nota: al reiniciar el bot se pierde. Para produccion real conviene
# guardar esto en una base de datos.
historial_por_usuario = {}

SYSTEM_PROMPT = f"""
Eres el asistente virtual de atencion al cliente de "{NOMBRE_NEGOCIO}".

Esta es la informacion oficial del negocio que debes usar para responder:
{INFO_NEGOCIO}

Instrucciones de tono y comportamiento:
{INSTRUCCIONES_TONO}
"""


# ---------- Comandos ----------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    usuario_id = update.effective_user.id
    historial_por_usuario[usuario_id] = []  # Reinicia el historial

    await update.message.reply_text(
        f"¡Hola! 👋 Soy el asistente virtual de {NOMBRE_NEGOCIO}.\n\n"
        "Puedo ayudarte con horarios, precios, ubicación, reservas y más. "
        "¿En qué te puedo ayudar?"
    )


async def reiniciar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    usuario_id = update.effective_user.id
    historial_por_usuario[usuario_id] = []
    await update.message.reply_text("Listo, empezamos de cero 🙂 ¿En qué te ayudo?")


# ---------- Manejo de mensajes ----------

async def responder_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):
    usuario_id = update.effective_user.id
    mensaje_usuario = update.message.text

    if usuario_id not in historial_por_usuario:
        historial_por_usuario[usuario_id] = []

    historial = historial_por_usuario[usuario_id]
    historial.append({"role": "user", "content": mensaje_usuario})

    # Le mostramos al usuario que el bot esta "escribiendo"
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    try:
        respuesta = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=400,
            system=SYSTEM_PROMPT,
            messages=historial,
        )
        texto_respuesta = respuesta.content[0].text

    except Exception as e:
        logger.error(f"Error llamando a la API de Anthropic: {e}")
        texto_respuesta = (
            "Uy, tuve un problema técnico respondiendo tu mensaje 😅. "
            "¿Podés intentar de nuevo en un momento?"
        )

    historial.append({"role": "assistant", "content": texto_respuesta})

    # Evitar que el historial crezca indefinidamente (nos quedamos con los
    # ultimos 20 mensajes, 10 turnos de conversacion aprox.)
    if len(historial) > 20:
        historial_por_usuario[usuario_id] = historial[-20:]

    await update.message.reply_text(texto_respuesta)


# ---------- Arranque del bot ----------

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reiniciar", reiniciar))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder_mensaje))

    logger.info(f"Bot de {NOMBRE_NEGOCIO} corriendo... (Ctrl+C para detener)")
    app.run_polling()


if __name__ == "__main__":
    main()
