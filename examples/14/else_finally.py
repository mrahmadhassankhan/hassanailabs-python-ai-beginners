for path in ["notes.txt", "missing.txt"]:
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError as e:
        print("Problem:", e)
    else:
        print("Read", len(text), "characters from", path)
    finally:
        print("Finished with", path)
