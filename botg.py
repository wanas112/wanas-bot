import telebot

TOKEN = "8309215741:AAFbCHFTj-2ZXVWnRoSE3XrrAYX1PHD1mzM"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def wanosah_bot(message):
    text = message.text.lower()

    if "يابوت" in text:
        bot.reply_to(message, "هلا! أنا بوت ونوسه 🤖✨")
    elif "وش عندك" in text:
        bot.reply_to(message, "عندي اللي تبي 😎☕️، أمر بس وش خاطرك؟")
    elif "وش تقدر تسوي" in text:
        bot.reply_to(message, "أسوي لك كل شي وزود 😂💪🏻💅🏻")
    elif "احبك" in text:
        bot.reply_to(message, "ههههه استحي 😳❤️ بس وناسه إنك قلتها 🤭")
    elif "ونوسه" in text:
        bot.reply_to(message, "هاه؟ من قال اسمي؟ 😏🌸")
    else:
        # يسكت لو ما كانت الكلمة ضمن اللي حددناها
        pass

bot.polling()
