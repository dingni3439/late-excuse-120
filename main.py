"""Funniest one-line excuse for being late (max 120 characters).

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints it. The line is 111 characters, inside the competition's
1-120 character gate, and a single line.
"""

import os

LINE = "My alarm quit overnight, the bus left early, and my cat hid my shoes - I arrived late but fully union-approved."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE, "line must fit the 1-120 gate on one line"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
