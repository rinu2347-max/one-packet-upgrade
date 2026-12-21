#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun text entry.

Bounty slug: u-bryanphan-one-packet-one-genius-upgrade-2ed9c040
Reads entry.txt next to this script, validates it is exactly one line of
at most 120 characters encoded as UTF-8, writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), then reads the
written file back and validates it again byte-for-byte.
"""

import os
import re
import sys
import unicodedata
from pathlib import Path

MAX_CHARS = 120
ENTRY_NAME = "entry.txt"


def validate(raw: bytes, source: str) -> str:
    """Return the entry text (without trailing newline) or raise ValueError."""
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{source}: not valid UTF-8 ({exc})") from exc

    # Allow exactly one trailing newline; no other line breaks anywhere.
    body = text[:-1] if text.endswith("\n") else text
    if "\n" in body or "\r" in body:
        raise ValueError(f"{source}: entry must be exactly one line")
    if not body.strip():
        raise ValueError(f"{source}: entry is empty")
    if len(body) > MAX_CHARS:
        raise ValueError(
            f"{source}: entry is {len(body)} characters, max is {MAX_CHARS}"
        )
    if body != body.strip():
        raise ValueError(f"{source}: entry has leading/trailing whitespace")
    if "\t" in body:
        raise ValueError(f"{source}: entry must not contain tabs")
    for ch in body:
        cat = unicodedata.category(ch)
        if cat.startswith("C"):
            raise ValueError(
                f"{source}: entry contains control character U+{ord(ch):04X}"
            )
        # Emoji / pictographs live in So (Symbol, other) plus a few ranges
        # (regional indicators, dingbats, misc symbols). Plain text only.
        if cat == "So" or 0x1F000 <= ord(ch) <= 0x1FAFF or 0x2600 <= ord(ch) <= 0x27BF:
            raise ValueError(f"{source}: entry must not contain emoji ({ch!r})")
    if re.search(r"https?://|www\.|\b[\w-]+\.(?:com|net|org|io|fun|co|id)\b", body, re.I):
        raise ValueError(f"{source}: entry must not contain links/URLs")
    if "@" in body or "#" in body:
        raise ValueError(f"{source}: entry must not contain @mentions or #hashtags")
    return body


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / ENTRY_NAME
    if not src.is_file():
        print(f"error: {src} not found", file=sys.stderr)
        return 1

    raw = src.read_bytes()
    try:
        entry = validate(raw, str(src))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / ENTRY_NAME
    payload = (entry + "\n").encode("utf-8")
    out_path.write_bytes(payload)

    # Readback validation: the file on disk must match exactly.
    written = out_path.read_bytes()
    try:
        readback = validate(written, str(out_path))
    except ValueError as exc:
        print(f"error: readback failed: {exc}", file=sys.stderr)
        return 1
    if written != payload or readback != entry:
        print("error: readback mismatch", file=sys.stderr)
        return 1

    print(f"OK ({len(entry)}/{MAX_CHARS} chars): {entry}")
    print(f"written to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
