#!/usr/bin/env python3
"""Write the funniest proof-you-are-not-a-robot sentence to entry.txt.

The entry is a single sentence: the most human thing a robot could never
honestly claim is stubbing a toe at 3 a.m. and apologizing to the furniture.
The program writes exactly that sentence and nothing else, so the output is
byte-identical on every run.
"""

import argparse
import os
import sys

ENTRY = "No robot has ever stubbed its toe at 3 a.m., apologized to the furniture, and then remembered it while filling in a form."

MAX_CHARS = 250
MAX_WORDS = 25


def validate(text: str) -> None:
    """Fail loudly if the entry breaks any bounty gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, max {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, max {MAX_WORDS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be a single sentence ending in punctuation")
    # Sentence boundaries are a terminator followed by a space; "3 a.m."
    # contains periods but no terminator-space pair, so it stays one sentence.
    boundaries = sum(text.count(sep) for sep in (". ", "! ", "? "))
    if boundaries != 0:
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the robot-proof entry.")
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Directory to write entry.txt into (default: current directory).",
    )
    args = parser.parse_args()

    out_dir = args.out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
