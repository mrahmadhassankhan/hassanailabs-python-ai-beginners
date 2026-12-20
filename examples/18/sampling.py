import math
import random
from collections import Counter

words = ["cat", "dog", "car", "banana"]
logits = [2.0, 1.5, 0.5, -1.0]        # made-up model scores for the next word


def probabilities(logits, temperature):
    exps = [math.exp(x / temperature) for x in logits]
    total = sum(exps)
    return [e / total for e in exps]


random.seed(7)
for t in (0.2, 1.0, 2.0):
    picks = Counter(random.choices(words, weights=probabilities(logits, t), k=1000))
    print(f"temperature {t}: " + ", ".join(f"{w} {picks[w]}" for w in words))
