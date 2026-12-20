from gemini import generate

answer = generate(
    "What is a Python dictionary?",
    system="You are a patient tutor for beginners. Answer in two short sentences.",
    temperature=0.2,
)
print(answer)
