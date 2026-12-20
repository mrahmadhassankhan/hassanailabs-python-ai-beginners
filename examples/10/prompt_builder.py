def build_prompt(question, level="a beginner", max_words=50):
    """Return a prompt that asks for a short, clear answer."""
    return (f"Explain to {level} in at most {max_words} words.\n"
            f"Question: {question}")


def word_count(text):
    """A tiny tool an AI model could ask us to run."""
    return len(text.split())


prompt = build_prompt("What is a function?", max_words=30)
print(prompt)
print("Tool result:", word_count(prompt), "words")
