#!/usr/bin/env python3
"""Write the one-line entry for the funniest excuse for being late."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 a man was teaching his parrot to drive, "
    "and I stayed to see if it would pass."
)


def output_path() -> Path:
    """Return the entry.txt path, honoring MAKEFUN_OUTPUT_DIR if set."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
