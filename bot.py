import os
import requests

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

if not TOKEN or not CHAT_ID:
    raise ValueError("Falta configurar TELEGRAM_TOKEN o CHAT_ID")

respuesta = requests.post(
    f"https://api.telegram.org/bot{TOKEN}/sendMessage",
    data={
        "chat_id": CHAT_ID,
        "text": "🎉 ¡Conexión correcta! El bot de citas de huellas de Fernanda ya puede enviarte avisos."
    },
    timeout=20
)

print(respuesta.json())
respuesta.raise_for_status()
