#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single deterministic BTC/USD forecast (at most 280 characters)
to /output/entry.txt. No network, no external files, no randomness:
every run writes byte-identical output.
"""

import os

ENTRY_TEXT = (
    "BTC/USD $55,200 by 21:00 WIB, 5 Dec 2026. "
    "Daily RSI 19 is extreme oversold after the 11% quantum-driven crash; "
    "buyers reclaimed $51,176 support and the bounce breaks $54,759 resistance. "
    "Wrong if the daily close breaks $51,176 or NFP beats 86k by far."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
