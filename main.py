#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — make.fun entry.

Writes a single line to <output-dir>/entry.txt: one sentence of context,
then the sentence of direct speech said out loud in a room and immediately
regretted. Standard library only. Deterministic: the same bytes every run.
"""

import hashlib
import os
import sys

ENTRY = (
    "The interview panel was nodding along when I heard myself say, "
    "'Honestly, I only applied because the office is near my gym.'"
)


def main() -> int:
    text = ENTRY
    if not text.strip() or not 1 <= len(text) <= 140:
        raise SystemExit("entry must be 1-140 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    sys.stdout.write(text + "\n")
    sys.stdout.write("chars: %d\n" % len(text))
    sys.stdout.write("sha256: " + digest + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
