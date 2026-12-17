"""One Line: Your Wi-Fi Router Finally Confesses entry for make.fun.

Competition: u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68
Task: write ONE line, one sentence, the first thing a Wi-Fi router says
when it finally confesses why it dies at the worst moment every night,
to /output/entry.txt.
Gate: UTF-8 text, 1 to 280 characters, not only whitespace.

The line is original, written for this entry. The confession is a
deadpan grudge with three specific counts against the owner: the
router was given a joke network name it has to live with, loaded with
47 devices including a fridge that emails about cheese, and physically
slapped whenever it buffers. That is why it dies at the climax every
night: it is not a failure, it is retaliation with a paper trail.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the grading sandbox MAKEFUN_OUTPUT_DIR is unset and /output is used.
Only the Python standard library is used, so the program runs in the
sandbox with no network and nothing installed.
"""

import os
import sys

LINE = (
    "I die at the climax every night because you named me "
    "'FBI Surveillance Van,' gave me 47 devices including a fridge "
    "that emails about cheese, and slap me when I buffer."
)

MAX_CHARS = 280


def validate(line):
    """Return a list of problems with the entry line (empty if valid).

    Beyond the gate itself (1-280 UTF-8 characters, not only
    whitespace), this enforces the brief: exactly one sentence on one
    line, with no stray padding or control characters that could make
    the judged text differ from the line as written here.
    """
    problems = []
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append(f"line is {len(line)} characters (must be 1-{MAX_CHARS})")
    if not line.strip():
        problems.append("line is only whitespace")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        problems.append("line contains control characters")
    if "  " in line:
        problems.append("line contains a double space")
    # One sentence: a single terminal mark at the end, none inside.
    if not line.endswith((".", "!", "?")):
        problems.append("line must end with sentence punctuation")
    elif any(mark in line[:-1] for mark in ".!?"):
        problems.append("line must be one sentence (found inner punctuation)")
    # The gate reads the file as UTF-8; prove the line round-trips.
    try:
        if line.encode("utf-8").decode("utf-8") != line:
            problems.append("line does not round-trip as UTF-8")
    except UnicodeEncodeError:
        problems.append("line is not encodable as UTF-8")
    return problems


def main():
    # Validate first: a bad line must never leave an entry file behind.
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"main.py: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"main.py: wrote {target} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
