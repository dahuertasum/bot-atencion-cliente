# 🤖 Bot de Atención al Cliente (Telegram + IA)

Bot de atención al cliente para Telegram que responde preguntas sobre un negocio
(horarios, precios, ubicación, servicios) usando la API de Anthropic (Claude).

Pensado como **plantilla reutilizable**: se personaliza editando un solo archivo
(`business_info.py`) para adaptarlo a cualquier cliente o negocio.

## 📋 Qué necesitas antes de empezar

1. **Python 3.10 o superior** instalado en tu computador.
   Verificalo con: `python --version` (o `python3 --version`).
2. **Un token de bot de Telegram** (lo generás con @BotFather, ver más abajo).
3. **Una API key de Anthropic** — la sacás en [console.anthropic.com](https://console.anthropic.com) → API Keys.
   (Tiene un costo por uso, pero es muy bajo para pruebas: unos centavos de dólar por cientos de mensajes).

## 🚀 Instalación

1. Descomprimí esta carpeta en tu computador.

2. Abrí una terminal dentro de la carpeta del proyecto y creá un entorno virtual:

   ```bash
   python -m venv venv
   ```

3. Activá el entorno virtual:

   - **Windows:** `venv\Scripts\activate`
   - **Mac/Linux:** `source venv/bin/activate`

4. Instalá las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

5. Creá tu archivo de variables de entorno copiando la plantilla:

   - **Windows:** `copy .env.example .env`
   - **Mac/Linux:** `cp .env.example .env`

6. Abrí el archivo `.env` y completá tus dos claves:

   ```
   TELEGRAM_BOT_TOKEN=el_token_que_te_dio_botfather
   ANTHROPIC_API_KEY=tu_api_key_de_anthropic
   ```

## ✏️ Personalizar el bot para un negocio

Abrí `business_info.py` y editá:

- `NOMBRE_NEGOCIO` — el nombre del negocio.
- `INFO_NEGOCIO` — todo lo que el bot debe saber (horarios, precios, servicios, ubicación, políticas). Cuanto más detalle le des, mejor responde.
- `INSTRUCCIONES_TONO` — cómo querés que hable el bot (formal, informal, etc.).

No hace falta tocar `bot.py` para nada de esto.

## ▶️ Ejecutar el bot

Con el entorno virtual activado:

```bash
python bot.py
```

Si todo está bien configurado vas a ver en la terminal:
`Bot de [Nombre del Negocio] corriendo... (Ctrl+C para detener)`

Ahora andá a Telegram, buscá tu bot por su username y escribile `/start`. ¡Ya podés chatear con él!

- `/start` — reinicia la conversación y muestra el saludo inicial.
- `/reiniciar` — borra el historial de la conversación actual.

## 🌐 Cómo dejarlo corriendo 24/7 (para un cliente real)

Mientras estás probando, el bot solo funciona si tu computador está prendido y
corriendo `python bot.py`. Para un cliente real necesitás alojarlo en un servidor.
Opciones sencillas y económicas:

- **Railway** o **Render** — planes gratuitos/baratos, muy fáciles de configurar.
- Un **VPS barato** (DigitalOcean, Hetzner) con el bot corriendo con `screen` o `systemd`.

## 🔒 Seguridad

- El archivo `.env` con tus claves reales **nunca se sube a GitHub** (ya está en `.gitignore`).
- Si compartiste tu token de Telegram o tu API key por accidente (chat, captura, etc.), regeneralos:
  - Telegram: hablale a @BotFather y usá `/token` para generar uno nuevo.
  - Anthropic: revocá la key vieja en la consola y creá una nueva.

## 🛠️ Próximos pasos posibles (para vender como upgrade a un cliente)

- Conectar el mismo bot a WhatsApp Business API.
- Guardar el historial de conversaciones en una base de datos (para no perderlo al reiniciar).
- Agregar botones/menús en vez de solo texto libre.
- Conectar a un sistema real de reservas o pedidos.
