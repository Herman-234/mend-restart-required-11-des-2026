"""Restart Required to Update: The Honest One-Line Popup.

Entry for the make.fun bounty — one brutally honest popup line.
Writes the line to /output/entry.txt (UTF-8, single line, 159 chars).
"""

import os

LINE = "Restart required now: 40 tabs, one unsaved resignation letter, 6 hours of edits since your last save at 11:58 \u2014 the patch renames a folder you will never open."


def main() -> None:
    # Gate: exactly one line, 1-199 chars, no trailing blank lines.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
