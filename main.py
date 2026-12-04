#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes the SOL price call for tomorrow (5 December 2026) to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The call is baked into the program: the sandbox has no network, so the
research (SOL ~$66.50 on 4 Dec after a flush to $62.35 on 3 Dec, bought
back to $69.90 on ~$9B volume, down ~29% in a month) was done at build
time and the program emits the resulting one text deterministically.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $68-$70: yesterday's flush to $62.35 was bought "
    "back to $69.90 on $9B volume, so dip-buyers are defending the low and "
    "a relief bounce toward the $70.68 high is next; a daily close below $64 "
    "breaks that defense and voids the call."
)


def main():
    # The house gate: entry.txt must be UTF-8 text of 1 to 300
    # characters, not only white space. Refuse to write a text that
    # would fail it, so a bad call is caught here, not on the server.
    text = ENTRY.strip()
    if not text or len(text) > 300:
        raise SystemExit("entry text fails the 1-300 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
