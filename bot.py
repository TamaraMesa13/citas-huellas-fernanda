import os
import requests

TOKEN = os.getenv("TELEGRAM_TOKEN")

if not TOKEN:
    raise ValueError("Falta TELEGRAM_TOKEN en GitHub Secrets")

url = f"https://api.telegram.org/bot{TOKEN}"

respuesta = requests.get(
    f"{url}/getUpdates",
    timeout=20
).json()

if not respuesta.get("ok"):
    raise RuntimeError(f"Error de Telegram: {respuesta}")

mensajes = respuesta.get("result", [])

if not mensajes:
    print("No hay mensajes pendientes. Envía PRUEBA 456 al bot y vuelve a ejecutar.")
else:
    chat_id = mensajes[-1]["message"]["chat"]["id"]

    envio = requests.post(
        f"{url}/sendMessage",
        data={
            "chat_id": chat_id,
            "text": f"Tu CHAT_ID es: {chat_id}"
        },
        timeout=20
    )

    print("Mensaje enviado a Telegram:", envio.status_code)
    envio.raise_for_status()
