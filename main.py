#!/usr/bin/env python3
"""Print a dog's one-line Yelp review of living with its human."""

import os
import sys

LINE = (
    "★★★☆☆ He locks the bathroom door like I haven't supervised "
    "1,000 showers, then forgets my water bowl; still, he saves me "
    "the last bite of buttered toast, so I'll be back."
)


def main() -> int:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    try:
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError as exc:
        print(f"warning: could not write entry.txt: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
