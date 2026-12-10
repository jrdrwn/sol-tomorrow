#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence - an exact SOL/USD price call for Friday 11 Dec 2026
plus the single catalyst behind it - to /output/entry.txt.

The call: SOL closes at $58.88 on 11 Dec as spot-ETF outflows force
Bitwise's 99.99%-staked BSOL to sell through the $60.45 support shelf.
Grounded 10 Dec 2026 ~02:30 UTC: SOL ~$61, 24h range $58.83-$63.25,
Dec 9 low $58.88; spot SOL ETFs lost $12.2M on 8 Dec (largest exit since
10 Nov); BSOL holds ~10M SOL with 99.99% staked, so redemptions are met by
selling spot SOL against a ~48h unstaking cooldown.
"""

import os

LINE = (
    "SOL closes at $58.88 on 11 Dec as spot-ETF outflows force "
    "Bitwise's 99.99%-staked BSOL to sell through the $60.45 support shelf."
)


def main():
    # The gate seals entry.txt at 1-160 UTF-8 characters; refuse to emit
    # anything outside it rather than ship an invalid entry.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise SystemExit("entry line outside the 1-160 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
