from main import _slugify


def test_slugify_lowercases_and_dashes():
    assert _slugify("Create A Thing") == "create-a-thing"


def test_slugify_strips_punctuation():
    assert _slugify("fix bug #123!!") == "fix-bug-123"


def test_slugify_truncates_long_text():
    slug = _slugify("a" * 100)
    assert len(slug) <= 40


def test_slugify_falls_back_for_empty_input():
    assert _slugify("...") == "task"
