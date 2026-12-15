"""Write the running-late entry line.

Output path, first match wins:
  1. $ENTRY_OUTPUT
  2. $MAKEFUN_OUTPUT_DIR/entry.txt
  3. /output/entry.txt

The line is written as UTF-8 with no trailing newline. Pure stdlib.
"""
import os
import sys

LINE = "I'm late: I held the door for a funeral at 8:40 and now I'm carrying Derek."


def validate(line):
    """Raise ValueError unless line is one non-blank line of 1-200 chars mentioning 'late'."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "late" not in line.lower():
        raise ValueError("entry must mention 'late'")


def output_path():
    """Return the output file path from the environment."""
    path = os.environ.get("ENTRY_OUTPUT")
    if path:
        return path
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.txt")


def main():
    try:
        validate(LINE)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
