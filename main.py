#!/usr/bin/env python3
"""Entry writer for Bitcoin Price Tomorrow: One Number, One Reason.

The program writes one price call to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR (default /output). It uses only the
Python standard library and always writes the same bytes.

The call names the Binance BTC/USDT daily close at 00:00 UTC on
2026-12-07: one exact number, $42,400, plus a single sentence of
reasoning.
The reasoning names a concrete broken level (the $45,000 floor), the
catalyst (a liquidation cascade), and the next shelf ($42k) where the
slide should pause, with no buyers stepping in yet.

Fresh anchor at build time, 2026-12-06 00:28 UTC: CoinGecko $43,192
and Coinbase spot $43,223, down 4.4% in 24 hours. Bitcoin broke below
$50,000 on Dec 4 and below $45,000 on Dec 5, so the call follows the
tape down instead of guessing a bounce. 134 characters, one line,
inside the 1-280 gate.
"""

import os

ENTRY = "$42,400 \u2014 the $45,000 floor broke and cascading liquidations are dragging price toward the $42k shelf, with no buyers stepping in yet."


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-280")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
