import logging
from telegram import Update, KeyboardButton, ReplyKeyboardMarkup, MenuButtonWebApp, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Loggingni sozlash (xatolarni ko'rish uchun foydali)
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

TOKEN = "8793171481:AAEzUY_eZEpPgZdi6Ll9v-KhRorVKab26to"

# Web App URL - Buni Vercel havolangizga almashtirishni tavsiya qilaman
WEB_APP_URL = "https://lingua-webapp.vercel.app"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Foydalanuvchidan telefon raqamini so'rash
    keyboard = [[KeyboardButton("📱 Telefon raqamni yuborish", request_contact=True)]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)
    
    await update.message.reply_text(
        "Lingua Tarjima botiga xush kelibsiz! \n\n"
        "Xizmatlardan foydalanish uchun telefon raqamingizni yuboring.",
        reply_markup=reply_markup
    )

async def contact_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    contact = update.message.contact
    phone_number = contact.phone_number
    
    # Ma'lumotlarni saqlash (Bazaga ulasangiz bo'ladi)
    context.user_data["phone"] = phone_number

    await update.message.reply_text(
        f"Rahmat! Sizning {phone_number} raqamingiz muvaffaqiyatli saqlandi. ✅\n"
        "Endi quyidagi menyu orqali xizmatlarni tanlashingiz mumkin."
    )
    
    # Asosiy menyu
    keyboard = [
        ["🆕 Yangi buyurtma", "📦 Buyurtmalarim"],
        ["ℹ️ Biz haqimizda"],
        ["❓ Yordam", "💵 Narxlar ro'yxati"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text("Menyudan birini tanlang:", reply_markup=reply_markup)

async def set_menu_button(context: ContextTypes.DEFAULT_TYPE):
    # Botning pastki chap burchagidagi "Open App" tugmasini sozlash
    await context.bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(
            text="Ilovani ochish",
            web_app=WebAppInfo(url=WEB_APP_URL)
        )
    )

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Bot ishga tushishi bilan menyu tugmasini o'rnatish
    app.job_queue.run_once(set_menu_button, 0)

    # Handlerlar
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.CONTACT, contact_handler))

    print("Bot ishga tushdi...")
    app.run_polling()