import os
import json
import urllib.request

webhook = os.environ.get("DISCORD_WEBHOOK_URL")

if not webhook:
    raise SystemExit("Secret Discord introuvable")

message = {
    "content": "🕷️ Figurine Hunter : connexion Discord réussie !"
}

request = urllib.request.Request(
    webhook,
    data=json.dumps(message).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(request, timeout=15) as response:
    print("Discord :", response.status)
