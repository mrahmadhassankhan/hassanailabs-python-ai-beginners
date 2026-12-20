# Bonus 18: a command-line token report.
# Test file idea: put a few sentences in notes.txt, then run:
#   python bonus-solution.py notes.txt --top 3
import argparse
import math
import time
from collections import Counter
from pathlib import Path

parser = argparse.ArgumentParser(description="Estimate the tokens in a text file.")
parser.add_argument("file")
parser.add_argument("--top", type=int, default=5)
parser.add_argument("--chars-per-token", type=float, default=4)
args = parser.parse_args()

start = time.perf_counter()
text = Path(args.file).read_text(encoding="utf-8")
tokens = math.ceil(len(text) / args.chars_per_token)
top = Counter(text.lower().split()).most_common(args.top)

print(f"{args.file}: {len(text)} characters, about {tokens} tokens")
print("Top words: " + ", ".join(f"{word} ({count})" for word, count in top))
print(f"Took {time.perf_counter() - start:.4f} s")
