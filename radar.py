import requests
import os

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

url = "https://fapi.binance.com/fapi/v1/ticker/24hr"

resposta = requests.get(url, timeout=30)
resposta.raise_for_status()
moedas = resposta.json()

for moeda in moedas:
    simbolo = moeda["symbol"]

    if not simbolo.endswith("USDT") or simbolo == "BTCUSDT":
        continue

    alta = float(moeda["priceChangePercent"])

    if alta >= 50:
        mensagem = (
            f"🚨 ALERTA DE PUMP\n"
            f"Moeda: {simbolo}\n"
            f"Alta em 24h: {alta:.2f}%\n"
            f"Preço: {moeda['lastPrice']} USDT"
        )

        envio = requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            json={"chat_id": CHAT_ID, "text": mensagem},
            timeout=30
        )
        envio.raise_for_status()
