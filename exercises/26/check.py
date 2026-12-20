# Checks exercise 26. Run: python check.py   (checks the tests in starter.py)
# Each check runs one of your tests with pytest twice: on the correct wordtools.py (it must pass),
# and on a broken copy (it must fail, because a good test notices the bug).
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check

c = Check(__file__)


def pytest(test, bug=""):
    env = dict(os.environ, WORDTOOLS_BUG=bug)
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-rf", "-p", "_bugs", "-p", "no:cacheprovider",
                           c.name, "-k", test], cwd=c.dir, env=env, capture_output=True, text=True, timeout=60)


def check(test, bugs):
    r = pytest(test)
    if r.returncode == 5:
        raise AssertionError(f"there is no test named {test} in {c.name}")
    if r.returncode != 0:
        if "NotImplementedError" in r.stdout:
            raise NotImplementedError
        failed = [line for line in r.stdout.splitlines() if line.startswith(("FAILED", "ERROR", "E "))]
        raise AssertionError(f"{test} fails on the correct wordtools.py: {failed[0] if failed else r.stdout[-300:]}")
    for bug, what in bugs:
        if pytest(test, bug).returncode == 0:
            raise AssertionError(f"{test} still passes when {what}. Add an assert that would notice that bug")


@c.test("test_count_words passes, and catches a broken count_words")
def _():
    check("test_count_words", [("count_words", "count_words says an empty text has 1 word")])


@c.test("test_clean_label passes, and catches a broken clean_label")
def _():
    check("test_clean_label", [("clean_label", "clean_label forgets to strip spaces and the full stop")])


@c.test("test_word_limit passes, and catches a word_limit that never raises")
def _():
    check("test_word_limit", [("word_limit", "word_limit(0) raises no error")])


@c.test("test_summarise passes, and catches two broken summarise functions")
def _():
    check("test_summarise", [("summarise", "summarise forgets to strip the answer"),
                             ("summarise_text", "summarise forgets to send the text")])


c.done()
