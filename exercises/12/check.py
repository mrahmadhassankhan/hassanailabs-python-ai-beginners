# Checks exercise 12. Run: python check.py   (checks starter.py)
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("the file imports math and uses math.ceil")
def _():
    src = open(c.target, encoding="utf-8").read()
    assert "import math" in src, "add the line: import math"
    assert "math.ceil(" in src, "use math.ceil(...) in chunk_count"


@c.test("chunk_count('abcdefghij', 4) is 3 and chunk_count('abcdefgh', 4) is 2")
def _():
    m = c.load()
    same(m.chunk_count("abcdefghij", 4), 3, "chunk_count('abcdefghij', 4)")
    same(m.chunk_count("abcdefgh", 4), 2, "chunk_count('abcdefgh', 4)")


@c.test("make_chunks('abcdefghij', 4) is ['abcd', 'efgh', 'ij']")
def _():
    same(c.load().make_chunks("abcdefghij", 4), ["abcd", "efgh", "ij"], "the result")


@c.test("importing the file prints nothing (the demo is under if __name__ == '__main__')")
def _():
    code = ("import importlib.util as u, sys; s = u.spec_from_file_location('m', sys.argv[1]); "
            "m = u.module_from_spec(s); s.loader.exec_module(m)")
    r = subprocess.run([sys.executable, "-c", code, c.target], capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, "importing the file failed: " + (r.stderr.strip().splitlines() or ["?"])[-1]
    assert r.stdout == "", f"importing printed {r.stdout.strip()!r}: move the demo under if __name__ == \"__main__\":"


@c.test("running the file still prints the demo line")
def _():
    out = c.run()
    assert out.startswith("Demo: 3 "), f"expected the line to start with 'Demo: 3', but got {out.strip()!r}"


c.done()
