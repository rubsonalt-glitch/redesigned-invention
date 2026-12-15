import requests
import os

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

url = "https://api.bybit.com/v5/market/tickers"

r = requests.get(
    url,
    params={"category": "linear"},
    timeout=30
)
r.raise_for_status()
dados = r.json()

if dados["retCode"] != 0:
    raise SystemExit("Erro na consulta de mercado")

moedas = dados["result"]["list"]

for moeda in moedas:
    simbolo = moeda["symbol"]

    if not simbolo.endswith("USDT"):
        continue

    if simbolo == "BTCUSDT":
        continue

    alta = float(moeda["price24hPcnt"]) * 100
    preco = moeda["lastPrice"]

    if alta >= 50:
        mensagem = (
            f"🚨 ALERTA DE PUMP\n"
            f"Moeda: {simbolo}\n"
            f"Alta em 24h: {alta:.2f}%\n"
            f"Preco: {preco} USDT\n"
            f"Fonte: Bybit Futuros"
        )

        envio = requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            json={
                "chat_id": CHAT_ID,
                "text": mensagem
            },
            timeout=30
        )

        if not envio.ok:
            raise SystemExit("Erro no Telegram")

print("Monitoramento concluido")
