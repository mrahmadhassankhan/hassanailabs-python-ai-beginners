"""Ask Gemini one question:  python ask.py "Your question" """
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()                      # reads the .env file into the environment
KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
BASE = os.getenv("GEMINI_BASE", "https://generativelanguage.googleapis.com")
if not KEY:
    sys.exit("Missing GEMINI_API_KEY. Copy .env.example to .env and add your key.")

question = sys.argv[1] if len(sys.argv) > 1 else "Say hello in five words."
response = requests.post(
    f"{BASE}/v1beta/models/{MODEL}:generateContent",
    headers={"x-goog-api-key": KEY},
    json={"contents": [{"role": "user", "parts": [{"text": question}]}]},
    timeout=60,
)
data = response.json()
if response.status_code != 200:
    sys.exit(f"Error {response.status_code}: {data['error']['message']}")
print(data["candidates"][0]["content"]["parts"][0]["text"])
print("Tokens used:", data["usageMetadata"]["totalTokenCount"])
