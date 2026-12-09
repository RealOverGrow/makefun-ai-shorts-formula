#!/usr/bin/env python3
"""Best AI Shorts Formula entry program.

Writes one compact, repeatable formula for AI Shorts (hook lock,
caption lock, retention lock, tool chain, applied beat by beat to the
example Short "I Let My AI Farm a Testnet While I Slept", and how the
three locks carry across a series) to entry.txt.

Gate (from the kit's competition.yaml / RULES.txt): the output file
must be UTF-8 text of 1 to 280 characters, not only whitespace.
This program asserts that shape before it exits.
"""

import os
import sys

# The formula: 279 characters. Every word does work.
# H = hook lock (first 2 seconds), C = caption lock,
# R = retention beat map, T = tool chain, S = series carry.
FORMULA = (
    "H0-2:06:00 alarm+wallet up, 'AI farmed while I slept-how much?' "
    "C:w-by-w Anton white, yellow $/nums, low3rd. "
    "R:2-8 02:00/03:30/05:00 1 line ea; 9 'it broke'; 12-20 fail; "
    "20-26 balance; 26-30 next Q. "
    "T:CapCut, 11Labs Adam .7, 1080x1920 30fps 1.2x. "
    "S:same alarm+style, new Q daily."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA
    # Gate: 1 to 280 characters, not only whitespace, UTF-8.
    assert isinstance(text, str) and text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
