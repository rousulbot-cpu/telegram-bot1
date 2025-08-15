# 필요한 라이브러리를 가져옵니다. (প্রয়োজনীয় লাইব্রেরি ইম্পোর্ট করা হচ্ছে)
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# আপনার বট টোকেন এখানে পেস্ট করুন
BOT_TOKEN = "8169453839:AAExnBH6iii3tUSdTjclcD4YWqYzstajzWY" 

# /start কমান্ডের জন্য ফাংশন
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/start কমান্ড দিলে এই মেসেজটি পাঠাবে"""
    user = update.effective_user
    await update.message.reply_html(
        f"হাই {user.mention_html()}! আমি আপনার টেস্ট বট। আমাকে কিছু একটা লিখে পাঠান।",
    )

# /help কমান্ডের জন্য ফাংশন
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/help কমান্ড দিলে এই মেসেজটি পাঠাবে"""
    await update.message.reply_text("আমাকে কোনো মেসেজ পাঠান, আমি সেটারই উত্তর দেবো!")

# যেকোনো টেক্সট মেসেজের উত্তর দেওয়ার জন্য ফাংশন (Echo)
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """ব্যবহারকারীর পাঠানো মেসেজটিকেই আবার উত্তর হিসেবে পাঠাবে"""
    await update.message.reply_text(update.message.text)

def main() -> None:
    """বটটি চালু করার জন্য মূল ফাংশন"""
    # অ্যাপ্লিকেশন তৈরি করুন এবং আপনার বটের টোকেন দিন
    application = Application.builder().token(BOT_TOKEN).build()

    # বিভিন্ন কমান্ডের জন্য হ্যান্ডলার যুক্ত করুন
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))

    # টেক্সট মেসেজের জন্য হ্যান্ডলার যুক্ত করুন (কমান্ড নয়)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # বটটি চালু করুন এবং নতুন মেসেজের জন্য অপেক্ষা করতে বলুন
    print("বট চালু হয়েছে...")
    application.run_polling()

if __name__ == "__main__":
    main()
