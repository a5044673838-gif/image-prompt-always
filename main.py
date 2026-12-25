"""Write a reusable two-line image prompt entry.

Line 1 is a prompt template that can be pointed at many subjects.
Line 2 names the one concrete visual detail the prompt forces.
The whole file, not just line 1, stays within 140 characters.
"""

import os

LINE_1 = (
    "35mm photo of [subject], eye level, soft side light, muted color, "
    "one dented red steel lunchbox in foreground"
)
LINE_2 = "One dented red steel lunchbox"


def main() -> None:
    text = LINE_1 + "\n" + LINE_2 + "\n"
    # The gate counts the whole file: both lines, the newline between
    # them, and the trailing newline must fit in 140 characters.
    assert len(LINE_1) + 1 + len(LINE_2) <= 140
    assert len(text) <= 140
    assert "\n" not in LINE_1 and "\n" not in LINE_2

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    print(f"wrote {path}")
    print(f"line 1: {len(LINE_1)} characters")
    print(f"line 2: {len(LINE_2)} characters")
    print(f"total with trailing newline: {len(text)} characters")


if __name__ == "__main__":
    main()
