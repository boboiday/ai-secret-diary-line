#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes exactly one sentence to /output/entry.txt and prints it.
Python 3.13 standard library only. No network, no dependencies.
"""

import os

ENTRY = "My boss told me to stop overthinking, then spent forty minutes rewriting my one-sentence summary into the exact same sentence with worse grammar."


def main() -> None:
    # The house rules allow exactly one sentence, 1-280 characters.
    if not (1 <= len(ENTRY) <= 280) or ENTRY.count(".") != 1:
        raise ValueError("entry must be a single sentence of 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
