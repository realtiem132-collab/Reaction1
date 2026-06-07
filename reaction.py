import os

import telebot

from telebot.types import ReactionTypeEmoji

from flask import Flask

from threading import Thread



# --- বোট সেটআপ ---

BOT_TOKEN = '7952353352:AAHHhejlM14oQhA7EFdZjl5h14D35skTsW8'  # আপনার টোকেন দিন

bot = telebot.TeleBot(BOT_TOKEN)



@bot.channel_post_handler(func=lambda message: True)

def auto_reaction(message):

    try:

        bot.set_message_reaction(

            chat_id=message.chat.id,

            message_id=message.message_id,

            reaction=[ReactionTypeEmoji(emoji="❤️")],

            is_big=False

        )

    except Exception as e:

        print(f"Error: {e}")



# --- Render-এর জন্য Flask ওয়েব সার্ভার (যাতে বোট বন্ধ না হয়) ---

app = Flask('')



@app.route('/')

def home():

    return "Bot is alive!"



def run():

    # Render-এর নিজস্ব পোর্ট ডিটেক্ট করবে, না পেলে ৮০০০ এ চলবে

    port = int(os.environ.get("PORT", 8000))

    app.run(host='0.0.0.0', port=port)



# ব্যাকগ্রাউন্ডে Flask এবং বোট একসাথে চালানো

def keep_alive():

    t = Thread(target=run)

    t.start()



if __name__ == "__main__":

    keep_alive()  # ওয়েব সার্ভার চালু করা

    print("বোট লাইভ হচ্ছে...")

    bot.infinity_polling()  # বোটের পোলিং চালু করা