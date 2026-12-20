topic = "photosynthesis"
level = "a 12-year-old"
MAX_WORDS = 50
prompt = f"""Explain {topic} to {level}.
Use at most {MAX_WORDS} words.
End with one question to check understanding."""
print(prompt)
print(f"Prompt length: {len(prompt)} characters")
