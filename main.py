import os
import asyncio
from threading import Thread
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "9177978411:AAG-eHpRg9ZVRK0IRb57Qe1Y_hbf9b0iIKg"
app_flask = Flask(__name__)

@app_flask.route('/')
def home():
    return "Bot Chal Raha Hai!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Namaste! Photo bhejo, main usko HD kar dunga.")

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Photo mil gayi! Thoda ruko, HD kar raha hu...")
    photo = update.message.photo[-1]
    file = await context.bot.get_file(photo.file_id)
    await file.download_to_drive("input.jpg")
    # Yahan HD wala kaam baad me jodege, abhi wahi photo wapas bhej rahe hain
    await update.message.reply_photo(photo=open("input.jpg", "rb"), caption="Ye lo, HD wali photo! (Abhi test chal raha hai)")

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app_flask.run(host="0.0.0.0", port=port)

def main():
    asyncio.set_event_loop(asyncio.new_event_loop())
    Thread(target=run_flask, daemon=True).start()
    app_bot = Application.builder().token(TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    print("Bot Chal Gaya...")
    app_bot.run_polling()

if __name__ == "__main__":
    main()
