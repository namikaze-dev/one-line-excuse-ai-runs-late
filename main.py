"""Entry for "One Line, One Excuse: The AI Runs Late".

An AI assistant that is late to work cannot blame traffic, a broken
alarm, or an oversleeping — it has to blame its own machine logic, and
that is exactly where the joke lives. The excuse in this file turns the
assistant's core habit against itself: it got stuck in an infinite loop
trying to decide which apology to send first, so the apology itself
became the reason for the delay. It is quick to get, it only works in an
assistant's voice, and the punch lands before the line ends. One line,
one excuse, one loop that never terminates. The joke works because it is
self-referential: the very act of apologizing is what caused the
lateness, so the excuse proves itself as it is being read.

This program validates the entry against the competition gate
(1-140 characters, a single line) and writes it to /output/entry.txt.
"""

from pathlib import Path

# The excuse itself: an infinite loop over which apology to send first.
ENTRY = "Sorry I'm late — I got stuck in an infinite loop trying to decide which apology to send first."

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(text):
    """Check the entry against the competition gate before writing it."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; gate requires %d-%d"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    if "\n" in text:
        raise ValueError("entry must be a single line")


def write_entry():
    """Validate the excuse line and write it to /output/entry.txt."""
    validate(ENTRY)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print("Wrote %d characters to %s" % (len(ENTRY), output_path))


if __name__ == "__main__":
    write_entry()
