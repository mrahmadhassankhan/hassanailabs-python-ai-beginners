# Bonus 11: recursion over a conversation tree.
thread = {"text": "What is Python?", "replies": [
    {"text": "A language.", "replies": [
        {"text": "Which kind?", "replies": []},
    ]},
    {"text": "It is used for AI.", "replies": []},
]}


def count_messages(message: dict) -> int:
    """This message plus every message in its replies."""
    total = 1
    for reply in message["replies"]:      # base case: no replies, so the loop does nothing
        total += count_messages(reply)
    return total


def deepest(message: dict) -> int:
    """How many levels deep the tree goes."""
    if not message["replies"]:            # base case: a message with no replies is 1 level
        return 1
    best = 0
    for reply in message["replies"]:
        best = max(best, deepest(reply))
    return 1 + best


print(count_messages(thread))
print(deepest(thread))
