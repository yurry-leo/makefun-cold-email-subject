#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula.

Writes a fill-in-the-blank subject-line formula plus one filled
example to /output/entry.txt. Gate: under 40 words in total.
"""

import os
import sys

# The formula front-loads personalization (first name, their pain,
# their company), earns the open with proof as a percentage over a
# timeframe, and shrinks the ask to 15 minutes on a named day.
# The example fills every slot so the rhythm is copyable as-is.
MESSAGE = (
    "[First name], [pain] at [Company]? [Proof: % in days] — "
    "[15-min ask]. Example: 'Maya, churn at Acme? Cut 18% in 30 "
    "days — 15 minutes Tuesday?'"
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    words = len(line.split())
    assert words < 40, f"entry is {words} words, gate allows under 40"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
