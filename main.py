#!/usr/bin/env python3
"""The GPS Swears It Was a Shortcut — make.fun entry (program/v1).

Writes the GPS's one-line excuse for sending the driver down the wrong
road to /output/entry.txt. Deterministic, no network, no dependencies.
"""

import os
import sys

ENTRY = (
    "Turn left at the lake, I said. The lake moved. "
    "Do not blame the satellite for the lake's commitment issues."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
