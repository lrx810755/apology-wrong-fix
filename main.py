"""make.fun entry: The Apology After the Wrong Fix.

Writes the entry line to entry.txt.
"""

import os
from pathlib import Path

# The one-line apology: 129 characters, within the 1-200 character limit.
# Verified run: entry.txt is exactly 131 bytes, no trailing newline.
LINE = 'Sorry — I fixed the wrong bug with total confidence and shipped it. The bug I was supposed to fix has just sent a thank-you note.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
