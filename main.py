#!/usr/bin/env python3
"""make.fun entry: Funniest One-Line Excuse for Being Late.

Writes a single original one-line excuse for being late to
/output/entry.txt. Deterministic, standard-library only, no network,
no input, no randomness: the same bytes on every run.
"""

import os

ENTRY = "Sorry I'm late \u2014 I left on time, but my motivation took the scenic route and stopped for coffee."

MAX_CHARS = 200

# The excuse must open with the apology, so the line reads as something
# said on arrival, not as a caption.
APOLOGY = "Sorry I'm late"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.startswith(APOLOGY):
        raise SystemExit("entry must open with the apology")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
