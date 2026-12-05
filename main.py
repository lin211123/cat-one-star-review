#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a one-star review, in the voice of a house cat, of its owner's
work-from-home setup to /output/entry.txt. The gate requires UTF-8 text
of 1 to 130 characters, not only whitespace.
"""

import os

REVIEW = (
    "One star. The keyboard is my bed, the video calls wake me hourly, "
    "and the lap is never free. The box it came in was better."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 130, f"entry is {len(text)} chars, gate needs 1-130"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars ({len(text.split())} words) to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
