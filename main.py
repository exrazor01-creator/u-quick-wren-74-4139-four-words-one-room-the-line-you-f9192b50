#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry to /output/entry.txt: at most one sentence of context,
then one line of direct speech a person said out loud in a room and
immediately regretted. The whole file must be 1-140 characters.

Pure standard library.
"""

import os

# The entry: context sentence, then the quoted line, exactly as submitted.
# 100 characters total, well inside the 140-character gate.
ENTRY = (
    'My boss walked in mid-sentence. '
    '"Sorry, I thought this was the meeting where we complain about you."'
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    # The line itself must be quoted direct speech: exactly one pair of
    # double quotes, holding the sentence that was said out loud.
    if text.count('"') != 2 or not text.endswith('."'):
        raise SystemExit("entry must end with one quoted line of speech")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("round-trip check failed: file differs from entry")
    print(text)
    print(f"({len(text)} characters -> {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
