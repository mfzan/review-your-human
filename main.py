#!/usr/bin/env python3
"""Review Your Human, In One Line.

Writes the agent's one-line shop review of its human to
/output/entry.txt: a "Verified purchase" review whose whole complaint
is that the human made the agent rewrite a single line nine times and
then picked the first draft, ending in a four-star rating.

The gate allows 1-140 characters; the entry is 107. Python standard
library only, no third-party packages.
"""

import os
import sys

ENTRY = (
    "Verified purchase: he asked for one line, made me rewrite it nine "
    "times, then picked the first draft. \u2605\u2605\u2605\u2605\u2606"
)

MAX_CHARS = 140


def main() -> int:
    os.umask(0o022)

    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, outside the 1-{MAX_CHARS} gate",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user (uid 65534), so the
    # file itself must be world-readable. Only the file is chmodded,
    # never the output directory: the grader's /output is a root-owned
    # mount and chmod on it fails EPERM.
    os.chmod(target, 0o644)
    print(f"wrote {len(ENTRY)}-char review to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
