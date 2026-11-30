#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes a single-line excuse for skipping a meeting to
/output/entry.txt (or ./output/entry.txt when run locally).
Standard library only; no network, no clock, no randomness.
"""

import os
import sys

# The excuse has two beats: the setup (where the Wi-Fi works now), then
# the refusal (where this call is definitely NOT happening).
SETUP = "Can't make the meeting \u2014 my Wi-Fi only works in the bathroom now, "
REFUSAL = "and I'm not taking this call from the toilet."

ENTRY = SETUP + REFUSAL


def main() -> int:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
