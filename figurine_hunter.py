
import os
import json
import urllib.request
import urllib.error

WEBHOOK = os.environ.get("DISCORD_WEBHOOK_URL")

MAX_PRICE = 10
EXCEPTIONAL_PRICE = 15

KEYWORDS = [
    "marvel", "spider-man", "spiderman", "deadpool",
    "wolverine", "iron man", "hulk", "thor",
    "batman", "superman", "joker", "dc comics",
    "neca", "mcfarlane", "spawn", "star wars",
    "alien", "predator", "tmnt", "tortues ninja",
    "horror", "figurine", "action figure"
]

def send_message(message):
    if not WEBHOOK:
        print("Webhook Discord absent.")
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
    except Exception as error:
        print("Erreur Discord :", error)

def is_relevant(title, price):
    title = title.lower()
    return (
        any(word in title for word in KEYWORDS)
        and 0 < price <= EXCEPTIONAL_PRICE
    )

def format_alert(title, price, url):
    if price <= MAX_PRICE:
        category = "🔥 BON PLAN"
    else:
        category = "⭐ BONNE AFFAIRE"

    return (
        f"{category}\n"
        f"**{title}**\n"
        f"💰 Prix : {price:.2f} € (hors livraison)\n"
        f"🔗 {url}"
    )

if __name__ == "__main__":
    print("🕷️ Figurine Hunter prêt.")
    print("Filtres configurés : 10 € normal, 15 € exceptionnel.")
    print("Source d'annonces Vinted à connecter.")
