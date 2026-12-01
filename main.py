#!/usr/bin/env python3
"""Write the one-line pitch to the output directory.

Reads entry.txt beside this script, validates it against the gate
(UTF-8, 1-200 characters, single line, not only whitespace), and
writes it plus a trailing newline to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        print(f"error: source file missing: {source}", file=sys.stderr)
        return 1

    # Fail cleanly (no traceback) if entry.txt is unreadable or not
    # valid UTF-8, so the gate verdict is always a clear error line.
    try:
        text = source.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read entry.txt as UTF-8: {exc}", file=sys.stderr)
        return 1
    line = text.strip()
    if not line:
        print("error: entry.txt is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry.txt must be a single line", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"error: entry.txt is {len(line)} characters, over the 200 limit", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
