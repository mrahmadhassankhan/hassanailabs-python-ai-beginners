# Exercise 21 explained

A Gemini call has three parts, and each got its own function:

1. `make_body` builds the request. `contents` is the conversation (here one user message). `systemInstruction` sets
   the model's job for the whole chat, and `generationConfig` holds settings such as `temperature` (how random the
   answer is). Adding keys only when they are given keeps the request minimal.
2. The request itself (`ask`): a POST to `.../models/<model>:generateContent`, with the key in a header, never in
   the code. In your own projects the key comes from `.env` through `load_dotenv()` and `os.getenv`.
3. `read_answer` and `tokens_used` read the response. Real errors come back as JSON with an `error` key (for
   example 400 "API key not valid", or 429 when you send too fast), so `read_answer` turns that into an exception
   with Google's own message.

Small functions like these are easy to test without a key, which is exactly what this check does.
