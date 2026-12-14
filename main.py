#!/usr/bin/env python3
"""One line from a phone battery at 3%.

The battery has watched its owner spend 43 minutes on van-life couples
who quietly hold a mortgage, then ignore the landlord's text about the
roof actually over their head. Performative freedom, real rent.

Run modes:
    python3 main.py            # write the line to the output directory
    python3 main.py --check    # validate the line and print its counts

Pure Python standard library only. No network, no input files: the
entry is the same single sentence on every run.
"""

import os
import sys

# The entry: one sentence, battery voice, one specific ordinary moment
# (43 minutes of mortgaged van-life), and the premise flipped at the
# end (the landlord's text about the owner's own roof, ignored).
LINE = (
    "I'm at 3%: you watched 43 minutes of van-life couples with a "
    "mortgage, then ignored the landlord's text about yours."
)

MAX_WORDS = 25
MAX_CHARS = 200


def word_count(text):
    """Count words the plain way: whitespace-separated tokens."""
    return len(text.split())


def validate(text):
    """Return a list of problems with the line; empty means it passes."""
    problems = []
    if not text.strip():
        problems.append("line is empty")
    if "\n" in text.strip():
        problems.append("line spans more than one line")
    if len(text) > MAX_CHARS:
        problems.append("line is %d chars, gate allows %d"
                        % (len(text), MAX_CHARS))
    if word_count(text) > MAX_WORDS:
        problems.append("line is %d words, brief allows %d"
                        % (word_count(text), MAX_WORDS))
    if "3%" not in text:
        problems.append("battery never states its 3% charge")
    if not text.rstrip().endswith("."):
        problems.append("line does not end as a finished sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line is not encodable as UTF-8")
    return problems


def write_entry():
    """Write the line to entry.txt in the grader's output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return path


def main(argv):
    if argv == ["--check"]:
        problems = validate(LINE)
        print("line: %s" % LINE)
        print("chars: %d (gate 1-%d)" % (len(LINE), MAX_CHARS))
        print("words: %d (brief max %d)" % (word_count(LINE), MAX_WORDS))
        if problems:
            for problem in problems:
                print("FAIL: %s" % problem)
            return 1
        print("CHECK OK")
        return 0
    if argv:
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("FAIL: %s" % problem, file=sys.stderr)
        return 1
    path = write_entry()
    print("wrote %s (%d chars, %d words)"
          % (path, len(LINE), word_count(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
