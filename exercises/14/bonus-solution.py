# Bonus 14: parse a model's JSON reply safely.
import json

attempts = 0


def parse_reply(text):
    """Return the JSON in text as a dict, or an error dict if it is not valid JSON."""
    global attempts
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"error": "not JSON", "raw": text}
    finally:
        attempts += 1      # runs after the return, in both cases


print(parse_reply('{"label": "billing"}'))
print(parse_reply('Sure! Here is the JSON: {"label": "billing"}'))
print("attempts:", attempts)
