import os
from telethon import TelegramClient, events

# --- আপনার তথ্য এখানে দিন ---
# my.telegram.org থেকে পাওয়া আপনার API ID ও HASH
API_ID = 24535979
API_HASH = '386a09b0c0a3a2bcac7f4267eaa1f9e4'

# @BotFather থেকে পাওয়া আপনার বট টোকেন
# নিচের লাইনে "YOUR_BOT_TOKEN_HERE" এর জায়গায় আপনার আসল টোকেনটি বসান
BOT_TOKEN = "7502224247:AAH0z5yG4oiO56u33FjkNZyDh16XQGwfJ00" 
# -----------------------------

# Telethon ক্লায়েন্ট তৈরি করা
# 'bot' একটি session ফাইল তৈরি করবে যা লগইন তথ্য মনে রাখে
bot = TelegramClient('bot', API_ID, API_HASH)

# '/start' কমান্ডের জন্য হ্যান্ডলার
@bot.on(events.NewMessage(pattern='/start'))
async def start(event):
    """/start কমান্ডের উত্তর দেয়।"""
    sender = await event.get_sender()
    sender_name = sender.first_name
    reply_message = f"হ্যালো {sender_name}! 👋\n\nআমি একটি ডেমো বট। আমি সফলভাবে কাজ করছি।\nযেকোনো মেসেজ পাঠান, আমি সেটাই রিপিট করব।"
    await event.respond(reply_message)

# অন্য সব মেসেজের জন্য হ্যান্ডলার (Echo)
@bot.on(events.NewMessage)
async def echo_all(event):
    """অন্য সব মেসেজ রিপিট করে।"""
    # '/start' কমান্ড হলে এই ফাংশন কাজ করবে না
    if event.text.startswith('/'):
        return
        
    # ব্যবহারকারীর পাঠানো মেসেজটিই আবার পাঠিয়ে দেওয়া
    await event.respond(event.text)

# বট চালু করার মূল ফাংশন
async def main():
    """বটটি লগইন করে এবং চালু রাখে।"""
    # বট টোকেন ব্যবহার করে লগইন করা
    await bot.start(bot_token=BOT_TOKEN)
    print("বট সফলভাবে চালু হয়েছে এবং মেসেজের জন্য অপেক্ষা করছে...")
    # বটটি বন্ধ না হওয়া পর্যন্ত চালু রাখা
    await bot.run_until_disconnected()

# প্রোগ্রাম শুরু হলে main() ফাংশনটি চালানো
if __name__ == '__main__':
    main()
