"""A tiny bot that calls the real model through gemini.generate."""
from gemini import generate


def reply(question):
    if not question.strip():
        return "Please type a question."
    return generate(question, system="Answer in one short sentence.").strip()
