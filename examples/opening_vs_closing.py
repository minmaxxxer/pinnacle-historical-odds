"""What does the market learn before the start? Brier score of the opening and the closing price (lower is better), by league.

    python examples/opening_vs_closing.py
"""
import csv
from collections import defaultdict
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "data" / "pinnacle_closing_odds_2024_25.csv"


def fair(game, when):
    """Probabilities without the margin: each price's share of the sum of 1/odds."""
    inverse = {side: 1 / float(game[f"{when}_{side}"]) for side in ("home", "draw", "away") if game[f"{when}_{side}"]}
    total = sum(inverse.values())
    return {side: x / total for side, x in inverse.items()}


score = defaultdict(lambda: [0, 0.0, 0.0])
with FILE.open(encoding="utf-8", newline="") as f:
    for game in csv.DictReader(f):
        row = score[game["sport"]]
        row[0] += 1
        for i, when in enumerate(("open", "close"), 1):
            row[i] += sum((p - (game["result"] == side)) ** 2 for side, p in fair(game, when).items())

print(f"{'':20} {'games':>7} {'opening':>9} {'closing':>9}")
for sport, (n, opening, closing) in sorted(score.items()):
    print(f"{sport:20} {n:>7,} {opening / n:>9.4f} {closing / n:>9.4f}")
