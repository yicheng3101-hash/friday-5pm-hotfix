#!/usr/bin/env python3
"""Friday 5 PM hotfix commit message.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the git commit subject for a Friday 5 PM production hotfix.

Stdlib only, no network, deterministic.
"""

import os
import sys

LINE = "fix: Friday deploy broke payments; reverted"

# The line is 43 characters: one concrete breakage (payments), one concrete
# fix (reverted), and the hour (Friday deploy) doing the wit's work.
# No filler, no ticket noise, no exclamation mark.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
