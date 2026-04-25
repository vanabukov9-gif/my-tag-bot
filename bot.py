import telebot
import os
import time

# Вставь свой токен внутри кавычек
TOKEN = "8658432313:AAGHR6Z96v_d_OfF7l2F5KRKyEjjO3ogk-U"
bot = telebot.TeleBot(TOKEN)
DATA_FILE = "users.txt"

def load_users():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return set(line.strip() for line in f)
    return set()

def save_user(user_id):
    users = load_users()
    if str(user_id) not in users:
        with open(DATA_FILE, "a") as f:
            f.write(f"{user_id}\n")

@bot.message_handler(func=lambda message: True)
def main_handler(message):
    # Бот просто молча запоминает ID автора сообщения
    save_user(message.from_user.id)
    
    # Сработает только на эти две команды
    if message.text in ["@all", "@everyone"]:
        users = load_users()
        if not users:
            return # Если никого нет, бот просто промолчит
            
        mentions = ""
        for user_id in users:
            # Скрытое упоминание через невидимый символ
            mentions += f"[\u200b](tg://user?id={user_id})"
        
        # Лаконичный ответ
        bot.send_message(message.chat.id, f"📢 **Внимание!** {mentions}", parse_mode="Markdown")

# Защита от вылетов (переподключение при ошибках сети)
while True:
    try:
        bot.polling(none_stop=True, interval=0, timeout=20)
    except Exception:
        time.sleep(5)