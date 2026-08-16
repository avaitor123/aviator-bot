import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN' # BotFather থেকে পাওয়া টোকেন দিন

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    multiplier = round(random.uniform(5.0, 15.0), 2)
    msg = f"🚀 **NEW SIGNAL** 🚀\n\nTarget Multiplier: {multiplier}x\n\n*(Demo Signal)*"
    await update.message.reply_text(msg, parse_mode='Markdown')

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler('signal', signal))
    app.run_polling()
