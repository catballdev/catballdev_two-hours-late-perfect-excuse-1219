"""Write the contest entry message where the grader looks for it.

Reads line.txt (the one-line excuse) from this file's own directory,
never from the caller's working directory, then copies it byte for byte
to entry.txt inside MAKEFUN_OUTPUT_DIR, or /output when that variable is
unset. Standard library only and fully deterministic: repeated runs over
an unchanged line.txt always produce identical output files.
"""

import os
from pathlib import Path

# Anchor on main.py's own location, never on the working directory: the
# grader may run this file from a completely different cwd.
LINE_FILE = Path(__file__).resolve().parent / "line.txt"


def output_dir():
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR if set, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    entry = destination / "entry.txt"
    entry.write_text(LINE_FILE.read_text(encoding="utf-8"), encoding="utf-8")
    # 0644 so every file we leave behind is readable by everyone.
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
