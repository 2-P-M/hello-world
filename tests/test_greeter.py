import pytest

from hello_world import greet


def test_default_greeting():
    assert greet() == "Hello, World!"


def test_named_greeting():
    assert greet("Ada") == "Hello, Ada!"


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("  Grace  ", "Hello, Grace!"),
        ("", "Hello, World!"),
        ("   ", "Hello, World!"),
    ],
)
def test_whitespace_handling(raw, expected):
    assert greet(raw) == expected
