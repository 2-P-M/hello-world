"""Core greeting logic."""

from __future__ import annotations


def greet(name: str = "World") -> str:
    """Return a friendly greeting.

    Args:
        name: Who to greet. Defaults to ``"World"``.

    Returns:
        A greeting string, e.g. ``"Hello, World!"``.
    """
    name = name.strip() or "World"
    return f"Hello, {name}!"
