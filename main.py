import pyautogui
import time
import os
import telebot

TOKEN = "8438338668:AAHImT8MShlA3ng2oC_vq5pmCqWvx8y8TwY"
OWNER_ID = 6721632831
CLEAR_LIMIT = 50
SCREENSHOT_PATH = "image.png"
bot = telebot.TeleBot(TOKEN, parse_mode=None)


@bot.message_handler(commands=['start'])
def start(message):
    if message.from_user.id != OWNER_ID:
        return  # Ignore for non-owners
    bot.reply_to("Hello, Shahriyor!Use /help for more.")

@bot.message_handler(commands=['help'])
def help_command(message):
    if message.from_user.id != OWNER_ID:
        return
    bot.reply_to(message, "Commands: /start (greeting), /help (this). Add more as needed.")

@bot.message_handler(commands=['clear'])
def clear_chat(message):
    if message.from_user.id != OWNER_ID:
        return
    chat_id = message.chat.id
    start_id = message.message_id

    deleted = 0
    for msg_id in range(start_id, start_id - CLEAR_LIMIT, -1):
        try:
            bot.delete_message(chat_id, msg_id)
            deleted += 1
        except:
            pass  # message too old / no permission / already deleted
    
    bot.reply_to(message, f"Cleared {deleted} messages.")

@bot.message_handler(commands=['screen'])
def handle_screen(message):
    if message.from_user.id != OWNER_ID:
        return

    screenshot = pyautogui.screenshot()
    screenshot.save(SCREENSHOT_PATH)

    with open(SCREENSHOT_PATH, 'rb') as photo:
        bot.send_photo(OWNER_ID, photo)

    os.remove(SCREENSHOT_PATH)


# Fallback for all other messages
@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    if message.from_user.id == OWNER_ID:
        # Owner: Respond with something useful (expand here for real logic)
        bot.reply_to( f"Master said: {message.text}")
    else:
        # Non-owner: Echo
        bot.reply_to(message.text)


while True:
    try:
        bot.polling(skip_pending=True, interval=0, timeout=20)
    except Exception:
        time.sleep(5)
