# Bonus 17: a generator that yields batches.
import itertools


def batched(items, size):
    """Yield lists of at most size items, in order."""
    for start in range(0, len(items), size):
        yield items[start:start + size]


questions = ["q1", "q2", "q3", "q4", "q5"]
print(list(batched(questions, 2)))
for number, batch in enumerate(batched(questions, 2), start=1):
    print(f"Batch {number}: {', '.join(batch)}")

print(list(itertools.batched(questions, 2)))     # the built-in version, Python 3.12 or newer
