import json
import urllib.request

with urllib.request.urlopen("http://localhost:8765/hello?name=Ali", timeout=10) as response:
    print(response.status)
    print(json.loads(response.read())["greeting"])
