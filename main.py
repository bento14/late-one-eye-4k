#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 140
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse blames nobody else and needs no traffic, alarm or cat:
both contact lenses went into one eye, and ten minutes went with
them. The sting is the split image — one side sharp, one side fog —
specific enough to belong to one person, dry enough to actually send
to a boss, and readable in a single glance.
"""

import os
import sys

MAX_CHARS = 140

# The line in its three beats: the apology, the mishap, the split
# image. Kept as parts so each beat can be read (and judged) alone.
APOLOGY = "Sorry I'm late"
MISHAP = "I put both contacts in one eye and spent ten minutes"
IMAGE = "with the left in 4K and the right in fog."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s — %s %s" % (APOLOGY, MISHAP, IMAGE)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
