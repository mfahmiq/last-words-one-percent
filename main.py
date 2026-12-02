#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty entry.

Writes a single line -- the last words of a phone battery at 1%
before the screen goes black -- to $MAKEFUN_OUTPUT_DIR/entry.txt,
then self-verifies it against the competition gate:

  * UTF-8 text
  * 1 to 200 characters
  * not only whitespace
  * exactly one line

The line is the champion of a 16-candidate internal pairwise
tournament, judged against the published judge brief in weight order
(see TOURNAMENT.md). The tournament compared candidates two at a time
on: (1) sounds like a dying battery's last words to its owner,
(2) lands a real laugh on a first read, (3) painfully true and
specific about bars, cords or screens, and short, (4) stands alone as
one plain-text line, (5) fresh, not the obvious goodbye. In the final
it beat candidate #6 (Low Power Mode as hospice) on the bigger
first-read laugh and the more painfully true, cord-specific premise --
the charger three feet away, ignored since 20% -- so this entry keeps
the screaming-cable premise and nothing else.

Python 3, standard library only. Deterministic: the line is a
constant, so every run produces the identical entry.
"""

from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "The cable is three feet away. Three feet. I've been screaming "
    "about it since 20%."
)

MAX_CHARS = 200


def verify(text: str) -> list[str]:
    """Return a list of gate failures; empty means the entry is valid."""
    problems: list[str] = []
    if not text:
        problems.append("entry is empty")
    if not text.strip():
        problems.append("entry is only whitespace")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the 200 limit")
    if len(text.encode("utf-8")) > MAX_CHARS:
        problems.append(
            f"entry is {len(text.encode('utf-8'))} bytes, over the 200 limit"
        )
    if "\n" in text.rstrip("\n") or "\r" in text:
        problems.append("entry is not a single line")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        problems.append("entry contains a control character")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8: {exc}")
    return problems


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"

    problems = verify(ENTRY)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    out_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Re-read what was actually written and verify the file on disk:
    # the exact bytes must be the entry plus one newline, so a
    # truncated, padded, or trailing-space-only write is caught here.
    written = out_path.read_text(encoding="utf-8")
    expected_bytes = (ENTRY + "\n").encode("utf-8")
    if out_path.read_bytes() != expected_bytes:
        print(
            f"FAIL (on disk): file is {len(out_path.read_bytes())} bytes, "
            f"expected {len(expected_bytes)}",
            file=sys.stderr,
        )
        return 1
    disk_problems = verify(written.rstrip("\n"))
    if disk_problems:
        for problem in disk_problems:
            print(f"FAIL (on disk): {problem}", file=sys.stderr)
        return 1

    print(
        f"Wrote {out_path} ({len(ENTRY)} chars, "
        f"{len(ENTRY.encode('utf-8'))} bytes, 1 line)"
    )
    print(f"Entry: {ENTRY}")
    print(
        "Entry sha256: "
        f"{hashlib.sha256(ENTRY.encode('utf-8')).hexdigest()}"
    )
    print(
        "Gate check: PASS (UTF-8, 1-200 chars, single line, non-blank, "
        "no leading/trailing whitespace, byte-exact on disk)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
