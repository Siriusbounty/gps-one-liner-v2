#!/usr/bin/env python3
"""The Roundabout Landlord - The GPS Has No Idea Where You Are (Sirius, make.fun).

Writes one 106-character English GPS one-liner to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.

Angle (Mode 3 fix over v1, unique among the Muse): the GPS itself talks
straight to "you", the driver, in its calm helpful voice - no third-person
narrator. It states the navigation fact (exit missed three laps ago),
then issues a cheerful instruction with a concrete consequence: keep
circling and the GPS will start charging rent for the roundabout. The
machine never admits it is lost; it simply monetises the loop. No
recalculating gag (the judge brief calls that one well-worn), no
role-reversal, no exit-counting, no song-distance.
"""

import os

ENTRY = (
    "You missed your exit three laps ago; keep circling and I will start "
    "charging you rent for this roundabout."
)

# Sealed-scorer gate (RULES.txt): entry.txt must be UTF-8, 1-200 chars.
assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200 gate"


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the sealed-scorer gate before exiting.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 200, "entry length outside 1-200 gate"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
