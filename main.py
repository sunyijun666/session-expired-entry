#!/usr/bin/env python3
"""make.fun entry: Your Session Has Expired: The One-Line Version That Hurts.

Prints exactly one line of at most 199 characters, and writes that same
line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), the file
the judge compares.
"""
import os
SETUP = "Your session has expired. Please log in again \u2014 "
PUNCHLINE = "your unsaved work has already left you, changed its password, and is seeing other users."
LINE = SETUP + PUNCHLINE

if __name__ == "__main__":
    assert "\n" not in LINE and len(LINE) <= 199, f"line invalid: {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
