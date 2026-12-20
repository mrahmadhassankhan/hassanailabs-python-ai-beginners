"""A small Gemini client for this course: generate(prompt) returns the model's text.

Settings come from .env: GEMINI_API_KEY, GEMINI_MODEL, and GEMINI_BASE (set it to http://localhost:8765 to use
the practice server instead of Google).
"""
import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()


class GeminiError(Exception):
    """The API answered with an error."""


def generate(contents, system=None, temperature=None, json_output=False, tries=3):
    """contents is a prompt (text) or a list of messages. Returns the answer text."""
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise GeminiError("Missing GEMINI_API_KEY. Copy .env.example to .env and add your key.")
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    base = os.getenv("GEMINI_BASE", "https://generativelanguage.googleapis.com")
    if isinstance(contents, str):
        contents = [{"role": "user", "parts": [{"text": contents}]}]
    body = {"contents": contents}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    config = {}
    if temperature is not None:
        config["temperature"] = temperature
    if json_output:
        config["responseMimeType"] = "application/json"
    if config:
        body["generationConfig"] = config

    wait = 1
    for attempt in range(tries):
        response = requests.post(f"{base}/v1beta/models/{model}:generateContent",
                                 headers={"x-goog-api-key": key}, json=body, timeout=60)
        if response.status_code == 429 and attempt < tries - 1:
            time.sleep(wait)          # rate limited: wait, then try again
            wait *= 2
            continue
        data = response.json()
        if response.status_code != 200:
            raise GeminiError(f"{response.status_code}: {data.get('error', {}).get('message', response.text)}")
        return data["candidates"][0]["content"]["parts"][0]["text"]
