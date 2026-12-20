"""A practice "model" for testing AI code with no key and no internet.
It is NOT an AI: it answers with fixed rules."""


def generate(prompt: str) -> str:
    text = prompt.lower()
    if "hello" in text:
        return "Hello! How can I help you today?"
    if text.startswith("summarise"):
        first = prompt.split(":", 1)[1].split(".")[0].strip()
        return f"Summary: {first}."
    return f"(practice answer) You asked: {prompt}"
