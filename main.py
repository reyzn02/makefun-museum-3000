#!/usr/bin/env python3
"""Museum of the Year 3000 — writes one museum label to $MAKEFUN_OUTPUT_DIR/entry.txt.

The label a museum in the year 3000 puts beside an ordinary object from today:
sunscreen. Standard library only.
"""

import os
import sys

ENTRY = (
    "Sunscreen, c. 2024. A cream that blocked 98% of the sun. Humans smeared "
    "it on, then lay directly beneath the sun for six hours, turning slowly, "
    "like meat."
)


def validate_entry(text):
    """Gate: UTF-8 text of 1 to 200 characters, not only white space."""
    if not (1 <= len(text) <= 200):
        return f"entry length {len(text)} outside 1..200"
    if not text.strip():
        return "entry is only whitespace"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not valid UTF-8: {exc}"
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    error = validate_entry(ENTRY)
    if error:
        print(error, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the file holds exactly the validated entry.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            print("written entry does not match validated entry", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
