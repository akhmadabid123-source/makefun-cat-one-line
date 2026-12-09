"""Describe Your Cat in One Line (make.fun program/v1 entry).

Prints the one-line cat description and writes it to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
from pathlib import Path

LINE = (
    "Kopi, a one-eyed orange stray, sleeps through thunder on my warm "
    "motorbike seat, but the crinkle of a kerupuk packet brings him "
    "running for one stolen cracker."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
