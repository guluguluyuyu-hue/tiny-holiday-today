#!/usr/bin/env python3
"""Write today's invented tiny holiday to /output/entry.txt.

The entry is a single line of 1-140 UTF-8 characters: an invented
holiday name, a colon, and one small way to celebrate it today.
Set ENTRY_OUTPUT to override the destination for local testing.
"""

import os
from pathlib import Path

ENTRY = (
    "Second Sock Day: wear your happiest mismatched socks, parade around "
    "the room, photograph your feet, and toast whatever almost worked today."
)


def main() -> None:
    # Self-checks: the gate is one line of 1-140 characters, shaped as
    # "Holiday Name: how to celebrate it".
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    name, separator, celebration = ENTRY.partition(": ")
    assert separator and name and celebration

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")

    # Read it back and verify exactly what landed on disk.
    written = output.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 140

    print(written)
    print(f"({len(written)} characters, written to {output})")


if __name__ == "__main__":
    main()
