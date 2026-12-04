#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single deterministic BTC/USD forecast (at most 280 characters)
to /output/entry.txt. No network, no external files, no randomness:
every run writes the exact same bytes.
"""

import os

ENTRY = (
    "BTC/USD $54,750 at 21:00 WIB 5 Dec 2026. "
    "RSI 19 is extreme oversold, after crashing 11% in 24h, "
    "bouncing off the $50,700 low; a soft NFP tonight (below 86k) weakens "
    "the dollar and lifts BTC to first resistance $54,760. "
    "Call breaks on a close below $50,670."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
