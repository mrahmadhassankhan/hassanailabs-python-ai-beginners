"""Embeddings, the next step: turn text into numbers that capture meaning (needs your real key in .env)."""
import os

import requests
from dotenv import load_dotenv

load_dotenv()
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent"
body = {"content": {"parts": [{"text": "How much holiday time do I have?"}]}}
response = requests.post(url, headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY", "")}, json=body, timeout=60)
if response.status_code != 200:
    raise SystemExit(f"Error {response.status_code}: {response.json()['error']['message']}")
values = response.json()["embedding"]["values"]
print(f"{len(values)} numbers, starting {values[:3]}")
