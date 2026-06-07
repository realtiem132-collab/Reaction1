import telebot

from telebot.types import ReactionTypeEmoji



# --- এখানে শুধু আপনার বোট টোকেনটি বসান ---

BOT_TOKEN = '7952353352:AAHHhejlM14oQhA7EFdZjl5h14D35skTsW8'

# ----------------------------------------



bot = telebot.TeleBot(BOT_TOKEN)



print("বোটটি চালু হয়েছে... এখন যেকোনো চ্যানেলে এডমিন দিলেই ❤️ রিঅ্যাকশন দেবে।")



# চ্যানেলে নতুন কোনো পোস্ট (Channel Post) আসলে এই ফাংশনটি চলবে

@bot.channel_post_handler(func=lambda message: True)

def auto_reaction(message):

    try:

        # মেসেজে ❤️ রিঅ্যাকশন পাঠানো

        bot.set_message_reaction(

            chat_id=message.chat.id,

            message_id=message.message_id,

            reaction=[ReactionTypeEmoji(emoji="❤️")],

            is_big=False

        )

        print(f"চ্যানেল {message.chat.title}-এর মেসেজে ❤️ রিঅ্যাকশন দেওয়া হয়েছে।")

    except Exception as e:

        print(f"রিঅ্যাকশন দিতে সমস্যা হয়েছে: {e}")



# বোটটি যাতে ২৪ ঘণ্টা চালু থাকে

bot.infinity_polling()