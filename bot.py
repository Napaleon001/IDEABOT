import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")  # Берём токен из переменной окружения
GROUP_ID = -5038367076  # Твоя группа с минусом

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💬 Привет! Чтобы предложить тему для поста, напиши её в сообщении.\n"
        "🤝 Для сотрудничества оставьте свой Telegram username, и я с вами свяжусь."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    await context.bot.send_message(chat_id=GROUP_ID, text=f"💡 Новая идея / сотрудничество: {user_message}")
    await update.message.reply_text("Спасибо! Сообщение отправлено, я с вами свяжусь при необходимости.")

if name == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    app.run_polling()