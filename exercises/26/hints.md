# Exercise 26 hints

1. A test is a function whose name starts with `test_`, full of `assert` lines:
   `assert wordtools.count_words("one two three") == 3`.
2. To show that something raises an error:
   ```python
   with pytest.raises(ValueError):
       wordtools.word_limit(0)
   ```
3. A fake model is a small function inside the test:
   ```python
   prompts = []

   def fake_model(prompt):
       prompts.append(prompt)
       return "  Short.  "
   ```
   Then assert on both the result and `prompts`. If a check says your test "still passes" on a broken copy, add the
   assert that would notice that bug (for example, the empty text for `count_words`).
