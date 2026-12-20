import assistant

CHUNKS = [{"source": "holidays.txt", "text": "Everyone gets 24 days of paid leave each year."}]


def test_answer_uses_context_and_memory():
    seen = []

    def fake_model(messages, system=None):
        seen.append(messages)
        return " 24 days [holidays.txt] "
    history = []
    answer, found = assistant.ask("How many days of paid leave?", history, CHUNKS, model=fake_model)
    assert answer == "24 days [holidays.txt]"
    assert "[holidays.txt] Everyone gets 24 days" in seen[0][-1]["parts"][0]["text"]
    assert [m["role"] for m in history] == ["user", "model"]


def test_no_match_never_calls_the_model():
    def must_not_run(messages, system=None):
        raise AssertionError("the model was called")
    answer, found = assistant.ask("wifi password?", [], CHUNKS, model=must_not_run)
    assert answer.startswith("I don't know") and found == []
