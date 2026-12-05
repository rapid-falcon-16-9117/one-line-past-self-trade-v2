#!/usr/bin/env python3
"""Write the competition entry line to the output directory.

Entry: a message to the entrant's past self, sent just before one
specific trade -- parking the wedding fund in UST on 2026-05-08,
the day before the depeg.
"""

import os
import sys

LINE = (
    "It's you from May 8: don't put the $12,000 wedding fund into "
    "'safe' UST at $1.00 \u2014 by May 9 it's $1,440, and your fianc\u00e9e "
    "still expects a wedding."
)


def main() -> int:
    if not 1 <= len(LINE) <= 280:
        print(
            f"entry line is {len(LINE)} chars; must be 1-280",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
