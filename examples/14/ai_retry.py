import time


class RateLimitError(Exception):
    """Raised when the AI service says: too many requests (HTTP 429)."""


calls = 0


def call_model(prompt):
    global calls
    calls += 1
    if calls < 3:                      # pretend: busy twice, then fine
        raise RateLimitError("429 Too Many Requests")
    return f"Answer to: {prompt}"


def ask_with_retry(prompt, tries=4):
    wait = 0.5
    for attempt in range(1, tries + 1):
        try:
            return call_model(prompt)
        except RateLimitError as e:
            print(f"Attempt {attempt}: {e}. Waiting {wait} s")
            time.sleep(wait)
            wait *= 2
    raise RuntimeError("The AI service is still busy. Try again later.")


print(ask_with_retry("What is an exception?"))
