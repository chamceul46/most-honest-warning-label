#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Most Honest Warning Label
for Humans" (u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6).

The entry is one warning label for the box of a human being: a
single line of plain text, at most 25 words and at most 180
characters:

    Caution: after asking you to repeat yourself twice, will
    simply nod and hope it was not a question.

The program validates the label against the bounty's gate (UTF-8
text, 1 to 180 characters, not only whitespace) and writes it to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR locally,
/output in the grader).
"""

import os

ENTRY = ("Caution: after asking you to repeat yourself twice, "
         "will simply nod and hope it was not a question.")
MAX_CHARS = 180
MAX_WORDS = 25


def validate(text: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 180 characters,
    and not only whitespace. The brief also caps the label at 25
    words, so the word count is checked here too, along with a
    UTF-8 round trip and a ban on control characters, because the
    judge reads the file exactly as submitted."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, outside 1..{MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, over {MAX_WORDS}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry contains a control character")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("entry.txt on disk differs from the entry line")
    print(f"wrote {path} ({len(ENTRY)} characters)")
    print(f"entry: {ENTRY}")


if __name__ == "__main__":
    main()
