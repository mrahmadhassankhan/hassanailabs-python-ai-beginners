# Exercise 12 explained

```python
import math

def chunk_count(text, size):
    return math.ceil(len(text) / size)

def make_chunks(text, size):
    chunks = []
    for start in range(0, len(text), size):
        chunks.append(text[start:start + size])
    return chunks

if __name__ == "__main__":
    print("Demo:", chunk_count("hello world", 4), make_chunks("hello world", 4))
```

`math` is part of the standard library, so it needs no install, only an `import`. `math.ceil` rounds up: 10
characters in chunks of 4 need 2.5 chunks, so 3.

When another file runs `import starter`, Python runs this whole file once to create the module. Without the
`if __name__ == "__main__":` guard, the demo would print every time someone imports your module. With it, the demo
runs only when you run the file yourself. Every module you write should keep its demos and tests behind this guard.

Another way to count without math: `(len(text) + size - 1) // size`, or `len(make_chunks(text, size))`.
