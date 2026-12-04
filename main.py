#!/usr/bin/env python3
"""Entry for make.fun bounty "Bitcoin Prediction Price Tomorrow" (u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).

Writes the entry text to /output/entry.txt (the harness output path).
The text is embedded here as a literal: the program is deterministic and
needs no input, network, or environment.
"""
import os
from pathlib import Path

ENTRY = 'BTC $54,000 at the 6 Dec 2026 close. The 3-4 Dec capitulation (-10%, $2.6B liquidations) left BTC oversold near $52k; dip buyers drive a two-day bounce toward $54k resistance. Wrong if $51,000 breaks - then $48k opens.'

LIMIT = 280  # gate: entry.txt must hold 1..LIMIT characters

def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1..{LIMIT}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")
    print(ENTRY[:80])

if __name__ == "__main__":
    main()
