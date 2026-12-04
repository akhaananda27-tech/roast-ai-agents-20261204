#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Print the roast line and write it to the make.fun output directory."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE = (HERE / "roast.txt").read_text(encoding="utf-8").strip()


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
