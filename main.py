#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours — entry program.

Writes one Solana 24-hour low call to /output/entry.txt. The call was
grounded in live market data checked on 8 December 2026 (~21:45 WIB):
SOL $59.85, -0.7% over 24h while BTC rose 2.2%; 24h range $58.98-$61.37;
Dec 6 low $56.49; 7-day range $53.95-$73.65 (about a 17% weekly slide).
The $55.87 target is a stop-run sweep just under the $56.49 Dec 6 low:
SOL lags BTC by about 3 points on the day, so weak longs fold and the
flush tags $55.87. See CANDIDATES.md for the candidate set and the
local judging against the published judge brief.
"""

import os
import sys

ENTRY = (
    "$55.87: SOL sweeps the $56.49 Dec 6 low \u2014 BTC rallies 2.2% while "
    "SOL bleeds, so weak longs fold and the flush tags $55.87."
)


def main() -> int:
    # Gate: UTF-8 text of 1-180 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 180) or not ENTRY.strip():
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as fh:
        if fh.read() != ENTRY:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
