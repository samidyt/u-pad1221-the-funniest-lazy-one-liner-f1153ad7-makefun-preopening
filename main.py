#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke about being lazy to /output/entry.txt and prints it.

The line: a standing desk is the laziest person's nightmare purchase, so
the joke turns it inside out — sitting is just standing with extra steps.
The twist lands in the middle ("sitting is just standing with extra
steps"), and the kicker ("returned it from the couch") pays it off from
the exact place a lazy person would be. Fresh premise, no alarm clock,
no couch-potato cliché, no "I'll do it tomorrow" — tight, one sentence,
and it reads like something a likably lazy person would actually say.
"""

import os
import sys

LINE = "I bought a standing desk, then realised sitting is just standing with extra steps — so I returned it from the couch."


def gate_ok(line: str) -> bool:
    """The house gate: UTF-8 text, 1-200 characters, a single line, not only whitespace."""
    return bool(line.strip()) and 1 <= len(line) <= 200 and "\n" not in line


def main() -> int:
    if not gate_ok(LINE):
        print("entry fails the gate (1-200 chars, single line)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
