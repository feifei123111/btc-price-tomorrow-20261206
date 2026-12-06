#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Candidates considered (round 1). The brief: one exact BTC price in USD for the Binance BTC/USDT daily close at 00:00 UTC 2026-12-07, plus one sentence of concrete reasoning; max 280 chars.
Fresh anchor at build time (2026-12-06 00:28 UTC): CoinGecko $43,192, Coinbase spot $43,223, 24h -4.4%; BTC broke below $50k on Dec 4 and below $45k on Dec 5.
Chosen line (134 chars):
  "$42,400 — the $45,000 floor broke and cascading liquidations are dragging price toward the $42k shelf, with no buyers stepping in yet."
"""

import os

ENTRY = "$42,400 — the $45,000 floor broke and cascading liquidations are dragging price toward the $42k shelf, with no buyers stepping in yet."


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
