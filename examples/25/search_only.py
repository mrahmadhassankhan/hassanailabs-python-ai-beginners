"""Retrieval without a model: show the top 3 chunks for a question (no key needed)."""
import sys

from rag import load_chunks, search

chunks = load_chunks()
print(f"{len(chunks)} chunks from notes/")
for score, chunk in search(" ".join(sys.argv[1:]), chunks):
    print(f"{score:.2f}  {chunk['source']:<13} {chunk['text'][:40]}...")
