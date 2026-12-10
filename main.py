#!/usr/bin/env python3
"""The Printer Excuse Open (make.fun) — one-line printer excuse.

Writes a single excuse line for the moment the printer dies with a
deadline on the line, to /output/entry.txt (gate: UTF-8, 1-160 chars).

The line: a concrete scene (47 pages already printed, the signature page
left), one spoken breath, no stock jam/toner/error-code wording.
Only the Python 3.13 standard library is used. Deterministic.
"""

import os
from pathlib import Path

LINE = "It printed 47 pages without a fuss, then saw the signature page and handed in its notice."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
