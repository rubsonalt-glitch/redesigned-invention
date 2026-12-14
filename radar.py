import requests
import os

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

resposta = requests.post(
    f"https://api.telegram.org/bot{TOKEN}/sendMessage",
    json={
        "chat_id": CHAT_ID,
        "text": "Radar Crypto: Telegram conectado com sucesso!"
    },
    timeout=30
)

if resposta.ok:
    print("Telegram conectado com sucesso!")
else:
    print("Erro no Telegram:", resposta.status_code)
    raise SystemExit(1)
