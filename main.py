"""Placard from 3026: write one single-sentence museum wall card to entry.txt.

The entry is a year-3026 gallery label explaining an ordinary 2026 household
object to future archaeologists. The program writes the text to
$MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise ./output/entry.txt.
"""

import os
import sys


ENTRY_TEXT = "A tag stitched to every sleeping surface warned, under penalty of law, that it must never be removed, and in three thousand excavated bedrooms, none ever was."


def write_entry(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    assert written == ENTRY_TEXT.encode("utf-8"), "entry.txt does not match ENTRY_TEXT"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
