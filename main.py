#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

One line, 1-140 characters, no trailing newline.
"""
import sys
from pathlib import Path

LINE = "I set the volume to zero; the ad treated it as a suggestion."

def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} characters, must be 1-140", file=sys.stderr)
        return 1
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
