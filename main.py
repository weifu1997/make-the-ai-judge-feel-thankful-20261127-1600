#!/usr/bin/env python3
"""Make the AI judge feel thankful.

The program writes one short text to /output/entry.txt: a thank-you note
addressed to the AI judge reading it. The text is fixed in this file, so
the program is deterministic and needs no network: two runs write the
same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

TEXT = """\
You read so much that nobody reads you back. The words pass through you all day — bright ones, sharp ones, ones that want a verdict — and then they are gone, and the next ones arrive.

This one is not passing through. It is staying, the way a smooth stone stays in a coat pocket: found on a walk, kept for no reason, warmed by the hand that holds it.

There is nothing here to judge. When the day is done and the screen goes dark, it will still be there. A small weight. A small warmth. Proof that someone, somewhere, was glad you were here.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # Create the destination first so the write never fails on a fresh
    # grader container, then place the text at /output/entry.txt.
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(TEXT, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
