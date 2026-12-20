"""Ask questions about your own notes:  python rag.py "How many days of leave do I get?" """
import math
import re
import sys
from collections import Counter
from pathlib import Path

from gemini import generate

NOTES = Path("notes")
STOP = {"a", "an", "and", "are", "at", "be", "can", "do", "for", "get", "how", "i", "if", "in", "is", "it", "many",
        "my", "of", "on", "or", "the", "to", "what", "when", "where", "who", "with", "you"}


def words(text):
    """The useful words of a text, in lower case."""
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def load_chunks():
    """Every paragraph of every .txt file in notes/, with the file it came from."""
    chunks = []
    for path in sorted(NOTES.glob("*.txt")):
        for paragraph in path.read_text(encoding="utf-8").split("\n\n"):
            if paragraph.strip():
                chunks.append({"source": path.name, "text": " ".join(paragraph.split())})
    return chunks


def cosine(a, b):
    """Cosine similarity of two word counts: 1.0 = the same words, 0.0 = no word in common."""
    dot = sum(a[w] * b[w] for w in a)
    size = math.sqrt(sum(n * n for n in a.values())) * math.sqrt(sum(n * n for n in b.values()))
    return dot / size if size else 0.0


def search(question, chunks, k=3):
    """The top k chunks for the question, best first, as (score, chunk). Chunks that share no word are left out."""
    q = Counter(words(question))
    scored = [(cosine(q, Counter(words(c["text"]))), c) for c in chunks]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [(score, c) for score, c in scored[:k] if score > 0]


def answer(question, chunks):
    found = search(question, chunks)
    if not found:
        return "I don't know: nothing in your notes matches.", found
    context = "\n".join(f"[{c['source']}] {c['text']}" for _, c in found)
    prompt = ("Answer the question using only the context below. If the context does not say, answer "
              "\"I don't know\". Name the source file in brackets.\n\n"
              f"Context:\n{context}\n\nQuestion: {question}")
    return generate(prompt, temperature=0), found


def main():
    chunks = load_chunks()
    question = " ".join(sys.argv[1:]) or input("Question: ")
    reply, found = answer(question, chunks)
    for score, c in found:
        print(f"  {score:.2f}  {c['source']}: {c['text'][:44]}...")
    print(reply)


if __name__ == "__main__":
    main()
