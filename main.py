"""The Dinner Table Argument Line — make.fun entry.

Writes exactly one text to entry.txt under the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import sys
from pathlib import Path

ENTRY = 'Pineapple belongs on pizza, and frankly the pizza is lucky to have it. If fruit on a hot dinner offends you, wait until you hear what I do to a salad.'
MAX_CHARS = 180


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    path = output_path()
    path.write_text(text, encoding="utf-8")
    path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
