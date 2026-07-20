import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
import re

# ------------------- تنظیمات -------------------
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = "8990565046:AAEVW6G-F0RToo-GY7t-VHMkGwruv5Tc4uQ"  # ←←← اینجا توکن رباتت رو بذار

# ------------------- پیام شروع -------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "👋 **سلام به دانلودر اینستاگرام فرا خوش اومدی!** 🚀\n\n"
        "سریع‌ترین و بهترین راه برای دانلود هر چیزی از اینستاگرام 📥"
    )
    
    keyboard = [
        [InlineKeyboardButton("📹 دانلود ویدیو / ریلز / عکس", callback_data="download")],
        [InlineKeyboardButton("📖 آموزش دانلود", callback_data="tutorial")],
        [
            InlineKeyboardButton("ℹ️ درباره ربات", callback_data="about"),
            InlineKeyboardButton("❓ چرا فرا؟", callback_data="why")
        ]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode='MarkdownV2')

# ------------------- هندلر دکمه‌ها -------------------
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "download":
        msg = (
            "📹 **عالی!** حالا فقط کافیه لینک پست، ریلز، استوری یا عکس رو از اینستاگرام کپی کنی "
            "و اینجا برام بفرستی.\n\n"
            "من برات دانلود می‌کنم و با بهترین کیفیت ارسال می‌کنم ⚡"
        )
        await query.edit_message_text(msg, parse_mode='MarkdownV2')

    elif query.data == "tutorial":
        tutorial = (
            "🤖 **سلام! به فرا دانلودر خوش اومدی** 🚀\n\n"
            "با چند کلیک ساده هر محتوایی از اینستاگرام رو دانلود کن!\n\n"
            "۱️⃣ پست/ریلز/عکس مورد نظرت رو باز کن 📸\n"
            "۲️⃣ روی ⋮ (سه نقطه) بزن → **Copy Link** 🔗\n"
            "۳️⃣ لینک رو همین‌جا برام بفرست 📥\n\n"
            "**ویژگی‌های فرا دانلودر:**\n"
            "✅ سرعت بالا + کیفیت عالی\n"
            "✅ کاملاً رایگان و نامحدود\n"
            "✅ پشتیبانی از ویدیو، ریلز، عکس و استوری\n"
            "💡 فقط پیج‌های عمومی کار می‌کنن\n\n"
            "همین الان لینک بفرست و تست کن! 👇"
        )
        await query.edit_message_text(tutorial, parse_mode='MarkdownV2')

    elif query.data == "about":
        about = (
            "🤖 **من دانلودر اینستاگرام فرا هستم** 🌟\n\n"
            "ممنون که ما رو انتخاب کردی 🙏\n"
            "هدفمون اینه که دانلود از اینستاگرام رو برای همه راحت و سریع کنیم."
        )
        await query.edit_message_text(about, parse_mode='MarkdownV2')

    elif query.data == "why":
        why = (
            "❓ **چرا دانلودر فرا؟** 🔥\n\n"
            "چون:\n"
            "✅ ۱۰۰٪ رایگان و بدون محدودیت\n"
            "✅ بدون نیاز به پرداخت یا لاگین\n"
            "✅ سرعت عالی و کیفیت اورجینال\n"
            "✅ همیشه در خدمت تو هستیم 💪\n\n"
            "فرا دانلودر = انتخاب هوشمند!"
        )
        await query.edit_message_text(why, parse_mode='MarkdownV2')

# ------------------- دریافت لینک -------------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    
    # تشخیص لینک اینستاگرام
    if re.search(r'instagram\.com', text):
        await update.message.reply_text("🔄 در حال دانلود... لطفاً کمی صبر کن ⏳")
        
        # اینجا بعداً instagrapi یا API اضافه می‌کنی
        await update.message.reply_text(
            "✅ **دانلود با موفقیت انجام شد!**\n\n"
            "در نسخه کامل فایل مستقیم ارسال میشه.\n"
            "لینک دریافتی: " + text[:100] + "..."
        )
    else:
        await update.message.reply_text("🔗 لطفاً لینک اینستاگرام رو بفرست تا برات دانلود کنم!")

# ------------------- راه‌اندازی ربات -------------------
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🚀 ربات فرا دانلودر آنلاین شد!")
    app.run_polling()

if __name__ == '__main__':
    main()
