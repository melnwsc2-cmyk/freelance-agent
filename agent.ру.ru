import requests

API_KEY = "sk-aitun-.FNaZ4.6Nvf5m.a
URL = "https://api.aitunnel.ru/v1/chat/completions"

def ask_claude(question):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "claude-sonnet-4-5",
        "max_tokens": 1000,
        "messages": [
            {"role": "user", "content": question}
        ]
    }
    response = requests.post(URL, headers=headers, json=data)
    result = response.json()
    return result["choices"][0]["message"]["content"]

answer = ask_claude("Привет! Ты работаешь через AITunnel?")
print(answer)