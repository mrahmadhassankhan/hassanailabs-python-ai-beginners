"""A terminal chatbot with memory. Type quit to stop, clear to forget."""
import json
from pathlib import Path

from gemini import GeminiError, generate

SYSTEM = "You are StudyBot, a friendly tutor. Keep answers short."
SAVE = Path("chat-history.json")
MAX_MESSAGES = 21          # odd, so the trimmed history starts with a user message


def load():
    return json.loads(SAVE.read_text(encoding="utf-8")) if SAVE.exists() else []


def save(history):
    SAVE.write_text(json.dumps(history, indent=2), encoding="utf-8")


history = load()
print(f"StudyBot is ready ({len(history)} saved messages). Type quit to stop.")
while True:
    text = input("You: ").strip()
    if not text:
        continue
    if text.lower() == "quit":
        break
    if text.lower() == "clear":
        history = []
        save(history)
        print("Bot: Memory cleared.")
        continue
    history.append({"role": "user", "parts": [{"text": text}]})
    try:
        answer = generate(history[-MAX_MESSAGES:], system=SYSTEM)
    except GeminiError as e:
        print("Bot: Sorry, something went wrong:", e)
        history.pop()
        continue
    history.append({"role": "model", "parts": [{"text": answer}]})
    save(history)
    print("Bot:", answer)
print("Bye! Your chat is saved in", SAVE)
