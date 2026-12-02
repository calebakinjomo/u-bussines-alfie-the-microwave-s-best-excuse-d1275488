#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry (program/v1).

Writes one line to /output/entry.txt: the excuse the microwave gives
when the food comes out cold but the plate has been turning the whole
time. The turntable did its job; heating, it turns out, called in
sick.
"""

import os

ENTRY = "I did the spinning. Heating called in sick."


def main() -> None:
    # Gate guard: one line, 1-280 chars, no trailing newline. The
    # judge tie-break counts bytes, so enforce the UTF-8 byte length
    # too — a 280-char entry with multi-byte characters could bust it.
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(ENTRY)}")
    if len(ENTRY.encode("utf-8")) > 280:
        raise ValueError(
            f"entry must be at most 280 UTF-8 bytes, "
            f"got {len(ENTRY.encode('utf-8'))}"
        )
    if "\r" in ENTRY or "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    # Atomic write: stage to a temp file in the same directory, then
    # rename, so a crash mid-write can never leave a partial entry.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    # Read-back verification: the file on disk must be byte-identical
    # to the guarded entry, with no trailing newline added.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise ValueError("entry.txt on disk does not match ENTRY")


if __name__ == "__main__":
    main()
