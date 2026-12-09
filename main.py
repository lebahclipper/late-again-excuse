#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late to /output/entry.txt.
Gate: UTF-8, one line, 1-140 characters, not whitespace only.

The joke: stuck behind a hearse, too polite to overtake the dead.
Believable (anyone can say it walking in late), fresh (no traffic/alarm
cliche), and the laugh lands on the last three words.
"""

import os

MAX_CHARS = 140


def build_excuse() -> str:
    """Compose the one-line excuse from its two beats: the setup, then the turn."""
    setup = "Sorry I'm late \u2014 I was stuck behind a hearse for twenty minutes"
    punch = "and it felt rude to overtake the dead."
    return f"{setup} {punch}"


def validate(text: str) -> str:
    """Enforce the competition gate; fail hard instead of shipping a bad entry."""
    line = text.strip()
    if not line:
        raise SystemExit("excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"excuse is {len(line)} chars, over the {MAX_CHARS} gate")
    return line


def main() -> None:
    line = validate(build_excuse())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
