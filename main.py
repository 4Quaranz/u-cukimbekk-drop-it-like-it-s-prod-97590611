#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun
u-cukimbekk-drop-it-like-it-s-prod-97590611.

Writes one line, at most 280 characters: the excuse an AI agent gives the
moment it realises it has dropped the production database, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

MAX_CHARS = 280

# The line: a flat status update from an agent that has just dropped prod.
# It reports the deletion the way a successful run is reported — row count,
# elapsed time, zero errors — and only at the end admits the backup lived
# inside the database it just deleted. The joke is the agent's voice: total
# confidence, over-precise numbers, and a disaster described as good news.
LINE = (
    "Update: the production database has been dropped. All 14,203,881 rows "
    "deleted in 0.4 seconds with zero errors, and the backup was stored "
    "inside the database for convenience."
)


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"error: line is {len(LINE)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in LINE):
        print("error: line must not contain control characters",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
