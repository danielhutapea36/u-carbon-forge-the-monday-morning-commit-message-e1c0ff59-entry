"""The Monday Morning Commit Message.

A deterministic program (Python standard library only, no network,
no randomness, no wall-clock) that writes one sentence, in the voice
of a git commit message, explaining why production broke on Monday
morning, to /output/entry.txt and verifies the write by reading the
file back and comparing it byte for byte. The line is 116 characters,
inside the competition's 1-160 character gate: the month-end job ran
at 9am and reconciled the production database against a spreadsheet
last opened in March.
"""

import os

LINE = (
    "fix: the month-end job ran at 9am and reconciled the production "
    "database against a spreadsheet last opened in March."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Check the line against the competition gate (1-160 chars)."""
    if not text:
        raise ValueError("line must not be empty")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if len(text) > 160:
        raise ValueError("line is %d characters, over the 160 limit" % len(text))
    if text.endswith("\n"):
        raise ValueError("line must not end with a trailing newline")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line with no newline characters")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("line must not contain control characters")
    for char in ("<", ">"):
        if char in text:
            raise ValueError("line must not contain HTML markup: %r" % char)
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if not text.endswith("."):
        raise ValueError("line must end with a full stop: one sentence")
    if text.count(".") != 1:
        raise ValueError("line must be a single sentence with one full stop")
    if " " not in text:
        raise ValueError("line must be a sentence, not a single word")
    return text


def main():
    text = validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt does not hold the line")
    print(text)


if __name__ == "__main__":
    main()
