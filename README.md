# Python for AI: Beginner

A free course in 27 video lessons. It starts at your very first line of Python and ends with your own AI notes
assistant: it answers questions from your text files, names the source, remembers the conversation and comes with
tests. Every lesson has an exercise with an automatic check. No coding background is needed.

## What you need

- **Python 3.12 or newer** (the videos use Python 3.13). Check with `python --version` (on a Mac or Linux it may be
  `python3 --version`). Lesson 1 shows the setup on Windows, Mac and Linux.
- A code editor. The videos use VS Code.
- For lessons 21 to 27, the packages in `requirements.txt` (lesson 12 shows how to install them in a virtual
  environment):

      python -m venv .venv
      .venv\Scripts\activate          (Windows)
      source .venv/bin/activate       (Mac and Linux)
      pip install -r requirements.txt

- For real AI answers: a free Gemini API key from Google AI Studio. **You do not need one to follow the course.**
  Every exercise check uses a fake model, and the AI examples also run on the practice server described below.

## The lessons

| Lesson | Topic | Exercise |
|---|---|---|
| 1 | Setup and your first Python program | `exercises/01` |
| 2 | Variables, types, strings and f-strings | `exercises/02` |
| 3 | Numbers and operators | `exercises/03` |
| 4 | Input and output, and review of lessons 1 to 4 | `exercises/04` |
| 5 | Decisions with if, elif and else | `exercises/05` |
| 6 | Loops and patterns | `exercises/06` |
| 7 | Strings in depth | `exercises/07` |
| 8 | Lists and tuples, and review of lessons 5 to 8 | `exercises/08` |
| 9 | Dictionaries and sets | `exercises/09` |
| 10 | Functions | `exercises/10` |
| 11 | More about functions | `exercises/11` |
| 12 | Modules, pip and virtual environments, and review of lessons 9 to 12 | `exercises/12` |
| 13 | Files, paths, JSON and CSV | `exercises/13` |
| 14 | Errors and exceptions | `exercises/14` |
| 15 | Debugging | `exercises/15` |
| 16 | Classes and objects, and review of lessons 13 to 16 | `exercises/16` |
| 17 | Comprehensions, iterators and generators | `exercises/17` |
| 18 | A tour of the standard library | `exercises/18` |
| 19 | Regular expressions | `exercises/19` |
| 20 | HTTP requests and APIs, and review of lessons 17 to 20 | `exercises/20` |
| 21 | Your first real AI API call | `exercises/21` |
| 22 | A terminal chatbot with memory | `exercises/22` |
| 23 | AI project: a summariser | `exercises/23` |
| 24 | AI project: a classifier, and review of lessons 21 to 24 | `exercises/24` |
| 25 | AI project: a simple RAG over text files | `exercises/25` |
| 26 | Testing with pytest | `exercises/26` |
| 27 | Capstone: ask your notes | `exercises/27` |

The code shown in each video is in `examples/<lesson number>/`, so you can run it yourself. Keep the whole course
folder together: some exercises use files from `examples/`.

## How to do an exercise

1. Watch the lesson until the "Your turn" card, then pause the video.
2. Open `exercises/<number>/starter.py` and read the comments: they say what each part must do.
3. In a terminal, go to that folder and run `python check.py`. Every line says PASS or FAIL, and a FAIL says what it
   expected and what it got.
4. Change `starter.py`, save, and run `python check.py` again, until every line says PASS.
5. Then watch the solution in the video, and compare with `solution.py`.

To check every exercise at once, run `python exercises/check_all.py` in this folder.
`python exercises/check_all.py solution.py` checks the solutions.

## When you are stuck

1. Read the FAIL message again: it names the value it wanted.
2. Open `hints.md` in the exercise folder. It has three hints, each one giving away a little more.
3. Still stuck? Read `explanation.md`, which explains the solution and why it works.
4. Then compare your file with `solution.py` line by line.

Each folder also has `bonus.md`, a harder task with no check, and `bonus-solution.py`. Lessons 4, 8, 12, 16, 20
and 24 add a `review.md` with questions on the lessons before them.

## The practice server (no key needed)

`examples/practice/practice_gemini.py` is a small local server that answers like the Gemini API, with simple fixed
rules. It is **not** an AI: it lets you run the AI examples with no key, no internet and no cost. In one terminal:

    python examples/practice/practice_gemini.py

In a second terminal, tell the examples to use it (any key text works for the practice server):

    set GEMINI_BASE=http://localhost:8765       (Windows Command Prompt; in PowerShell: $env:GEMINI_BASE="http://localhost:8765")
    export GEMINI_BASE=http://localhost:8765    (Mac and Linux)

and set `GEMINI_API_KEY` the same way, or put both lines in the `.env` file of the example folder.

## Your API key

Copy `.env.example` to `.env` in the example folder (for example `examples/21`) and paste your own key after
`GEMINI_API_KEY=`. The examples read it with `python-dotenv`. Never commit `.env` and never share your key: it works
like a password. Every example folder has a `.gitignore` that keeps `.env` out of git. The free tier is enough for
this course.

## Windows: "running scripts is disabled on this system"

If PowerShell refuses to run `.venv\Scripts\activate`, allow scripts for your own user once, then try again:

    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

Or use the Command Prompt instead of PowerShell, where `.venv\Scripts\activate` works without this step.

## What the course covers

`coverage.md` lists 339 beginner topics from three standard Python syllabi plus the AI lessons, each mapped to the
lesson that teaches it. `python check-coverage.py` checks that every topic is really in its lesson.
