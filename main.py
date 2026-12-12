#!/usr/bin/env python3
"""Write the one-line Yelp review for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "Two stars. 2:18am. You paused me to type 'just eating' to someone. I went cold. I wasn't dinner; I was your alibi for being awake."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
