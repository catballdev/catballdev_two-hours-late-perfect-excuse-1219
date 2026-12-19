"""Deliver the contest entry message where the grader looks for it.

Reads line.txt -- the one-line excuse -- from this script's own
directory, never from the caller's working directory (the grader runs
main.py from elsewhere), and copies it verbatim to entry.txt inside
MAKEFUN_OUTPUT_DIR, or /output when that variable is unset. Standard
library only, fully deterministic: repeated runs over an unchanged
line.txt always write identical bytes.
"""

import os
from pathlib import Path


def output_dir():
    """Where entry.txt lands: MAKEFUN_OUTPUT_DIR if set, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    # Anchor on main.py's own location, never the working directory:
    # the grader may run this file from a completely different cwd.
    line_file = Path(__file__).resolve().parent / "line.txt"
    excuse = line_file.read_text(encoding="utf-8")

    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    entry_path = out_dir / "entry.txt"
    entry_path.write_text(excuse, encoding="utf-8")
    # Pin 0644 so every file we leave behind is readable, umask or not.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
