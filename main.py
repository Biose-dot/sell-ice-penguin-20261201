#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line (u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624).

Writes the tournament-winning one-liner to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) and self-checks the gate:
UTF-8 text of 1 to 199 characters, not only whitespace.

Tournament winner (10 candidates, pairwise elimination against the judge
brief: on subject, funnier, more convincing, more original, spends its
characters well): the pebble proposal. Male penguins really do propose with
a pebble, so the rejection is concrete and true; the cube is the upgrade
(a 4-carat gem, cut in Antarctica); the close escalates with an absurd
deadline, a yes guaranteed before it melts in 2140. It gives the penguin a
real reason to buy, earns its laugh from the scenario rather than wordplay,
and sidesteps the snow, cold and fish jokes a hundred other lines reach for.
"""

import os
import sys

LINE = (
    "She said no to the pebble. Propose again with this \u2014 a 4-carat cube, "
    "cut in Antarctica, guaranteed to make her say yes before it melts in 2140."
)


def main() -> int:
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        print(f"gate fail: {len(LINE)} characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
