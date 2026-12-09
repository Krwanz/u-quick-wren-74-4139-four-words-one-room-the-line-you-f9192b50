#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (at most 140 characters) to /output/entry.txt:
one sentence of context, then a line of direct speech said out loud
in a room and immediately regretted. Deterministic: no clock, no
randomness, no network, standard library only.
"""

import os

ENTRY = (
    "Our new manager walked in mid-rant. "
    '"\u2014which is why we should fire half the\u2014 '
    "oh. Hi. I didn't see you there.\""
)

OUTPUT_PATH = "/output/entry.txt"


def validated_entry(text: str) -> str:
    """Fail fast if the line would not pass the bounty gate."""
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(validated_entry(ENTRY))


if __name__ == "__main__":
    main()
