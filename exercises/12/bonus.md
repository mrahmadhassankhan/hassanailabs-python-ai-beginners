# Bonus exercise 12: is my AI environment ready?

1. In a new folder, create a virtual environment, activate it, and install `requests` and `python-dotenv`. Save the
   list with `pip freeze > requirements.txt`.
2. Write `check_env.py` that prints, for each package an AI project needs, whether it is installed and its version:

```
requests       OK  2.34.2
python-dotenv  OK  1.2.4
google-genai   MISSING (pip install google-genai)
```

Note: a package's pip name is not always its import name. `python-dotenv` is imported as `dotenv`, and
`google-genai` as `google.genai`. Use `importlib.util.find_spec(import_name)` (gives `None` when it is missing) and
`importlib.metadata.version(pip_name)`. Your versions may differ. A solution is in `bonus-solution.py`.
