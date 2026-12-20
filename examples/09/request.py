request = {
    "contents": [
        {"role": "user", "parts": [{"text": "What is a dictionary?"}]}
    ],
    "generationConfig": {"temperature": 0.2, "maxOutputTokens": 100},
}
print(request["contents"][0]["parts"][0]["text"])
print(request["generationConfig"]["temperature"])
vocab = set("the cat sat on the mat".split())
print(sorted(vocab), len(vocab))
