
import os
import json
import sqlite3
import urllib.request
from datetime import datetime, timezone

DB_FILE = "figurine_hunter.db"
WEBHOOK = os.environ.get("DISCORD_WEBHOOK_URL", "")

KEYWORDS = {
    "Marvel": ["spiderman", " spider-man", "marvel legends", "toy biz", "daredevil", "venom"],
    "DC": ["batman", "superman", "joker", "dc direct", "dc universe", "green lantern"],
    "Horreur": ["neca", "pennywise", "leatherface", "jason voorhees", "freddy krueger", "ghostface", "art the clown"],
    "McFarlane": ["mcfarlane", "spawn"],
    "Autres": ["alien", "predator", "terminator", "tmnt", "tortues ninja", "star wars", "jurassic park", "transformers"]
}

def classify(title):
    title_lower = title.lower()
    for category, words in KEYWORDS.items():
        if any(word in title_lower for word in words):
            return category
    return None

def send_alert(title, price, url, category):
    if not WEBHOOK:
        print("Webhook Discord non configuré.")
        return

    message = {
        "content": (
            f"🕷️ **FIGURINE REPÉRÉE : {category}**\n"
            f"**{title}**\n"
            f"💰 Prix : {price} € (hors livraison)\n"
            f"🔗 {url}"
        )
    }

    request = urllib.request.Request(
        WEBHOOK,
        data=json.dumps(message).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        print("Alerte Discord envoyée :", response.status)

def process_listing(title, price, url, exceptional=False):
    category = classify(title)

    if category is None:
        print("Annonce ignorée : catégorie inconnue.")
        return

    limit = 15 if exceptional else 10

    if price > limit:
        print("Annonce trop chère.")
        return

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS listings (
            url TEXT PRIMARY KEY,
            title TEXT,
            price REAL,
            category TEXT,
            date TEXT
        )
    """)

    try:
        cursor.execute(
            "INSERT INTO listings VALUES (?, ?, ?, ?, ?)",
            (url, title, price, category,
             datetime.now(timezone.utc).isoformat())
        )
        connection.commit()
        send_alert(title, price, url, category)
    except sqlite3.IntegrityError:
        print("Annonce déjà traitée.")

    connection.close()

if __name__ == "__main__":
    print("Figurine Hunter prêt.")
    print("Source d'annonces à connecter.")
