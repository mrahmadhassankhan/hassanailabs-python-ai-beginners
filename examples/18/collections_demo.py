import itertools
from collections import Counter, defaultdict, deque

words = "the cat and the hat and the bat".split()
print(Counter(words).most_common(2))
by_letter = defaultdict(list)
for w in words:
    by_letter[w[0]].append(w)
print(dict(by_letter))
recent = deque(maxlen=3)
for message in ["m1", "m2", "m3", "m4"]:
    recent.append(message)
print(list(recent))
print(list(itertools.islice(itertools.count(10, 5), 4)), list(itertools.chain([1, 2], [3])))
