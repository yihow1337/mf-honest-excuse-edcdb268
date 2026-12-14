#!/usr/bin/env python3
"""The Honest Excuse: write one line of excuse to <output dir>/entry.txt.

The line is a constant and the newline is written explicitly, so every run
produces byte-identical output. It mirrors entry.txt in this repository.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "I'm going to miss Friday. Every time I sat down to actually start it, "
    "someone asked me how it was going. And every time, I was relieved."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes((EXCUSE + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
