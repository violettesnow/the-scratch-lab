import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
raw_path = root / "data/galottery/2026-12-31-games.json"
out_path = root / "data/galottery/active-prize-tiers.csv"

payload = json.loads(raw_path.read_text(encoding="utf-8-sig"))
games = [g for g in payload.get("games", []) if g.get("validationStatus") == "ACTIVE"]

rows = []
for g in games:
    price_dollars = (g.get("ticketPrice") or 0) / 100
    for t in g.get("prizeTiers") or []:
        winning = t.get("winningTickets") or 0
        paid = t.get("paidTickets") or 0
        rows.append({
            "gameId": g.get("gameId", ""),
            "gameName": g.get("gameName", ""),
            "priceDollars": price_dollars,
            "totalTickets": g.get("totalTicket", ""),
            "overallOdds": g.get("overallOdds", ""),
            "tierNumber": t.get("tierNumber", ""),
            "prizeDescription": t.get("prizeDescription", ""),
            "prizeAmount": t.get("prizeAmount", ""),
            "winningTickets": winning,
            "paidTickets": paid,
            "remainingTickets": winning - paid,
        })

out_path.parent.mkdir(parents=True, exist_ok=True)
with out_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else [])
    if rows:
        writer.writeheader()
        writer.writerows(rows)

print(f"Wrote {len(rows)} rows across {len(games)} ACTIVE games to {out_path}")
