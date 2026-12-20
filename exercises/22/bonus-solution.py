# Bonus 22: a chat loop with /tokens, /undo and /history. Runs with no key (practice reply).


def practice_reply(history):
    return f"(practice) I can see {len(history)} messages."


def add(history, role, text):
    history.append({"role": role, "parts": [{"text": text}]})


history = []
print("Type a message, /tokens, /undo, /history or quit.")
while True:
    text = input("You: ").strip()
    if text == "quit":
        break
    if text == "/tokens":
        chars = sum(len(m["parts"][0]["text"]) for m in history)
        print(f"About {chars // 4} tokens in {len(history)} messages.")
    elif text == "/undo":
        del history[-2:]
        print("Removed the last question and answer.")
    elif text == "/history":
        for m in history:
            print(("You" if m["role"] == "user" else "Bot") + ":", m["parts"][0]["text"])
    elif text:
        add(history, "user", text)
        answer = practice_reply(history)
        add(history, "model", answer)
        print("Bot:", answer)
