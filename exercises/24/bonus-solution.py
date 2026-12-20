# Bonus 24: a confusion matrix and the wrong answers, from results.csv (no key needed).
import csv
from collections import Counter
from pathlib import Path

path = Path(__file__).parent.parent.parent / "examples" / "24" / "results.csv"
with open(path, newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

labels = sorted({row["label"] for row in rows} | {row["predicted"] for row in rows})
pairs = Counter((row["label"], row["predicted"]) for row in rows)
print("right \\ predicted".ljust(18) + "".join(label[:8].rjust(9) for label in labels))
for right in labels:
    print(right.ljust(18) + "".join(str(pairs[right, guess]).rjust(9) for guess in labels))

print("\nWrong answers:")
for row in rows:
    if row["predicted"] != row["label"]:
        print(f"- {row['text']}  (right: {row['label']}, predicted: {row['predicted']})")
