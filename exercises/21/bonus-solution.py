# Bonus 21: compare low and high temperature. Needs GEMINI_API_KEY in a .env file.
# Copy examples/21/gemini.py next to this file (or run it from examples/21).
from gemini import generate

QUESTION = "Suggest a name for a coffee shop. Answer with the name only."

for temperature in (0, 1.5):
    print(f"temperature {temperature}:")
    for _ in range(3):
        print("  ", generate(QUESTION, temperature=temperature).strip())
