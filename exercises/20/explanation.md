# Exercise 20 explained

```python
response = requests.get(f"{base}/hello", params={"name": name}, timeout=10)
return response.json()["greeting"]
```

`params=` turns a dictionary into the query string (`?name=Sara`) and escapes spaces and special characters for you.
`timeout=` stops the program from waiting forever if a server never answers: always set one.

`status_of` shows that a 404 is not an exception in requests: you get a normal response with a status code.

```python
response = requests.post(url, json=body, headers={"x-goog-api-key": key}, timeout=30)
response.raise_for_status()
return response.json()["candidates"][0]["content"]["parts"][0]["text"]
```

`json=` turns the dictionary into JSON and sets the right Content-Type header. `raise_for_status()` raises an
`HTTPError` for any 4xx or 5xx status, so a missing key (401) stops right there with a clear error instead of a
confusing KeyError later. This is exactly the call you make to the real Gemini API in lesson 21: only the address
and the key change.
