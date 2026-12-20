"""Send each classified message to a team. Unsure answers go to a person. Reads results.csv (no key needed)."""
import csv
from collections import Counter

TEAMS = {"billing": "Accounts team", "shipping": "Warehouse", "account": "Support desk", "other": "Support desk"}

with open("results.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
queues = Counter()
for row in rows:
    team = TEAMS[row["predicted"]] if float(row["confidence"]) >= 0.5 else "A person checks it"
    queues[team] += 1
for team, count in queues.most_common():
    print(f"{count:>2}  {team}")
