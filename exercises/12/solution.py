# Exercise 12: turn this file into a reusable module
# Run: python check.py

# 1. Import the standard library module math here, at the top of the file.
import math


# 2. chunk_count(text, size): how many chunks of size characters text needs.
#    Use math.ceil(len(text) / size).  chunk_count("abcdefghij", 4) is 3.
def chunk_count(text, size):
    return math.ceil(len(text) / size)


# 3. make_chunks(text, size): a list of the chunks, in order.
#    make_chunks("abcdefghij", 4) is ["abcd", "efgh", "ij"]   (use range with a step, and slices)
def make_chunks(text, size):
    chunks = []
    for start in range(0, len(text), size):
        chunks.append(text[start:start + size])
    return chunks


# 4. This demo line runs even when another file imports this one.
#    Move it inside  if __name__ == "__main__":  so it only runs when you run this file.
if __name__ == "__main__":
    print("Demo:", chunk_count("hello world", 4), make_chunks("hello world", 4))
