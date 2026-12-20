import bot


def fake_generate(question, system=None):
    """A fake model: instant, free, and always the same answer."""
    return f"  You asked: {question}  "


def test_reply_uses_the_model(monkeypatch):
    monkeypatch.setattr(bot, "generate", fake_generate)
    assert bot.reply("What is RAG?") == "You asked: What is RAG?"


def test_empty_question_never_calls_the_model(monkeypatch):
    def must_not_run(*args, **kwargs):
        raise AssertionError("the model was called")
    monkeypatch.setattr(bot, "generate", must_not_run)
    assert bot.reply("   ") == "Please type a question."
