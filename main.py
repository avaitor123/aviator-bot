import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN =8880178445:AAEi9bkQt6Oq9v15M9WhWhqbv85Yn7iwULE  # BotFather থেকে পাওয়া টোকেন দিন

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    multiplier = round(random.uniform(5.0, 15.0), 2)
    msg = f"🚀 **NEW SIGNAL** 🚀\n\nTarget Multiplier: {multiplier}x\n\n*(Demo Signal)*"
    await update.message.reply_text(msg, parse_mode='Markdown')

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler('signal', signal))
    app.run_polling()
