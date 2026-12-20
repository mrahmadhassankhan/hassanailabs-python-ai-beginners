# Exercise 15: find and fix three bugs
# Each function below has ONE bug. The code runs, but the results are wrong.
# Find each bug with print(), breakpoint() or the VS Code debugger, then fix it. Run: python check.py


def build_prompt(history, question):
    """Return every message as a 'role: text' line, then 'user: <question>', joined with new lines."""
    lines = []
    for role, text in history:
        lines.append(f"{role}: {text}")
    lines.append("user: " + question)
    return "\n".join(lines[1:])


def total_tokens(counts):
    """Return the sum of the token counts in the list counts."""
    total = 0
    for count in counts:
        total = count
    return total


def last_messages(history, n):
    """Return a list of the last n messages of history."""
    return history[-n:-1]


if __name__ == "__main__":
    history = [("user", "Hi"), ("model", "Hello!")]
    print(build_prompt(history, "What is a bug?"))
    print(total_tokens([10, 20, 30]))
    print(last_messages(history, 2))
