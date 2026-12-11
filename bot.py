import os
import requests

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def enviar_mensaje(texto):
    if not TELEGRAM_TOKEN or not CHAT_ID:
        print("Faltan las credenciales de Telegram")
        return

    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

    respuesta = requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": texto
        },
        timeout=20
    )

    print("Estado:", respuesta.status_code)
    print("Respuesta Telegram:", respuesta.text)

    respuesta.raise_for_status()
    print("Mensaje enviado correctamente")

if __name__ == "__main__":
    enviar_mensaje(
        "✅ Bot de huellas de Fernanda conectado correctamente."
    )
