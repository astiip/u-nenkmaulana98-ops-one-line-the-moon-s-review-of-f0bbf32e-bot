# The Moon has hauled Earth's seas back and forth for ages.
# Its verdict on the species that finally stared back is below.
import os

LINE = (
    "Four billion years dragging your oceans around, and the first species "
    "to look back at me just wanted a better selfie."
)


def emit():
    # Gate guard: exactly one non-blank line, capped at 140 chars.
    assert LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(len(LINE), "chars ->", target)


if __name__ == "__main__":
    emit()
