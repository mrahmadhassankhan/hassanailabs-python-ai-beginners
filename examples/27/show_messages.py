"""Print exactly what the assistant sends for a second question (a fake model, no key)."""
import assistant
from retrieval import load_chunks


def show(messages, system=None):
    for m in messages:
        text = m["parts"][0]["text"].replace("\n", " / ")
        print(f"{m['role']:>5}: {text if len(text) < 60 else text[:30] + ' ... ' + text[-35:]}")
    return "(answer)"


chunks, history = load_chunks(), []
assistant.ask("How many days of paid leave do I get?", history, chunks, model=lambda m, system=None: "24 days.")
assistant.ask("What if my laptop breaks?", history, chunks, model=show)
