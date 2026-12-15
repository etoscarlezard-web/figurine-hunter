
import os
import json
import urllib.request
import urllib.error

WEBHOOK = os.environ.get("DISCORD_WEBHOOK_URL")

MAX_PRICE = 10
EXCEPTIONAL_PRICE = 15

KEYWORDS = [
    "marvel", "dc", "neca", "mcfarlane", "spawn",
    "star wars", "alien", "predator", "tmnt",
    "tortues ninja", "figurine", "action figure",
    "horror", "horreur"
]

def send_message(message):
    if not WEBHOOK:
        print("Erreur : webhook Discord absent.")
        return

    data = json.dumps({"content": message}).encode("utf-8")
    request = urllib.request.Request(
    WEBHOOK,
    data=data,
    headers={
        "Content-Type": "application/json",
        "User-Agent": "FigurineHunter/1.0"
    },
    method="POST"
)

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            print("Discord :", response.status)
    except urllib.error.HTTPError as error:
        print("Erreur Discord :", error.code, error.reason)
    except Exception as error:
        print("Erreur :", error)

def is_relevant(title, price):
    title = title.lower()
    return (
        any(word in title for word in KEYWORDS)
        and price <= MAX_PRICE
    )

if __name__ == "__main__":
    send_message(
        "🕷️ **Figurine Hunter redémarre !**\n"
        "Connexion Discord testée. Prix cible : 10 €, "
        "jusqu'à 15 € pour les bonnes affaires."
    )
    print("Test terminé.")
