"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output). The label is written in the voice of a machine
that has spent the night keeping count of its owner's excuses.

Python 3.13 standard library only. No network, no randomness: the same
bytes are produced on every run.
"""

import os
import sys

# The entry: one mechanism, present tense, the machine as the subject.
# It has counted a specific human habit all night, and the punchline is
# its own complaint -- it is the one still awake at 3 a.m.
ENTRY = (
    "WARNING: You have said 'just one more episode' 6 times tonight, "
    "and I am the one still awake at 3 a.m."
)


def check_entry(text):
    """Self-check gate: the bounty rules for /output/entry.txt.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace, on a single line. Raises ValueError on any violation.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a str, got %r" % type(text).__name__)
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > 200:
        raise ValueError("entry is %d characters, over the 200 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    for char in text:
        if ord(char) < 0x20 and char not in ("\t",):
            raise ValueError("entry holds a control character: U+%04X" % ord(char))
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return True


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read it back and confirm the file holds exactly the gated text.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written entry.txt does not match the gated text")
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
