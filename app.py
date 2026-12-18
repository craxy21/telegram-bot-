import os
import threading
import gradio as gr
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

# --- Telegram Bot Logic ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot is alive ✅")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"You said: {update.message.text}")

def run_bot():
    if not TOKEN:
        print("TOKEN MISSING!")
        return
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    print("Bot polling started...")
    app.run_polling()

# Bot ko background thread mein chalao
threading.Thread(target=run_bot, daemon=True).start()

# --- Fake Gradio Web Page (sirf HF ko khush rakhne ke liye) ---
def hello():
    return "Bot is running!"

demo = gr.Interface(fn=hello, inputs=[], outputs="text", title="Telegram Bot")
demo.launch(server_name="0.0.0.0", server_port=7860)
