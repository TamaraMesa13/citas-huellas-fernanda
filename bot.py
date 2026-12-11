import os
import requests

TOKEN = os.getenv("TELEGRAM_TOKEN")

url = f"https://api.telegram.org/bot{TOKEN}"

r = requests.get(f"{url}/getMe", timeout=20)
print("COMPROBACIÓN DEL BOT:", r.text)

if r.ok:
    r = requests.get(f"{url}/getUpdates", timeout=20)
    datos = r.json()
    print("RESPUESTA:", datos)

    for update in datos.get("result", []):
        mensaje = update.get("message", {})
        chat = mensaje.get("chat", {})
        if chat.get("id"):
            print("CHAT_ID ENCONTRADO:", chat["id"])
