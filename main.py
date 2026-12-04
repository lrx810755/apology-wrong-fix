"""The Apology After the Wrong Fix — a one-line apology.

The program writes the entry line to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "Sorry — I fixed the wrong bug with total confidence and shipped it. The bug I was supposed to fix has just sent a thank-you note."
# 129 characters, 131 bytes in UTF-8; the brief allows 1-200.


def write_entry() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
