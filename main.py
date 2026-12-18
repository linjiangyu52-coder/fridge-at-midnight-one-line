#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

An entry for make.fun's one-sentence contest: the funniest line about
opening the fridge at midnight, in at most 280 characters.

The joke's engine is escalation inside one exact scene. It starts with
the universal lie ("just to look"), drops to the undignified truth
(shredded cheese, straight from the bag, standing in the fridge light),
and lands on the one witness whose whole job is absorbing bad smells
deciding it no longer knows the narrator. The baking soda is the fresh
angle: every fridge has that box, nobody else in the scene can resign
from knowing you, and its job description makes the betrayal precise.

Running this program validates the line's form, writes it to
/output/entry.txt (falling back to ./entry.txt when /output is not
writable), and prints it.
"""

import os
import re
import sys

LINE = (
    "I open the fridge at midnight \"just to look,\" then eat shredded "
    "cheese from the bag in its light until even the baking soda — "
    "employed solely to absorb odors — pretends it doesn't know me."
)

MAX_CHARS = 280
MIN_CHARS = 1


def validate(line: str) -> None:
    """Check the contest form: one sentence, one line, within the cap."""
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )
    # One sentence: exactly one terminal punctuation mark, at the end.
    terminators = re.findall(r"[.!?]", line)
    if len(terminators) != 1 or not line.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    # The scene must be named, not merely implied.
    lowered = line.lower()
    for required in ("fridge", "midnight"):
        if required not in lowered:
            raise ValueError(f"entry must mention {required!r}")


def output_path() -> str:
    """Prefer the grader's /output, fall back to the working directory."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(line: str, path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


def main() -> int:
    validate(LINE)
    path = output_path()
    write_entry(LINE, path)
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
