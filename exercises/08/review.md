# Review: lessons 5 to 8

Answer each question first, then read the answer.

1. What does `5 == 5.0` give?
   **Answer:** `True`. The values are equal, even though one is an int and one is a float.
2. Which numbers does `range(2, 8, 3)` give?
   **Answer:** `2` and `5`. It starts at 2, steps by 3, and stops before 8.
3. What is `"Python"[1:4]`?
   **Answer:** `"yth"`: indexes 1, 2 and 3. The stop index 4 is not included.
4. After `b = a` and `b.append(1)`, has `a` changed?
   **Answer:** yes. `b = a` does not copy: both names point to the same list. Use `b = a.copy()` for a copy.
5. What are the types of `(5)` and `(5,)`?
   **Answer:** `(5)` is the int 5 (brackets only group). `(5,)` is a tuple with one item: the comma makes the tuple.
