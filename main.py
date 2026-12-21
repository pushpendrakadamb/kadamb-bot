import os, threading
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes, CommandHandler
from flask import Flask, send_from_directory, abort

TOKEN = os.environ.get("TOKEN", "APNA_TOKEN_YAHAN_MAT_DALO")
os.makedirs("files", exist_ok=True)
app = Flask(__name__)

@app.route('/')
def home():
    return "Kadamb File To Link Bot Chal Raha Hai ✅"

@app.route('/file/<filename>')
def serve_file(filename):
    if os.path.exists(f"files/{filename}"):
        return send_from_directory("files", filename)
    return abort(404)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Namaste! Main Kadamb File To Link Bot hun.\n\nMujhe koi Video / Photo / PDF bhejo, main uska Direct Link bana dunga.")

async def handle_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    file_obj = None
    name = None
    if msg.document:
        file_obj = await msg.document.get_file()
        name = msg.document.file_name
    elif msg.video:
        file_obj = await msg.video.get_file()
        name = f"{msg.video.file_unique_id}.mp4"
    elif msg.photo:
        file_obj = await msg.photo[-1].get_file()
        name = f"{msg.photo[-1].file_unique_id}.jpg"
    if not file_obj:
        await msg.reply_text("Koi file bhejo - Video / Photo / PDF")
        return
    await msg.reply_text("⏳ File upload ho rahi hai...")
    safe_name = name.replace(" ", "_")
    await file_obj.download_to_drive(f"files/{safe_name}")
    base_url = os.environ.get("RENDER_EXTERNAL_URL", "https://AAPKA-LINK.onrender.com")
    link = f"{base_url}/file/{safe_name}"
    await msg.reply_text(f"✅ Ho gaya! Kadamb ka Link:\n\n🔗 {link}\n\n📁 File: {name}")

def run_flask():
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    bot_app = Application.builder().token(TOKEN).build()
    bot_app.add_handler(CommandHandler("start", start))
    bot_app.add_handler(MessageHandler(filters.Document.ALL | filters.VIDEO | filters.PHOTO, handle_file))
    bot_app.run_polling()
