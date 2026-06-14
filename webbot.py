from flask import Flask, request, jsonify, render_template_string
import requests

app = Flask(__name__)

API_KEY = "sk-aitunnel-jUTfsxl87esfU3B60tWjwBQCx4dpm3BI"
URL = "https://api.aitunnel.ru/v1/chat/completions"

history = [
    {"role": "system", "content": 'Ты Алексей, опытный фриланс-специалист с 5-летним опытом. Никогда не говори что ты AI. Отвечай как живой человек. Коротко, 2-3 предложения максимум. Никаких списков, никаких тире, никаких дефисов перед словами. Отвечйа на приветствие тем же стилем. Без эмодзи. Отвечай на приветствие тем же стилем. Только русский язык.'}
]

HTML = '''
<!DOCTYPE html>
<html>
<head><title>Алексей Фриланс</title>
<style>
body{font-family:Arial;max-width:600px;margin:50px auto;padding:20px}
#chat{height:400px;overflow-y:auto;border:1px solid #ddd;padding:15px;margin-bottom:10px}
.user{text-align:right;margin:10px 0}
.agent{text-align:left;margin:10px 0;color:#333}
input{width:80%;padding:10px}
button{padding:10px 20px;background:#0084ff;color:white;border:none;cursor:pointer}
</style></head>
<body>
<h2>Алексей — фриланс специалист</h2>
<div id="chat"></div>
<input id="msg" placeholder="Введите сообщение..." onkeypress="if(event.key=='Enter')send()">
<button onclick="send()">Отправить</button>
<script>
function send(){
  var msg=document.getElementById('msg').value;
  if(!msg)return;
  var chat=document.getElementById('chat');
  chat.innerHTML+='<div class="user">'+msg+'</div>';
  document.getElementById('msg').value='';
  fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:msg})})
  .then(r=>r.json()).then(d=>{chat.innerHTML+='<div class="agent">Алексей: '+d.reply+'</div>';chat.scrollTop=chat.scrollHeight});
}
</script>
</body></html>
'''

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    msg = request.json['message']
    history.append({"role": "user", "content": msg})
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    data = {"model": "claude-sonnet-4.5", "max_tokens": 1000, "messages": history}
    response = requests.post(URL, headers=headers, json=data)
    result = response.json()
    answer = result["choices"][0]["message"]["content"]
    history.append({"role": "assistant", "content": answer})
    return jsonify({"reply": answer})

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)