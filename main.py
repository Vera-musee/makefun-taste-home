#!/usr/bin/env python3
"""Write the one-line entry to $OUTPUT_DIR/entry.txt (default /output)."""
import os
import sys
from pathlib import Path

LINE = "Mom's tomato-egg stir-fry tastes like home only if you salt the tomatoes first and let them weep into the pan before the eggs go in."
MAX_CHARS = 140


def main() -> int:
    if "\n" in LINE or not LINE.endswith("."):
        print("entry must be one complete line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"entry too long: {len(LINE)} > {MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
