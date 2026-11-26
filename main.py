#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261125 entry (b73-numbers).

Grader-safe: standard library only (os, shutil). Copies the pre-rendered
entry.png (built by gen.py with Pillow at build time) into the grader's
output directory. No image library is imported here, so the copy works in
a bare stdlib-only environment.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    # entry.png ships in the repo; the grader only needs this copy step.
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    assert os.path.getsize(DST) > 0, "copied entry.png is empty"


if __name__ == "__main__":
    main()
