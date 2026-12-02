#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire - make.fun one-liner entry.

Writes the entry line to /output/entry.txt (UTF-8, 1-199 characters).
Deterministic: the same bytes on every run. Standard library only.

Entry (138 chars): a sunscreen sales pitch spoken to a vampire who must
keep his 9 a.m. job. The twist is social camouflage (nobody at the meeting
knows he died in 1897), and the punchline is a quote in the last words.

Revision: after writing, the program reads the file back and verifies the
bytes are exactly the entry - so a silent short write or a wrong encoding
fails loudly here instead of in the grader.
"""

import os
import sys

ENTRY = (
    "Nobody at your 9 a.m. meeting knows you died in 1897 \u2014 "
    "one coat of this sunscreen and you're just the new hire. "
    "'Tan? Never. Lucky genes.'"
)


def main() -> None:
    text = ENTRY
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # A 0600 entry.txt is UNREADABLE to the grader: chmod 0644 BEFORE replace.
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)
    # Read back and verify: the file must hold exactly the entry bytes.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != encoded:
        raise ValueError("entry.txt mismatch: wrote %d bytes, read %d"
                         % (len(encoded), len(written)))
    print("entry.txt: %d chars, %d bytes" % (len(text), len(encoded)))
    print(text)


if __name__ == "__main__":
    sys.exit(main())
