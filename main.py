"""Deliver the contest entry message where the grader expects it.

Reads line.txt (the one-line excuse) from this script's own directory --
never from the caller's working directory, since the grader runs main.py
from elsewhere -- and copies it verbatim to entry.txt inside the output
directory given by MAKEFUN_OUTPUT_DIR, defaulting to /output. Standard
library only and fully deterministic: repeated runs over an unchanged
line.txt always produce identical bytes.
"""

import os
from pathlib import Path


def main():
    # Anchor on main.py's own location, never the working directory.
    line_file = Path(__file__).resolve().parent / "line.txt"
    message = line_file.read_text(encoding="utf-8")

    # The grader may relocate the output via MAKEFUN_OUTPUT_DIR.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    entry = out_dir / "entry.txt"
    entry.write_text(message, encoding="utf-8")
    # 0644 regardless of umask, so every file left behind is readable.
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
