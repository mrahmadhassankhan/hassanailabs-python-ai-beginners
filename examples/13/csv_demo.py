import csv

rows = [["question", "label"], ["Where is my order?", "shipping"], ["Refund please", "billing"]]
with open("questions.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

with open("questions.csv", newline="", encoding="utf-8") as f:
    for row in csv.reader(f):
        print(row)

with open("questions.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["label"], "<-", row["question"])
