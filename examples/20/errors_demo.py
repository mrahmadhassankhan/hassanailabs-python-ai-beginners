import requests

BASE = "http://localhost:8765"
try:
    response = requests.get(f"{BASE}/nothing-here", timeout=10)
    response.raise_for_status()
except requests.HTTPError as e:
    print("HTTP error:", e.response.status_code)
try:
    requests.get("http://localhost:9", timeout=2)
except requests.ConnectionError:
    print("Could not connect. Is the server running?")
