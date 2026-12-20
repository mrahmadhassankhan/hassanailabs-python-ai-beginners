"""Ask your notes, with memory:  python assistant.py"""
from gemini import GeminiError, generate
from memory import load, message, save, trim
from retrieval import load_chunks, search

SYSTEM = ("You answer questions about the user's notes, using only the context you are given. "
          "If it does not say, answer \"I don't know\". Name the source file in brackets.")


def build_question(question, found):
    context = "\n".join(f"[{c['source']}] {c['text']}" for _, c in found)
    return f"Context:\n{context}\n\nQuestion: {question}"


def ask(question, history, chunks, model=generate):
    """Answer one question from the notes, with the recent chat as memory. Returns (answer, found)."""
    found = search(question, chunks)
    if found:
        messages = trim(history) + [message("user", build_question(question, found))]
        answer = model(messages, system=SYSTEM).strip()
    else:
        answer = "I don't know: nothing in your notes matches."
    history.append(message("user", question))
    history.append(message("model", answer))
    return answer, found


def main():
    chunks, history = load_chunks(), load()
    print(f"{len(chunks)} notes loaded, {len(history)} messages remembered. Type quit to stop.")
    while True:
        question = input("You: ").strip()
        if question == "quit":
            break
        if question == "/clear":
            history.clear()
            save(history)
            print("Memory cleared.")
            continue
        if not question:
            continue
        try:
            answer, found = ask(question, history, chunks)
        except GeminiError as error:
            print("Error:", error)
            continue
        save(history)
        print("Bot:", answer)
        if found:
            print("     sources:", ", ".join(sorted({c["source"] for _, c in found})))


if __name__ == "__main__":
    main()
