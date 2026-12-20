# Exercise 27 (capstone): the heart of "ask your notes"
# found is a list of (score, chunk) pairs; a chunk is {"source": "file.txt", "text": "..."}.
# A message is {"role": "user" or "model", "parts": [{"text": "..."}]}.
# search, message and trim are given and correct. Replace each "raise NotImplementedError". Run: python check.py
import math
import re
from collections import Counter


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def search(question, chunks, k=3):
    """The top k chunks as (score, chunk), best first, leaving out chunks that share no word (lesson 25)."""
    q = Counter(words(question))
    scored = []
    for chunk in chunks:
        c = Counter(words(chunk["text"]))
        size = math.sqrt(sum(n * n for n in q.values())) * math.sqrt(sum(n * n for n in c.values()))
        scored.append((sum(q[w] * c[w] for w in q) / size if size else 0.0, chunk))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [(score, chunk) for score, chunk in scored[:k] if score > 0]


def message(role, text):
    return {"role": role, "parts": [{"text": text}]}


def trim(history, max_messages=10):
    recent = history[-max_messages:]
    return recent[1:] if recent and recent[0]["role"] == "model" else recent


def build_question(question, found):
    """Return "Context:\n" + one line "[source] text" per found chunk, joined with "\n",
    then "\n\nQuestion: " + question."""
    context = "\n".join(f"[{c['source']}] {c['text']}" for _, c in found)
    return f"Context:\n{context}\n\nQuestion: {question}"


def sources(found):
    """Return the source files of the found chunks, each name once, sorted, joined with ", ".
    For example "holidays.txt, laptop.txt". No chunks: return ""."""
    return ", ".join(sorted({c["source"] for _, c in found}))


def ask(question, history, chunks, model_fn):
    """Answer one question. Steps:
    1. found = search(question, chunks)
    2. If found: answer = model_fn(trim(history) + [message("user", build_question(question, found))]).strip()
       If nothing is found: answer = "I don't know." and do NOT call model_fn.
    3. Add message("user", question) and message("model", answer) to history (the plain question, no context).
    4. Return answer."""
    found = search(question, chunks)
    if found:
        answer = model_fn(trim(history) + [message("user", build_question(question, found))]).strip()
    else:
        answer = "I don't know."
    history.append(message("user", question))
    history.append(message("model", answer))
    return answer
