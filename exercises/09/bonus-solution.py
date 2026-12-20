# Bonus 9: compare two answers with sets (Jaccard similarity).
a = "python is easy to read and great for ai"
b = "python is great for ai and data science"

words_a = set(a.split())
words_b = set(b.split())
shared = words_a & words_b
everything = words_a | words_b

print("Shared:", sorted(shared))
print("Only in a:", sorted(words_a - words_b))
print(f"Similarity: {len(shared) / len(everything) * 100:.1f}%")
