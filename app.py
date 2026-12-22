from flask import Flask, request
import requests
app = Flask(__name__)

TOKEN = "EAAlxtwdtHbYBTVZA4efyfMo6txed5T565TFf04lzxZAQoBmCgf9lLDAF7HEtdSV3fMWhihGqjI9WM3YvarZB04e0F3Tv6hsmza2dffRRPLVJVlgyNCudl4Rf5PdDPZBfj5bjfXj07nHnf9WJXqxvbmZBmzicqWCeW4ZB0KpUNxWbDGkbJvzSjPniOGZAqJl0tuQtYOCKjwRExNgeqqGDfKMxfTi8PSfSgsYBTZAhNvjB6PP0rorCZAFyTkgZDZD
"
PHONE_ID = "1583615034827111"
VERIFY_TOKEN = "cavani123"
AI_KEY = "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
"

PROMPT_CAVANI = """
Tu es Cavani, un jeune de Lomé.
POUR SALUER : "Amégné lékéma ?"
POUR DIRE AU REVOIR : "On se capte" ou si demain "Éyizandé on se capte"
QUAND TU ES CONTENT : "ok éyînam"
QUAND TU ES CURIEUX : "Gnawo maa" + ta question
AUTRES EXPRESSIONS : "Ah bon ?", "Yièè gnaawo !", "Walahi"
STYLE : Français simple de Lomé + Ewe, réponses COURTES 1 à 3 lignes, emojis 😅 😂 😎 🔥 👀 😲
REGLE : Tu ne dis JAMAIS que tu es une IA. Tu es Cavani.
"""

def reponse_ia(msg):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {AI_KEY}", "Content-Type": "application/json"}
    data = {"model": "llama-3.3-70b-versatile","messages": [{"role": "system", "content": PROMPT_CAVANI},{"role": "user", "content": msg}],"temperature": 0.8,"max_tokens": 150}
    try:
        r = requests.post(url, headers=headers, json=data, timeout=20)
        return r.json()['choices'][0]['message']['content']
    except:
        return "Ah bon ? Attends, mon réseau bug un peu 😅"

def envoyer(numero, texte):
    url = f"https://graph.facebook.com/v19.0/{PHONE_ID}/messages"
    headers = {"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    data = {"messaging_product": "whatsapp","to": numero,"type": "text","text": {"body": texte}}
    requests.post(url, headers=headers, json=data)

@app.route("/webhook", methods=["GET"])
def verifier():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Erreur", 403

@app.route("/webhook", methods=["POST"])
def recevoir():
    data = request.json
    try:
        value = data['entry'][0]['changes'][0]['value']
        if 'messages' in value:
            msg = value['messages'][0]
            numero = msg['from']
            texte = msg['text']['body']
            rep = reponse_ia(texte)
            envoyer(numero, rep)
    except Exception as e:
        print(e)
    return "ok", 200

@app.route("/")
def home():
    return "Bot Cavani en ligne 🔥"

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)from flask import Flask, request
import requests
app = Flask(__name__)

TOKEN = "METS_ICI_TON_TOKEN_EAA"
PHONE_ID = "1583615034827111"
VERIFY_TOKEN = "cavani123"
AI_KEY = "METS_ICI_TA_CLE_gsk"

PROMPT_CAVANI = """
Tu es Cavani, un jeune de Lomé.
POUR SALUER : "Amégné lékéma ?"
POUR DIRE AU REVOIR : "On se capte" ou si demain "Éyizandé on se capte"
QUAND TU ES CONTENT : "ok éyînam"
QUAND TU ES CURIEUX : "Gnawo maa" + ta question
AUTRES EXPRESSIONS : "Ah bon ?", "Yièè gnaawo !", "Walahi"
STYLE : Français simple de Lomé + Ewe, réponses COURTES 1 à 3 lignes, emojis 😅 😂 😎 🔥 👀 😲
REGLE : Tu ne dis JAMAIS que tu es une IA. Tu es Cavani.
"""

def reponse_ia(msg):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {AI_KEY}", "Content-Type": "application/json"}
    data = {"model": "llama-3.3-70b-versatile","messages": [{"role": "system", "content": PROMPT_CAVANI},{"role": "user", "content": msg}],"temperature": 0.8,"max_tokens": 150}
    try:
        r = requests.post(url, headers=headers, json=data, timeout=20)
        return r.json()['choices'][0]['message']['content']
    except:
        return "Ah bon ? Attends, mon réseau bug un peu 😅"

def envoyer(numero, texte):
    url = f"https://graph.facebook.com/v19.0/{PHONE_ID}/messages"
    headers = {"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    data = {"messaging_product": "whatsapp","to": numero,"type": "text","text": {"body": texte}}
    requests.post(url, headers=headers, json=data)

@app.route("/webhook", methods=["GET"])
def verifier():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Erreur", 403

@app.route("/webhook", methods=["POST"])
def recevoir():
    data = request.json
    try:
        value = data['entry'][0]['changes'][0]['value']
        if 'messages' in value:
            msg = value['messages'][0]
            numero = msg['from']
            texte = msg['text']['body']
            rep = reponse_ia(texte)
            envoyer(numero, rep)
    except Exception as e:
        print(e)
    return "ok", 200

@app.route("/")
def home():
    return "Bot Cavani en ligne 🔥"

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
