import requests

BASE = "http://localhost:8765"
body = {"contents": [{"role": "user", "parts": [{"text": "Hello there"}]}]}
response = requests.post(
    f"{BASE}/v1beta/models/practice:generateContent",
    json=body,
    headers={"x-goog-api-key": "practice-key"},
    timeout=30,
)
response.raise_for_status()
answer = response.json()
print(answer["candidates"][0]["content"]["parts"][0]["text"])
print(answer["usageMetadata"])
