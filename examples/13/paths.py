from pathlib import Path

notes = Path("notes.txt")
print(notes.exists(), notes.suffix, notes.stem)
print(notes.resolve())
folder = Path("docs")
folder.mkdir(exist_ok=True)
(folder / "a.txt").write_text("first doc", encoding="utf-8")
(folder / "b.txt").write_text("second doc", encoding="utf-8")
for path in sorted(folder.glob("*.txt")):
    print(path, "->", path.read_text(encoding="utf-8"))
