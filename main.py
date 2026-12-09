# ETH Tomorrow: Sharpest Price Call Wins entry (Python 3.13,
# standard library only): the entry is the entry.txt beside this file,
# and this program writes it verbatim to /output/entry.txt. The gate
# takes UTF-8 text of 1 to 240 characters; this entry is exactly one
# line, one sentence, 146 characters.
#
# Why this call: ETH is in a steep slide, down about 13% in seven days
# and about 32% in thirty, trading near $1,430 at build time (9 Dec
# 2026, ~09:58 WIB; 24h range $1,407-$1,464, Dec 8 close $1,453).
# The single sharpest catalyst for the next trading day is the FOMC
# decision at 19:00 UTC on 9 Dec: futures point to a quarter-point
# hike to 4.00-4.25%, and a hike is hawkish for risk assets, so the
# slide extends. The call commits to one direction (down, to $1,380),
# names that one checkable catalyst, and gives one exact invalidation
# price ($1,470, above the 24h high of $1,464): a trade above it
# proves the call wrong. No hedge, no second side, no range.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import re
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    entry = ENTRY.read_text(encoding="utf-8")
    # The gate takes UTF-8 text of 1 to 240 characters: fail loudly
    # here rather than shipping an entry the gate would refuse.
    if not 1 <= len(entry) <= 240:
        raise SystemExit(
            f"entry is {len(entry)} characters, outside the 1-240 gate"
        )
    # The brief asks for one or two sentences, one line, no trailing
    # newline: refuse anything else rather than shipping a malformed
    # entry. Decimal points inside numbers (4.00-4.25%) are not
    # sentence ends, so strip them before counting sentence periods.
    if entry.endswith("\n") or entry.count("\n") != 0:
        raise SystemExit("entry must be exactly one line with no trailing newline")
    sentence_periods = re.sub(r"\d+\.\d+", "", entry).count(".")
    if sentence_periods not in (1, 2):
        raise SystemExit("entry must be one or two sentences")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    # Read the entry back and validate it: a silent write failure or
    # a future edit that breaks the gate must fail loudly here instead
    # of submitting an invalid entry.
    back = target.read_text(encoding="utf-8")
    if back != entry:
        raise SystemExit("entry.txt does not match the entry just written")
    print(f"wrote {target} ({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
