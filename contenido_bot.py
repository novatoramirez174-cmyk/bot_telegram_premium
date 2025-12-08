from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

# ===============================
# CONFIGURACIÓN
# ===============================

TOKEN = "8513088038:AAGIOeav5cY1VC60t8aSukZGdYDmXHIUwGQ"

PRECIO_FOTO = "3.000 COP"
PRECIO_VIDEO = "5.000 COP"

NEQUI = "3006369873"
BREB = "3006369873"
PAYPAL = "novatoramirez174@gmail.com"

# ===============================
# COMANDOS
# ===============================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 ¡Bienvenido!\n\n"
        "💎 Contenido premium disponible\n\n"
        "📸 /fotos – Fotos premium\n"
        "🎥 /videos – Videos premium\n"
        "💳 /pago – Métodos de pago\n"
    )

async def fotos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"📸 *FOTOS PREMIUM*\n\n"
        f"💰 Precio: {PRECIO_FOTO}\n\n"
        f"Para comprar:\n"
        f"1️⃣ Realiza el pago\n"
        f"2️⃣ Envía la captura por este chat\n"
        f"3️⃣ El contenido se envía manualmente ✅",
        parse_mode="Markdown"
    )

async def videos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"🎥 *VIDEOS PREMIUM*\n\n"
        f"💰 Precio: {PRECIO_VIDEO}\n\n"
        f"Para comprar:\n"
        f"1️⃣ Realiza el pago\n"
        f"2️⃣ Envía la captura por este chat\n"
        f"3️⃣ El contenido se envía manualmente ✅",
        parse_mode="Markdown"
    )

async def pago(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💳 *MÉTODOS DE PAGO*\n\n"
        f"📱 *Nequi:* {NEQUI}\n"
        f"🏦 *Bre-B:* {BREB}\n"
        f"🌐 *PayPal:* {PAYPAL}\n\n"
        "📌 Envía la captura del pago aquí mismo.\n"
        "El acceso se habilita manualmente.",
        parse_mode="Markdown"
    )

# ===============================
# MAIN
# ===============================

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("fotos", fotos))
    app.add_handler(CommandHandler("videos", videos))
    app.add_handler(CommandHandler("pago", pago))

    print("✅ Bot iniciado correctamente...")
    app.run_polling()

if __name__ == "__main__":
    main()
