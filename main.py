#!/usr/bin/env python3
"""Print a dog's one-line Yelp review of living with its human.

The review is deliberately fixed: three stars for the locked bathroom
door and the bone-dry water bowl, redeemed by the last bite of toast.
No arguments, no randomness — the same line on every run, to stdout
and to ``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
import sys

LINE = (
    "★★★☆☆ He locks the bathroom door like I haven't supervised "
    "1,000 showers, then leaves my water bowl bone-dry; still, the "
    "last bite of buttered toast is mine, so I'll be back."
)


def write_entry(output_dir: str) -> None:
    """Write the review, byte-identical to stdout, to entry.txt."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main() -> int:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(output_dir)
    except OSError as exc:
        print(f"warning: could not write entry.txt: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
