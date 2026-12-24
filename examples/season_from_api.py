"""Any season from 2007 to January 2026 as one CSV file (needs a RapidAPI key; past seasons are on the paid plans).

    RAPIDAPI_KEY=... python examples/season_from_api.py NBA 2024-2025
"""
import os
import sys
import urllib.parse
import urllib.request

HOST = "sports-betting-odds-arbitrage-api.p.rapidapi.com"
league, season = sys.argv[1:3]
offset, out = 0, f"pinnacle_{league.lower()}_{season}.csv"

with open(out, "wb") as f:
    while offset is not None:
        query = urllib.parse.urlencode({"league": league, "season": season, "bookmaker": "Pinnacle", "format": "csv", "limit": 100,
                                        "offset": offset, "header": str(offset == 0).lower()})
        request = urllib.request.Request(f"https://{HOST}/v1/closing-lines?{query}",
                                         headers={"X-RapidAPI-Key": os.environ["RAPIDAPI_KEY"], "X-RapidAPI-Host": HOST})
        with urllib.request.urlopen(request, timeout=60) as reply:
            f.write(reply.read())
            following = reply.headers.get("X-Next-Offset")
        offset = int(following) if following else None
print("saved", out)
