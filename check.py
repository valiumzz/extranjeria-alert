import requests
import os

URL = "https://icp.administracionelectronica.gob.es/icpplus/index.html"

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

response = requests.get(URL, timeout=30)
text = response.text

NO_SLOTS_TEXT = "En este momento no hay citas disponibles"

if NO_SLOTS_TEXT not in text:
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": "Possible appointment slot detected!"
        }
    )

print("Check completed")
