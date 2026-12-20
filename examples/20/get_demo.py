import requests

BASE = "http://localhost:8765"
response = requests.get(f"{BASE}/hello", params={"name": "Sara"}, timeout=10)
print(response.status_code, response.url)
print(response.headers["Content-Type"])
data = response.json()
print(data["greeting"])
missing = requests.get(f"{BASE}/nothing-here", timeout=10)
print(missing.status_code, missing.json()["error"]["message"])
