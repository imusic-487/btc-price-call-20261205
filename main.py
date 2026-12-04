#!/usr/bin/env python3
"""Write the Bitcoin price-call entry for make.fun bounty
u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.

Deterministic, stdlib only, no network. Writes one forecast to
/output/entry.txt: a specific BTC/USD price for 21:00 WIB
(14:00 UTC) on 5 December 2026, plus brief reasoning.
"""

import os

ENTRY = (
    "BTC $53,200 at 21:00 WIB (14:00 UTC) Dec 5. Dec 3's NSA quantum "
    "warning crashed BTC to $50,855 (RSI 17.9); buyers defended $50,000 "
    "and bounced it to $54,000. With $55,500 capping the rebound, price "
    "settles midway between low and ceiling. Below "
    "$50,000 or above $55,500 voids it."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace-only"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
