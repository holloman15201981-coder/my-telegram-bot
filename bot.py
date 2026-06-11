import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
import yt_dlp

# دانانی ڕێکخستنی لۆگ بۆ ئەوەی بزانین بۆتەکە چی دەکات
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('سڵاو! لینکێکی تیکتۆک یان ئینستاگرام بنێرە تا بۆت دابەزێنم.')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    if "tiktok.com" in url or "instagram.com" in url:
        await update.message.reply_text("خەریکی دابەزاندنم، تکایە چاوەڕێ بکە...")
        # لێرەدا کۆدی yt-dlp بۆ دابەزاندن کار دەکات
    else:
        await update.message.reply_text("تکایە تەنها لینک بنێرە.")

if __name__ == '__main__':
    application = ApplicationBuilder().token('YOUR_BOT_TOKEN_HERE').build()
    
    application.add_handler(CommandHandler('start', start))
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    
    application.run_polling()
