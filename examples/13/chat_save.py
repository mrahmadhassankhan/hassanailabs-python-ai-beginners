import json
from pathlib import Path

HISTORY = Path("chat-history.json")
history = json.loads(HISTORY.read_text(encoding="utf-8")) if HISTORY.exists() else []
history.append({"role": "user", "text": f"Message number {len(history) + 1}"})
HISTORY.write_text(json.dumps(history, indent=2), encoding="utf-8")
print(f"Saved {len(history)} message(s) in {HISTORY}")
