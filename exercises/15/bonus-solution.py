# Bonus 15: log what the prompt builder does.
import logging

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")   # try logging.INFO too


def build_prompt(history, question):
    lines = []
    for role, text in history:
        lines.append(f"{role}: {text}")
    lines.append("user: " + question)
    prompt = "\n".join(lines)
    logging.info("prompt has %d lines and %d characters", len(lines), len(prompt))
    logging.debug("prompt:\n%s", prompt)
    return prompt


build_prompt([("user", "Hi"), ("model", "Hello!")], "What is logging?")
