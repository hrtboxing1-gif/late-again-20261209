#!/usr/bin/env python3
"""make.fun entry: "Late Again: The One-Line Excuse-Off"
(u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef).

Writes one funny excuse for arriving late -- a single sentence under
140 characters -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only. No network.
"""

import os

ENTRY = "Sorry I'm late \u2014 the elevator held a full committee meeting on floor 3 and I wasn't allowed to vote."

# The sealed gate rejects an entry that is empty or over 140 characters,
# so refuse to write one instead of shipping a bad file.
if not ENTRY.strip() or len(ENTRY) > 140:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 140")

# Second check: the bounty wants one sentence, so the line must carry
# exactly one sentence-ending mark, at the very end, and no double spaces.
if sum(ENTRY.count(c) for c in ".!?") != 1 or not ENTRY.endswith("."):
    raise SystemExit("entry must be exactly one sentence")
if "  " in ENTRY:
    raise SystemExit("entry has a double space")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to {out_path}")
