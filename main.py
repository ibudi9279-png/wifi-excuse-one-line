#!/usr/bin/env python3
"""Write one funny line: the Wi-Fi router's own excuse for dropping.

Candidate selection: about a dozen router-voice lines were drafted (blinking
orange light begging for a reboot, the neighbour's microwave turning calls
into dial-up, 23 devices and a smart fridge demanding updates, a router
hidden behind the TV drowning politely, a firmware update it chose death
over). Stock angles (the 'FBI Surveillance Van' network name, generic
'too many devices' complaints) were cut. The winner keeps three concrete
router specifics in one quotable breath -- 312 days of uptime, 23 devices,
one blinking light -- and lands the twist that the drop was not a failure
but the router's first day off, held together until now by spite alone.
"""

import os
import sys

LINE = (
    "I didn't drop you — I took my first day off in 312 days. "
    "You try holding 23 devices together with one blinking light and spite alone."
)


def validate(line: str) -> None:
    """Exit 1 if the line would fail the gate: 1-200 chars, one line, non-blank."""
    if not line.strip():
        sys.exit(1)
    if len(line) > 200:
        sys.exit(1)
    if "\n" in line or "\r" in line:
        sys.exit(1)
    if line != line.strip() or "http" in line:
        sys.exit(1)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
