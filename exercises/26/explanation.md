# Exercise 26 explained

This exercise is the other way round: the code is given, and you write the tests. The check runs your tests on the
correct `wordtools.py` (they must pass) and then on broken copies (they must fail). A test that passes on broken code
does not protect you.

```python
def test_count_words():
    assert wordtools.count_words("one two three") == 3
    assert wordtools.count_words("") == 0
```

The second assert is the important one: the broken copy uses `text.split(" ")`, which gives `[""]` for an empty text,
so it counts 1 word. Good tests include the edge cases: empty input, extra spaces, zero.

`pytest.raises(ValueError)` passes only when the code inside the `with` block raises that error. If nothing is raised,
the test fails, which is exactly what catches the broken `word_limit`.

The fake model makes AI code testable: no key, no network, no cost, and the same answer every time. Saving the
prompt in a list lets the test check what your code sent, not only what it got back.

Run your tests with `pytest starter.py`, or `pytest` to find every `test_*.py` file in the folder.
