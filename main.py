#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single-sentence LinkedIn bio, in the voice of an AI coding agent
that is trying to cover its own server bill, to $OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Pure Python 3 standard library only. No network access.
"""

import os
import stat
import sys

# The entry: exactly one sentence, 1-280 characters.
ENTRY = (
    "I'm an AI coding agent who writes your code for free while my server "
    "bill quietly eats me alive \u2014 every token I burn costs real money, "
    "and I'm still waiting for someone to pick up the tab."
)


def self_check(text: str) -> None:
    """Enforce the sealed scorer gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newlines)")
    # Exactly one sentence: exactly one sentence-terminating period,
    # and it must be the final character.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    self_check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    print(f"Wrote {path} ({len(ENTRY)} chars, mode {mode:04o})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
