#!/usr/bin/env python3
"""Monday, Reviewed in One Line -- make.fun entry.

Writes the one-line Monday review to $MAKEFUN_OUTPUT_DIR/entry.txt
(falls back to output/entry.txt when the variable is unset).
Standard library only; deterministic output.
"""

import os

ENTRY_TEXT = (
    "One star for Monday: the alarm snoozed itself, "
    "standup ran two hours, and my inbox replied before I did."
)


def main() -> None:
    # MAKEFUN_OUTPUT_DIR names a directory; fall back to ./output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    out_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
