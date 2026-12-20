import os
import textwrap

print(os.environ.get("HOME"))
print(os.getenv("GEMINI_API_KEY", "no key set"))
long = "Large language models read text as tokens. " * 3
print(textwrap.fill(long, width=40))
print(textwrap.shorten(long, width=50, placeholder="..."))
