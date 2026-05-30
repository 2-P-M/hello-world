"""Command-line entry point: ``python -m hello_world [name]``."""

from __future__ import annotations

import argparse
import sys

from .greeter import greet


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="hello_world",
        description="Print a friendly greeting.",
    )
    parser.add_argument(
        "name",
        nargs="?",
        default="World",
        help='who to greet (default: "World")',
    )
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
