import argparse
import sys
from typing import Optional, Sequence

from .core import greet


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="hello-world", description="Print a friendly greeting.")
    parser.add_argument("--name", default="World", help="Who to greet (default: World).")
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
