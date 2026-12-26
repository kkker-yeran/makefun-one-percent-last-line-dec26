#!/usr/bin/env python3
"""One Percent, One Last Line - a smartphone's dramatic final words at 1% battery."""

import argparse
from pathlib import Path

TEXT = "I survived 14,203 drops and your 3 a.m. doomscrolling, only to die at 1% still clutching your unsaved passwords. Classic."


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="/output/entry.txt", help="Path to write the entry to")
    args = parser.parse_args()

    assert TEXT.isascii(), "Entry must be ASCII"
    assert "\n" not in TEXT and "\r" not in TEXT, "Entry must be a single line"
    assert len(TEXT) < 160, "Entry must be under 160 characters"

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
