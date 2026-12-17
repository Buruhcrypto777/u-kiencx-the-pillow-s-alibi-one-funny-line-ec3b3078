"""The Pillow's Alibi: One Funny Line.

A tiny, dependency-free program with a single job: let the pillow speak
in its own defence. The pillow is memory foam, so its alibi leans on the
one thing memory foam is famous for -- it remembers. It remembers the
sleepy bargain for a few extra minutes, and it still carries the shape
of the head that made that bargain, which the line treats as a signed,
head-shaped confession left behind in the foam.

Running this module writes that one judged line, as UTF-8 text, to
``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable (``/output`` by default), creating the directory
first if it does not exist yet. The same line is also printed to
standard output so a human running it in a terminal can see exactly
what was written without opening the file.

The line is deliberately kept well under the 160-character limit so it
lands in one quick read: accusation denied, pillow voice established,
punchline delivered, all in a single breath.
"""

import os
from pathlib import Path

# The judged line itself, kept as a module-level constant so the exact
# wording lives in one obvious place and can be checked at a glance
# against the 160-character ceiling.
LINE = (
    "I didn't make you late\u2014I'm memory foam: I remember "
    "\"five more minutes,\" and you left a head-shaped confession in me."
)

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def entry_path() -> Path:
    """Return where entry.txt belongs, honouring the OUTPUT_DIR override."""
    return Path(os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)) / ENTRY_FILENAME


def main() -> None:
    """Write the pillow's one-line alibi to entry.txt and print it."""
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
