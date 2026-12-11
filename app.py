import os
import requests
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")
STEAM_API_KEY = os.environ.get("STEAM_API_KEY", "").strip()
STEAM_ID = os.environ.get("STEAM_ID", "76561198181700818").strip()
APP_ID = "1903340"

@app.get("/")
def index():
    return send_from_directory("static", "index.html")

@app.get("/api/health")
def health():
    return jsonify({
        "ok": True,
        "steam_configured": bool(STEAM_API_KEY),
        "steam_id_configured": bool(STEAM_ID),
        "app_id": APP_ID
    })

@app.get("/api/steam/achievements")
def steam_achievements():
    if not STEAM_API_KEY:
        return jsonify({
            "ok": False,
            "error": "STEAM_API_KEY_MISSING",
            "message": "La clé API Steam n'est pas encore configurée sur le serveur."
        }), 503

    url = "https://api.steampowered.com/ISteamUserStats/GetPlayerAchievements/v1/"
    try:
        response = requests.get(url, params={
            "key": STEAM_API_KEY,
            "steamid": STEAM_ID,
            "appid": APP_ID,
            "l": "french"
        }, timeout=15)
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException:
        return jsonify({
            "ok": False,
            "error": "STEAM_UNAVAILABLE",
            "message": "Steam n'a pas répondu. Réessaie dans un instant."
        }), 502
    except ValueError:
        return jsonify({
            "ok": False,
            "error": "INVALID_STEAM_RESPONSE",
            "message": "La réponse reçue de Steam n'est pas exploitable."
        }), 502

    player = payload.get("playerstats", {})
    if player.get("success") is False or "achievements" not in player:
        return jsonify({
            "ok": False,
            "error": "PROFILE_NOT_ACCESSIBLE",
            "message": "Steam ne donne pas accès aux statistiques de ce jeu. Vérifie que les détails des jeux sont publics."
        }), 403

    achievements = player.get("achievements", [])
    unlocked = sum(1 for item in achievements if int(item.get("achieved", 0)) == 1)
    return jsonify({
        "ok": True,
        "game": "Clair Obscur: Expedition 33",
        "steam_id": STEAM_ID,
        "app_id": APP_ID,
        "total": len(achievements),
        "unlocked": unlocked,
        "locked": len(achievements) - unlocked,
        "achievements": achievements
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "10000")))
