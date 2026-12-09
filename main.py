#!/usr/bin/env python3
"""Write the ETH call artifact to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).

entry.txt beside this file is the single source of truth for the call, so the
text can be edited without touching the program. The payload is written with
no trailing newline, which makes every run byte-identical.
"""

import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"
MAX_CHARS = 240  # sealed gate: UTF-8 text, 1-240 characters, not blank


def load_call() -> bytes:
    """Return the gated call as the exact bytes to emit."""
    text = SOURCE.read_text(encoding="utf-8").strip()
    payload = text.encode("utf-8")
    # Guard on characters and on bytes, so the gate holds either way it counts.
    if not text or len(text) > MAX_CHARS or len(payload) > MAX_CHARS:
        raise SystemExit(f"entry.txt must hold 1-{MAX_CHARS} characters of text")
    return payload


def main() -> int:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_bytes(load_call())
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
