"""Late Line, Big Laugh -- one funny excuse for being late to work.

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The line is 95 characters, one line, UTF-8, inside the 1-140 gate.
"""

import os
from pathlib import Path

LINE = "The train stopped for a swan on the tracks, and the swan stared at us like we were trespassing."


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
