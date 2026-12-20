# Bonus 13: index a folder of notes into JSON and CSV.
import csv
import json
from pathlib import Path

index = {}
for path in sorted(Path("notes").glob("*.txt")):
    words = path.read_text(encoding="utf-8").split()
    index[path.name] = len(words)

with open("index.json", "w", encoding="utf-8") as f:
    json.dump(index, f, indent=2)

with open("index.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["file", "words"])
    writer.writeheader()
    for name, words in index.items():
        writer.writerow({"file": name, "words": words})

print(index)
