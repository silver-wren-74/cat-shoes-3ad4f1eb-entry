#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt.

The Funniest One-Line Excuse for Being Late Because Your Cat
Sat on Your Shoes (make.fun). Gate: one line, under 160
characters. Judge wants a specific, relatable detail -- the
warm shoes, the unblinking stare, the meeting being missed --
not a generic cat joke.

Drafting notes:
- "My cat sat on my shoes, so I am late." -- flat summary,
  no scene, no stakes; rejected.
- "The cat is asleep on my shoes and I legally cannot move
  her." -- relatable rule, but nobody else acts.
- Kept direction: address the boss directly, pin the sit-in
  to 7:58, and end on a threat involving the boss's own cat.
"""

import os
import sys

OUTPUT = "/output/entry.txt"
# Revision pass: "tell your cat everything" was vague. The
# concrete secret -- where the treats are hidden -- lands the
# threat, and the boss is now the one who must decide.
LINE = (
    "Boss, my cat's asleep on my shoes since 7:58 — wake her "
    "and she'll tell your cat where you hide the treats."
)


def main() -> int:
    if not 1 <= len(LINE) < 160 or "\n" in LINE:
        print(f"line out of gate: {len(LINE)} chars", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {OUTPUT}: {LINE} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
