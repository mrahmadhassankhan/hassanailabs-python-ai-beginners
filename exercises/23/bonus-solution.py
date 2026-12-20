# Bonus 23: an extractive summary (no AI, no key): keep the sentences with the most common words.
from collections import Counter
from pathlib import Path

text = Path(__file__).parent.parent.parent / "examples" / "23" / "article.txt"
text = text.read_text(encoding="utf-8").replace("\n", " ")
sentences = [s.strip() for s in text.split(". ") if s.strip()]


def words(sentence):
    return [w.strip(".,!?").lower() for w in sentence.split() if len(w.strip(".,!?")) > 3]


counts = Counter(w for s in sentences for w in words(s))
scores = {i: sum(counts[w] for w in words(s)) for i, s in enumerate(sentences)}
best = sorted(sorted(scores, key=scores.get, reverse=True)[:3])
for i in best:
    print("-", sentences[i].rstrip(".") + ".")
