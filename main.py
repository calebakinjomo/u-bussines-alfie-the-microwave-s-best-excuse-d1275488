#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry (program/v1).

Writes one line to /output/entry.txt: the excuse the microwave gives
when the food comes out cold but the plate has been turning the whole
time. The turntable did its job; heating, it turns out, belongs to a
different department.
"""

import os

ENTRY = "I did the spinning. Heating is a different department."


def main() -> None:
    # Gate guard: one line, 1-280 chars, no trailing newline.
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(ENTRY)}")
    if "\r" in ENTRY or "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
