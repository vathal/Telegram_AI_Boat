import webbrowser
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8538124255:AAEQ8ZSx1KonehhEEUfvAK_EcO5sK5UKuT4"
BOT_USERNAME = "Mutht_bot"  # without @


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello 👋 I am your bot!")


async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("You said: " + update.message.text)


def main():
    # 🔹 Open Telegram Web automatically
    webbrowser.open(f"https://web.telegram.org/k/#{BOT_USERNAME}")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

    print("Bot Running...")
    app.run_polling()


if __name__ == "__main__":
    main()
