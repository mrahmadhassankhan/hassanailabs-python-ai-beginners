import time


def fake_stream(answer):
    """Yield an answer piece by piece, like a streaming AI API."""
    for word in answer.split():
        time.sleep(0.05)
        yield word + " "


pieces = []
for piece in fake_stream("Generators let a chat app show the answer while it arrives."):
    print(piece, end="", flush=True)
    pieces.append(piece)
print()
print(len(pieces), "pieces received")
