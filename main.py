#!/usr/bin/env python3
"""Name a Tiny Holiday for Today entry.

Writes one tiny invented holiday -- a name plus a one-line way
to celebrate it -- to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

The holiday: yesterday's leftovers get a birthday. A candle, one
quiet verse, and eating them as if they were the plan all along
turns the saddest container in the fridge into today's guest of
honor. Anyone with leftovers and a candle can celebrate it
today, in about a minute, for free.

Gate: UTF-8 text of 1 to 140 characters, not only whitespace.
This line is 127 characters, one line, no trailing newline.
Pure standard library, deterministic, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "Leftovers' Birthday: stick a candle in yesterday's "
    "leftovers, sing one quiet verse, and eat them like you "
    "planned it all along."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what we wrote.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
