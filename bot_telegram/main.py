from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "7552966085:AAFCi99DNWyUGepqGlD6ULKTaVHhJsr9olI"

# Command /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📦 Beli App Premium", callback_data="buy")],
        [InlineKeyboardButton("ℹ️ Bantuan", callback_data="help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Selamat datang di Toko App Premium 🚀", reply_markup=reply_markup)

# Menu callback
async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "buy":
        await query.edit_message_text(
            "Silakan lakukan pembayaran:\n\n💳 Bank/QRIS: 123456789\n"
            "Setelah bayar, kirim bukti ke admin @username."
        )
    elif query.data == "help":
        await query.edit_message_text("Hubungi admin di @username untuk bantuan.")

# Jalankan Bot
def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu_handler))
    app.run_polling()

if __name__ == "__main__":
    main()
