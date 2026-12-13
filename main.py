#!/usr/bin/env python3
"""One-line excuse entry: writes the line to the output file."""
import os

LINE = (
    "I needed 400 lines of config to make Hello World configurable. "
    "It now says hello in 3 environments and nothing in prod."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 300
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
