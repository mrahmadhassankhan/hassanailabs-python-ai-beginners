# Bonus 25: retrieval with simple stemming and IDF weights (no model, no key).
import math
import re
import sys
from collections import Counter
from pathlib import Path

NOTES = Path(__file__).parent.parent.parent / "examples" / "25" / "notes"
STOP = {"a", "an", "and", "are", "at", "be", "can", "do", "for", "get", "how", "i", "if", "in", "is", "it", "many",
        "my", "of", "on", "or", "the", "to", "what", "when", "where", "who", "with", "you"}


def words(text):
    found = [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]
    return [w[:-1] if len(w) > 3 and w.endswith("s") else w for w in found]


chunks = [" ".join(p.split()) for path in sorted(NOTES.glob("*.txt"))
          for p in path.read_text(encoding="utf-8").split("\n\n") if p.strip()]
counts = [Counter(words(c)) for c in chunks]
idf = {w: math.log(len(chunks) / sum(w in c for c in counts)) for c in counts for w in c}


def weigh(counter):
    return {w: n * idf.get(w, 0) for w, n in counter.items()}


def cosine(a, b):
    dot = sum(a[w] * b.get(w, 0) for w in a)
    size = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return dot / size if size else 0.0


question = " ".join(sys.argv[1:]) or "How many days of paid leave do I get?"
q = weigh(Counter(words(question)))
scored = sorted(((cosine(q, weigh(c)), text) for c, text in zip(counts, chunks)), reverse=True)
for score, text in scored[:3]:
    print(f"{score:.2f}  {text[:60]}")
