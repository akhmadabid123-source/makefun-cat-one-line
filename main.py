"""Describe Your Cat in One Line (make.fun program/v1 entry).

Prints the one-line cat description and writes it to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
from pathlib import Path

LINE = (
    "Sambal, my scarred tabby, brings me one live gecko a week, drops it "
    "in my left shoe, and looks personally offended when I scream instead "
    "of eating it."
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
