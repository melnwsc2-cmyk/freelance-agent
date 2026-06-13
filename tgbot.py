import telebot
import requests

TG_TOKEN = "8842885767:AAG6eWxaItMnsWDc5hEmj22wQE63YgZT6cI"
API_KEY = "sk-aitunnel-jUTfsxl87esfU3B60tWjwBQCx4dpm3BI"
URL = "https://api.aitunnel.ru/v1/chat/completions"

bot = telebot.TeleBot(TG_TOKEN)
user_histories = {}

def ask_claude(user_id, question):
    if user_id not in user_histories:
        user_histories[user_id] = [
            {"role": "system", "content": 'Ты Алексей, опытный фриланс-специалист с 5-летним опытом. Никогда не говори что ты AI. Отвечай как живой человек. Коротко и по делу. Без списков, без эмодзи. Отвечай на приветствие тем же стилем что использовал собеседник. Только русский язык.'}
        ]
    user_histories[user_id].append({"role": "user", "content": question})
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "claude-sonnet-4.5",
        "max_tokens": 1000,
        "messages": user_histories[user_id]
    }
    response = requests.post(URL, headers=headers, json=data)
    result = response.json()
    answer = result["choices"][0]["message"]["content"]
    user_histories[user_id].append({"role": "assistant", "content": answer})
    return answer

@bot.message_handler(func=lambda m: True)
def handle(message):
    answer = ask_claude(message.chat.id, message.text)
    bot.send_message(message.chat.id, answer)

bot.polling()