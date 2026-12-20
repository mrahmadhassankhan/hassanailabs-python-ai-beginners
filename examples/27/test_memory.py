from memory import load, message, save, trim


def test_save_and_load(tmp_path):
    path = tmp_path / "history.json"
    save([message("user", "Hi")], path)
    assert load(path) == [message("user", "Hi")]
    assert load(tmp_path / "missing.json") == []


def test_trim_starts_with_a_user_message():
    history = [message("user", "1"), message("model", "2"), message("user", "3"), message("model", "4")]
    assert trim(history, 3) == history[2:]
