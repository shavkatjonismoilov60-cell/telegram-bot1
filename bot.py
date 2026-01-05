from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# BotFather’dan olingan token
TOKEN = "8370589984:AAFEnndkrmKGhDRXvSlf6go5EEJGI_jeQjY"  # # Bu sizning bot tokeningiz

# Admin username va ID
ADMIN_USERNAME = "Himself1024"  # # Adminning Telegram username
ADMIN_ID = 1614714300           # # Adminning Telegram ID

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        # Telegram yulduzlarini sotib olish tugmasi
        [InlineKeyboardButton("Telegram yulduzlarini sotib olish", url="https://t.me/YourTelegramChannel")],
        # Admin bilan bog‘lanish tugmasi
        [InlineKeyboardButton("Admin bilan bog‘lanish", url=f"https://t.me/{ADMIN_USERNAME}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Salom! Sizni buyurtma sahifasiga yo‘naltiraman. Quyidagi tugmalardan birini tanlang:",
        reply_markup=reply_markup
    )

# /help komandasi
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Buyurtma uchun 'Telegram yulduzlarini sotib olish' tugmasini bosing yoki admin bilan bog‘laning."
    )

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.run_polling()

