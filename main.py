#!/usr/bin/env python3
"""Sell ice to a penguin in one line.

The pitch is a single line, at most 199 characters. This program writes
it to entry.txt inside the output directory (MAKEFUN_OUTPUT_DIR, or
/output by default) so the grader can read exactly one line.
"""

import os

# The pitch: a penguin already lives on ice, so the sale is not about cold
# -- it is about ice better than the free stuff under its feet.
LINE = (
    "You already own the coldest home on Earth, so own the ice your "
    "neighbours can't: glacier cubes that never melt, delivered to your "
    "igloo while your fish is still frozen."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader reads /output as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
