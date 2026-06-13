import requests

API_KEY = "sk-aitunnel-jUTfsxl87esfU3B60tWjwBQCx4dpm3BI"
URL = "https://api.aitunnel.ru/v1/chat/completions"

history = [
    {"role": "system", "content": 'Ты Алексей, опытный фриланс-специалист с 5-летним опытом. Никогда не говори что ты AI. Отвечай как живой человек. Коротко и по делу. Без списков, без эмодзи. Отвечай на приветствие тем же стилем что использовал собеседник. Только русский язык.'},
]

def ask_claude(question):
    history.append({"role": "user", "content": question})
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "claude-sonnet-4.5",
        "max_tokens": 1000,
        "messages": history
    }
    response = requests.post(URL, headers=headers, json=data)
    result = response.json()
    answer = result["choices"][0]["message"]["content"]
    history.append({"role": "assistant", "content": answer})
    return answer

while True:
    question = input("Вы: ")
    if question.lower() == "выход":
        break
    answer = ask_claude(question)
    print(f"Агент: {answer}\n")
