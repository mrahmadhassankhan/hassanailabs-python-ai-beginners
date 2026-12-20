# Review: lessons 21 to 24

Answer each question first, then read the answer.

1. Where should your Gemini API key live, and which file keeps it out of git?
   **Answer:** in a `.env` file, read with `load_dotenv()` and `os.getenv("GEMINI_API_KEY")`. The `.gitignore` file
   lists `.env`, so it is never committed or shared.
2. A chatbot "remembers" your name. Where is that memory?
   **Answer:** in your program's history list. The model remembers nothing between requests, so the whole
   history is sent again every turn.
3. Why does a summariser split a long text into chunks?
   **Answer:** a long text may not fit in one request, and models summarise short pieces more carefully. Each chunk
   is summarised, then the summaries are summarised again.
4. The model answers `{"label": "complaint"}`, but your labels are billing, shipping and other. What should your code do?
   **Answer:** treat it as `"other"`: always check `if label not in LABELS` and never trust the answer blindly.
5. Your classifier is right 9 times out of 12. What is its accuracy, and what should you compare it with?
   **Answer:** 75%. Compare it with a simple baseline, like a keyword rule, to see whether the model really helps.
