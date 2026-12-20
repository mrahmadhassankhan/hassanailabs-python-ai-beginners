# Bonus 20: retry with waiting when the server says 429 (too many requests).
# Start the practice server first:  python examples/practice/practice_gemini.py
import time

import requests


def ask_with_retry(base, question, key, tries=4):
    wait = 0.5
    for attempt in range(tries):
        response = requests.post(
            f"{base}/v1beta/models/practice:generateContent",
            json={"contents": [{"role": "user", "parts": [{"text": question}]}]},
            headers={"x-goog-api-key": key},
            timeout=30,
        )
        if response.status_code == 429:
            print(f"Busy, waiting {wait} s")
            time.sleep(wait)
            wait *= 2
            continue
        response.raise_for_status()
        return response.json()["candidates"][0]["content"]["parts"][0]["text"]
    raise RuntimeError("still busy")


if __name__ == "__main__":
    print(ask_with_retry("http://localhost:8765", "Hello [practice:busy-2]", "practice-key"))
