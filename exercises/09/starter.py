# Exercise 9: a word counter and a vocabulary, like a tokenizer builds
# Run: python check.py

text = "ai helps people and people build ai tools for people"
words = text.split()

# 1. counts: a dictionary from each word to how many times it appears
counts = {}

# 2. vocab: a set of the unique words
vocab = set()

# 3. most_common: the word with the highest count (loop over counts.items())
most_common = ""

# 4. ids: give each word a number, in alphabetical order: the first word of
#    sorted(vocab) gets 0, the next gets 1, and so on. Example: {"ai": 0, "and": 1, ...}
ids = {}
