from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# =====================
# CONFIGURACIÓN
# =====================

TOKEN = "PEGA_AQUI_TU_TOKEN_DE_BOTFATHER"
ADMIN_ID = 123456789  # <- TU ID DE TELEGRAM (numero)

# Métodos de pago
NEQUI = "3006369873"
BREB = "3006369873"
PAYPAL = "novatoramirez174@gmail.com"

# Precios
PRECIO_FOTO = "3.000 COP"
PRECIO_VIDEO = "5.000 COP"

# Archivos reales (NO se envían hasta que paguen)
FOTO_REAL = "foto1.jpg"
VIDEO_REAL = "video1.mp4"

# =====================
# MEMORIA SIMPLE
# =====================
pendientes = {}  # user_id : "foto" | "video"

# =====================
# COMANDOS
# =====================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    botones = [
        [InlineKeyboardButton(f"📸 Foto Premium ({PRECIO_FOTO})", callback_data="foto")],
        [InlineKeyboardButton(f"🎥 Video Premium ({PRECIO_VIDEO})", callback_data="video")]
    ]
    await update.message.reply_text(
        "👋 Bienvenido al contenido premium\n\nSelecciona lo que deseas comprar:",
        reply_markup=InlineKeyboardMarkup(botones)
    )

async def botones_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    pendientes[user_id] = query.data

    texto = (
        f"✅ Seleccionaste *{query.data.upper()}*\n\n"
        f"💰 *Métodos de pago:*\n"
        f"• Nequi: {NEQUI}\n"
        f"• Bre-B: {BREB}\n"
        f"• PayPal: {PAYPAL}\n\n"
        f"📸 *Envía la captura del pago aquí mismo.*\n"
        f"⏳ El contenido se desbloquea manualmente."
    )

    await query.edit_message_text(texto, parse_mode="Markdown")

async def captura_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.from_user.id

    if user_id not in pendientes:
        await update.message.reply_text("No tienes compras pendientes. Usa /start.")
        return

    item = pendientes[user_id]

    # Avisar al admin
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=(
            f"📩 *Nueva captura recibida*\n"
            f"Usuario: @{update.from_user.username}\n"
            f"ID: {user_id}\n"
            f"Contenido: {item}\n\n"
            f"Usa:\n/enviar {user_id} {item}"
        ),
        parse_mode="Markdown"
    )

    # reenviar la captura
    if update.message.photo:
        await context.bot.send_photo(
            chat_id=ADMIN_ID,
            photo=update.message.photo[-1].file_id
        )

    await update.message.reply_text(
        "✅ Captura recibida.\n"
        "En breve validamos el pago y te enviamos tu contenido."
    )

async def enviar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.from_user.id != ADMIN_ID:
        return

    if len(context.args) != 2:
        await update.message.reply_text("Uso: /enviar ID foto|video")
        return

    user_id = int(context.args[0])
    tipo = context.args[1]

    if tipo == "foto":
        await context.bot.send_photo(
            chat_id=user_id,
            photo=open(FOTO_REAL, "rb"),
            caption="📸 Gracias por tu compra",
            protect_content=True
        )
    elif tipo == "video":
        await context.bot.send_video(
            chat_id=user_id,
            video=open(VIDEO_REAL, "rb"),
            caption="🎥 Gracias por tu compra",
            protect_content=True
        )

    pendientes.pop(user_id, None)
    await update.message.reply_text("✅ Contenido enviado")

async def miid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Tu ID es: {update.from_user.id}")

# =====================
# INICIO
# =====================

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(botones_handler))
    app.add_handler(MessageHandler(filters.PHOTO, captura_handler))
    app.add_handler(CommandHandler("enviar", enviar))
    app.add_handler(CommandHandler("miid", miid))

    print("Bot activo ✅")
    app.run_polling()

if __name__ == "__main__":
    main()
