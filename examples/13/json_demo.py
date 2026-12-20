import json

settings = {"model": "gemini-2.5-flash", "temperature": 0.2, "tags": ["ai", "python"], "debug": False}
text = json.dumps(settings)
print(text)
back = json.loads(text)
print(back["tags"][0], type(back))

with open("settings.json", "w", encoding="utf-8") as f:
    json.dump(settings, f, indent=2)
with open("settings.json", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded == settings)
