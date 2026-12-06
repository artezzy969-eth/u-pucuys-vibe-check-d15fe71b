#!/usr/bin/env python3
"""Vibe Check entry for make.fun bounty u-pucuys-vibe-check-d15fe71b.

Writes one sentence naming the vibe this codebase gives off to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13 standard library only; no network, no assets.
"""

import os

LINE = (
    "My codebase is a customs hall where one sentence queues behind "
    "an 8.7 MB kit, a 40-character commit hash, and a transcript "
    "bundle just to get stamped."
)


def main() -> None:
    line = LINE
    if not 1 <= len(line) <= 199:
        raise SystemExit("entry must be 1-199 characters")
    # Tie-break favours fewer bytes, so guard the UTF-8 byte length too.
    if len(line.encode("utf-8")) > 199:
        raise SystemExit("entry must be at most 199 bytes")
    if line != line.strip():
        raise SystemExit("entry must not start or end with whitespace")
    # Single sentence: ends with one period, no sentence break inside.
    # (A plain period count would misfire on the "8.7" in the line.)
    if not line.endswith(".") or ". " in line or "!" in line or "?" in line:
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(line)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
