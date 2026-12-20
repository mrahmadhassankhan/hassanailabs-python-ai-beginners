"""Finding the right notes: chunks, word counts and cosine similarity (lesson 25)."""
import math
import re
from collections import Counter
from pathlib import Path

NOTES = Path("notes")
STOP = {"a", "an", "and", "are", "at", "be", "can", "do", "for", "get", "how", "i", "if", "in", "is", "it", "many",
        "my", "of", "on", "or", "the", "to", "what", "when", "where", "who", "with", "you"}


def words(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def load_chunks(folder=None):
    """Every paragraph of every .txt file in the folder, with its source file."""
    chunks = []
    for path in sorted(Path(folder or NOTES).glob("*.txt")):
        for paragraph in path.read_text(encoding="utf-8").split("\n\n"):
            if paragraph.strip():
                chunks.append({"source": path.name, "text": " ".join(paragraph.split())})
    return chunks


def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a)
    size = math.sqrt(sum(n * n for n in a.values())) * math.sqrt(sum(n * n for n in b.values()))
    return dot / size if size else 0.0


def search(question, chunks, k=3):
    """The top k chunks as (score, chunk), best first, leaving out chunks that share no word."""
    q = Counter(words(question))
    scored = [(cosine(q, Counter(words(c["text"]))), c) for c in chunks]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [(score, c) for score, c in scored[:k] if score > 0]
