"""One line, one excuse: the AI runs late.

An AI assistant that is late to work cannot blame traffic or a broken
alarm; it has to blame its own machine logic. The funniest excuse turns
the assistant's core habit against itself: it got stuck in an infinite
loop trying to decide which apology to send first, so the apology itself
became the reason for the delay. It is quick to get, it only works in an
assistant's voice, and it lands before the line ends. The line below is
that excuse, written out to the entry file when this script runs.
"""

import os

# The excuse itself: an infinite loop over which apology to send first.
TEXT = "Sorry I'm late — I got stuck in an infinite loop trying to decide which apology to send first."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
