import os
import json
import sqlite3
import urllib.request
from datetime import datetime, timezone

DB_FILE = "figurine_hunter.db"
WEBHOOK = os.environ.get("DISCORD_WEBHOOK_URL", "")

KEYWORDS = {
    "Marvel": ["spiderman", "spider-man", "marvel legends", "toy biz", "daredevil", "venom"],
    "DC": ["batman", "superman", "joker", "dc direct", "green lantern"],
    "Horreur": ["neca", "pennywise", "leatherface", "jason voorhees", "freddy krueger", "ghostface"],
    "McFarlane": ["mcfarlane", "spawn"],
    "Autres": ["alien", "predator", "terminator", "tmnt", "tortues ninja", "star wars", "jurassic park", "transformers"]
}

def send_message(message):
    if not WEBHOOK:
        raise RuntimeError("Secret DISCORD_WEBHOOK_URL introuvable")

    request = urllib.request.Request(
        WEBHOOK,
        data=json.dumps({"content": message}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        print("Discord :", response.status)

def classify(title):
    title = title.lower()
    for category, words in KEYWORDS.items():
        if any(word in title for word in words):
            return category
    return None

def process_listing(title, price, url, exceptional=False):
    category = classify(title)

    if category is None:
        return

    limit = 15 if exceptional else 10
    if price > limit:
        return

    connection = sqlite3.connect(DB_FILE)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS listings (
            url TEXT PRIMARY KEY,
            title TEXT,
            price REAL,
            category TEXT,
            date TEXT
        )
    """)

    try:
        connection.execute(
            "INSERT INTO listings VALUES (?, ?, ?, ?, ?)",
            (url, title, price, category,
             datetime.now(timezone.utc).isoformat())
        )
        connection.commit()
        send_message(
            f"🕷️ **FIGURINE REPÉRÉE : {category}**\n"
            f"**{title}**\n💰 {price} € hors livraison\n{url}"
        )
    except sqlite3.IntegrityError:
        print("Annonce déjà traitée.")

    connection.close()

if __name__ == "__main__":
    send_message("🕷️ Figurine Hunter : connexion Discord réussie !")
    print("Test terminé. Source Vinted à connecter.")
