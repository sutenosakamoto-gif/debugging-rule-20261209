#!/usr/bin/env python3
"""The One-Sentence Debugging Rule - a one-line entry for the
make.fun bounty u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.

Writes one debugging rule (a single sentence, at most 200 characters)
for developers and AI coding agents to /output/entry.txt, exactly the
same bytes on every run.
"""

import os

LINE = (
    "Before reading any code, make it fail once on demand and log every "
    "input at the boundary \u2014 most 'impossible' bugs are the wrong build, "
    "stale state, or an assumption nobody checked."
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
    write_entry()


if __name__ == "__main__":
    main()
