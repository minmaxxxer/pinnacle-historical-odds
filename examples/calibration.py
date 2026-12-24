"""How often does a price come true? Pinnacle's closing probability against the result, by sport. No packages needed.

    python examples/calibration.py
"""
import csv
from collections import defaultdict
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "data" / "pinnacle_closing_odds_2024_25.csv"
groups = defaultdict(lambda: defaultdict(lambda: [0, 0.0, 0]))          # sport → tenth → [prices, sum of probabilities, came true]

with FILE.open(encoding="utf-8", newline="") as f:
    for game in csv.DictReader(f):
        sport = game["sport"] if game["sport"] in ("Soccer", "Tennis") else "US sports"
        for side in ("home", "draw", "away"):
            p = game.get(f"close_prob_{side}")
            if p:
                cell = groups[sport][min(int(float(p) * 10), 9)]
                cell[0] += 1
                cell[1] += float(p)
                cell[2] += game["result"] == side

for sport, tenths in sorted(groups.items()):
    print(f"\n{sport}\n{'closing probability':>20} {'priced':>8} {'happened':>9} {'prices':>8}")
    for i, (n, total, true) in sorted(tenths.items()):
        if n >= 100:
            print(f"{f'{i * 10}-{i * 10 + 10}%':>20} {total / n:>8.1%} {true / n:>9.1%} {n:>8,}")
