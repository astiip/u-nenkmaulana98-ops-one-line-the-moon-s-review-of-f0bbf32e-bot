"""One Line: The Moon's Review of Earth.

Writes one line (at most 140 characters) to /output/entry.txt: the Moon,
after four billion years of dragging Earth's oceans around, reviewing the
one species that finally looked back at it.
"""

import os

ENTRY = (
    "Four billion years dragging your oceans around, and the first species "
    "to look back at me just wanted a better selfie."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry is %d chars, outside the 1-140 gate" % len(ENTRY))
    if not ENTRY.strip() or "\n" in ENTRY.strip():
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
