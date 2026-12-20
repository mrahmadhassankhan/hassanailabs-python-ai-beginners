# Bonus 12: check which AI packages are installed in the active environment.
import importlib.metadata
import importlib.util

# pip name -> import name
NEEDED = {"requests": "requests", "python-dotenv": "dotenv", "google-genai": "google.genai"}

for pip_name, import_name in NEEDED.items():
    found = importlib.util.find_spec(import_name.split(".")[0]) is not None
    if found and import_name == "google.genai":
        found = importlib.util.find_spec("google.genai") is not None
    if found:
        print(f"{pip_name:<14} OK  {importlib.metadata.version(pip_name)}")
    else:
        print(f"{pip_name:<14} MISSING (pip install {pip_name})")
