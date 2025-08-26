from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Replace with your token from BotFather
TOKEN = "7992135407:AAFv-ClRnbzLjnE63QnvLjqv620Y21EV5P8"

# Define what happens when user types /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! How can I assist you today?")

def main():
    # Create the app with your token
    app = Application.builder().token(TOKEN).build()

    # Add handler for /start command
    app.add_handler(CommandHandler("start", start))

    print("Bot is running...")
    app.run_polling()  # keep checking for new messages

if __name__ == "__main__":
    main()
