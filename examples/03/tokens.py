text = "Python is the most popular language for building AI tools."
chars = len(text)
tokens = chars / 4                 # rule of thumb: about 4 characters per token
print(f"{chars} characters, about {round(tokens)} tokens")

CONTEXT_WINDOW = 1_048_576         # input tokens Gemini 2.5 Flash can read at once
book = 120_000                     # tokens in a long book
print(f"The book uses {book / CONTEXT_WINDOW * 100:.1f}% of the window")
