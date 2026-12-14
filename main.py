#!/usr/bin/env python3
"""The Chipped Plate Seasons It.

Writes one home recipe line (a named dish and the one trick that makes
it taste like home) to /output/entry.txt. Stdlib only, no network, no
model calls. Deterministic: every run writes the exact same bytes.
"""

import os
import sys

LINE = (
    "Mum's nasi goreng: cold rice pressed flat in a shallot-sizzling wok, "
    "untouched 90 seconds, till kecap caramelises into crisp edges under "
    "a lacy fried egg\u2014Dad swears the chipped plate seasons it."
)


def main() -> int:
    # Gate guard: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("gate guard: line must be 1-200 chars of text")
    if len(sys.argv) > 1:
        out_path = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    else:
        out_path = "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
