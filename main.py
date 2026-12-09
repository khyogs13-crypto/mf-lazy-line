#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one original joke about being lazy to /output/entry.txt.
Deterministic: the same line every run, no randomness, no network,
no input files. Python 3.13 standard library only.
"""

import os
import sys

# The line. Written for this bounty: a likably lazy voice, one tight
# twist — the couch is a life coach whose only advice ("sit on it")
# is taken literally.
LINE = "My couch is my life coach. Its only advice is \u2018Sit on it.\u2019 Best coaching I ever got \u2014 literally."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
