import json
import os
import urllib.request

URL = "https://www.galottery.com/en-us/games/scratchers/prizes-remaining.html"
OUT_PATH = "games.json"

def fetch_games():
    req = urllib.request.Request(
        URL,
        headers={"User-Agent": "Mozilla/5.0 (compatible; TheScratchLab/1.0)"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        html = resp.read().decode("utf-8", errors="ignore")

    # TODO: Plug in exact HTML/JSON parsing once we inspect a live row snippet
    return []

def main():
    games = fetch_games()
    if games:
        with open(OUT_PATH, "w", encoding="utf-8") as f:
            json.dump(games, f, indent=2)
        print(f"Updated {OUT_PATH} with {len(games)} games.")
    elif not os.path.exists(OUT_PATH):
        # Create an empty valid JSON array on first run so fetch('./games.json') never 404s
        with open(OUT_PATH, "w", encoding="utf-8") as f:
            f.write("[]\n")
        print(f"Initialized empty {OUT_PATH}.")

if __name__ == "__main__":
    main()