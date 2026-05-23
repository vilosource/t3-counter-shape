import pytest
from charcount import count


def test_count_basic():
    assert count("hello") == {"h": 1, "e": 1, "l": 2, "o": 1}


def test_count_empty_string():
    assert count("") == {}


def test_count_whitespace():
    assert count("  ") == {" ": 2}


def test_count_non_string_raises():
    with pytest.raises(TypeError):
        count(123)