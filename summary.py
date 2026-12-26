"""Summarise the pairwise ratings in ratings.csv."""
import csv
from collections import Counter

with open("ratings.csv", encoding="utf-8-sig") as f:
    rows = [r for r in csv.DictReader(f) if r["winner (A/B/Tie)"].strip()]

if not rows:
    raise SystemExit("No ratings yet. Fill in ratings.csv first.")

wins = Counter(r["winner (A/B/Tie)"].strip().upper() for r in rows)
print(f"Prompts rated: {len(rows)}")
print(f"A wins: {wins['A']}   B wins: {wins['B']}   Ties: {wins['TIE']}")

for metric in ("accuracy", "fluency"):
    for model in "AB":
        col = f"{metric}_{model} (1-5)"
        scores = [float(r[col]) for r in rows if r[col].strip()]
        if scores:
            print(f"Average {metric}, {model}: {sum(scores) / len(scores):.2f}")
