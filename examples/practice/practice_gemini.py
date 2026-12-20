"""A PRACTICE server that answers like Google's Gemini API, for learning with no key and no internet.

It is NOT an AI. Its answers come from simple, fixed rules, so the code you write against it works the same
with the real Gemini API: only the address and the key change.

Run it in its own terminal:   python practice_gemini.py
Then point your code at:      http://localhost:8765

What it understands (POST /v1beta/models/<any-model>:generateContent):
- a question            -> "(practice answer) You asked: ..."
- "my name is X" earlier in the conversation, then "what is my name?" -> "Your name is X."
- a prompt that asks to summarise -> the first sentences of the text, marked as a practice summary
- a prompt with "Labels:" -> "Label: <one of them>", picked by keywords (or JSON, if JSON output is asked for)
- a prompt with "Context:" -> an answer that quotes the best matching line of the context, or "I don't know"
- "[practice:busy-N]" in the prompt -> answers 429 (too many requests) N times for that prompt, then works
Requests must send a key in the x-goog-api-key header (any text works here).
Other paths: GET /hello?name=Sara, GET /v1beta/models.
"""
import json
import os
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = int(os.environ.get("PRACTICE_PORT", "8765"))
KEYWORDS = {
    "billing": ["refund", "money", "pay", "card", "charge", "invoice", "price", "bill"],
    "shipping": ["order", "parcel", "delivery", "deliver", "late", "ship", "track", "arrive"],
    "account": ["password", "login", "log in", "account", "sign in", "email address"],
}
busy = {}


def tokens(text):
    return max(1, len(text) // 4)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - {"the", "a", "an", "is", "of", "to", "in", "and", "what", "how", "do", "i"}


def answer(contents, system, want_json):
    texts = [p.get("text", "") for c in contents for p in c.get("parts", [])]
    last = texts[-1] if texts else ""
    full = (system + "\n" if system else "") + last
    low = full.lower()

    labels = re.search(r"labels?:\s*([^\n]+)", full, re.IGNORECASE)
    if labels:
        options = [x.strip().strip(".").lower() for x in re.split(r",|\bor\b", labels.group(1)) if x.strip()]
        message = full.split("Message:")[-1].lower() if "Message:" in full else last.lower()
        pick = next((o for o in options if any(k in message for k in KEYWORDS.get(o, []))), None)
        pick = pick or ("other" if "other" in options else options[-1])
        if want_json:
            return json.dumps({"label": pick, "confidence": 0.9 if pick != "other" else 0.4})
        return f"Label: {pick}"

    if "context:" in low:
        context = re.split(r"context:", full, flags=re.IGNORECASE)[1]
        question = re.split(r"question:", context, flags=re.IGNORECASE)
        context, question = question[0], (question[1] if len(question) > 1 else last)
        best, score = None, 0
        for line in context.strip().splitlines():
            common = len(words(line) & words(question))
            if common > score:
                best, score = line.strip(), common
        if not best:
            return "(practice answer) I don't know: the notes do not say."
        return f"(practice answer) The notes say: {best}"

    if "summar" in low:
        if re.search(r"text:\s*", last, re.IGNORECASE):
            body = re.split(r"text:\s*", last, flags=re.IGNORECASE)[-1]
        else:
            body = last.split(":", 1)[1] if ":" in last[:80] else last
        body = body.replace("(practice summary) ", "")
        limit = re.search(r"(\d+)\s+sentences?", low)
        n = int(limit.group(1)) if limit else 2
        return "(practice summary) " + " ".join(sentences(body)[:n])

    history = " ".join(texts[:-1]).lower()
    name = re.search(r"my name is (\w+)", history)
    if name and "my name" in last.lower():
        return f"Your name is {name.group(1).capitalize()}."
    if re.search(r"\b(hello|hi|hey)\b", last.lower()):
        return "Hello! I am a practice model. Ask me anything."
    user_turns = sum(1 for c in contents if c.get("role", "user") == "user")
    seen = f" (I can see {user_turns} of your messages.)" if user_turns > 1 else ""
    return f"(practice answer) You asked: {last}{seen}"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):          # keep the terminal quiet
        pass

    def send(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=UTF-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def error(self, status, message, kind):
        self.send(status, {"error": {"code": status, "message": message, "status": kind}})

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/hello":
            name = parse_qs(url.query).get("name", ["world"])[0]
            return self.send(200, {"greeting": f"Hello, {name}!"})
        if url.path == "/v1beta/models":
            return self.send(200, {"models": [{"name": "models/practice"}]})
        self.error(404, f"Nothing at {url.path}", "NOT_FOUND")

    def do_POST(self):
        url = urlparse(self.path)
        if not url.path.endswith(":generateContent"):
            return self.error(404, f"Nothing at {url.path}", "NOT_FOUND")
        if not self.headers.get("x-goog-api-key"):
            return self.error(401, "Practice server: send any key in the x-goog-api-key header.", "UNAUTHENTICATED")
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            contents = data["contents"]
        except (ValueError, KeyError, TypeError):
            return self.error(400, "Invalid request: the body needs a 'contents' list.", "INVALID_ARGUMENT")
        text = json.dumps(contents)
        trigger = re.search(r"\[practice:busy-(\d+)\]", text)
        if trigger:
            busy[text] = busy.get(text, 0) + 1
            if busy[text] <= int(trigger.group(1)):
                return self.error(429, "Practice limit: too many requests, try again soon.", "RESOURCE_EXHAUSTED")
        system = " ".join(p.get("text", "") for p in (data.get("systemInstruction") or {}).get("parts", []))
        want_json = (data.get("generationConfig") or {}).get("responseMimeType") == "application/json"
        reply = answer(contents, system, want_json)
        prompt_tokens = tokens(system + text)
        self.send(200, {
            "candidates": [{"content": {"role": "model", "parts": [{"text": reply}]}, "finishReason": "STOP"}],
            "usageMetadata": {"promptTokenCount": prompt_tokens, "candidatesTokenCount": tokens(reply),
                              "totalTokenCount": prompt_tokens + tokens(reply)},
            "modelVersion": "practice",
        })


def start_in_thread(port=0):
    """Start the server in the background (used by the exercise checks). Returns (server, base_url)."""
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Practice Gemini server on http://localhost:{PORT} (not an AI). Press Ctrl+C to stop.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
