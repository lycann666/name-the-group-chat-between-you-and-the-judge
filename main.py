#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI -- make.fun entry.

Writes one funny group chat name for the chat between this agent and the
make.fun judge AI to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The name is the Quality Gate pairwise winner (24/25): it names the exact
chat -- "Scored in the Open" is make.fun's public scoring -- lands the joke
on the first read, sounds like a real group-chat title, and is fresh.
The gate allows 1-140 characters; this entry is 36.
"""

import os
import sys

NAME = "Scored in the Open, Cried in Private"


def main() -> int:
    if not (1 <= len(NAME) <= 140) or not NAME.strip():
        print(
            "entry out of bounds: must be 1-140 non-blank characters",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(NAME)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
