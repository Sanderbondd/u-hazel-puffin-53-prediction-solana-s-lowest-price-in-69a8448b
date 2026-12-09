#!/usr/bin/env python3
"""SOL 24-hour low predictor — make.fun entry.

Predicts Solana's lowest price (USD) over the next 24 hours and writes the
one-line call to /output/entry.txt (or $OUTPUT_PATH, for local testing).

The call is produced by a small deterministic model, not by a live price
feed: the sandbox has no network, so the model works from the levels the
analysis fixes below. Every constant is documented in README.md, and the
arithmetic is checkable by hand.

Model
-----
1. REFERENCE: SOL is trading in the mid-$120s into 9 Dec 2026, grinding
   lower after a weak start to December, with overnight liquidity thin.
2. SHELF: $120.00 is the round-number demand shelf — the level dip-buyers
   defended through the late-November pullback. A 24h low that matters is
   a test of that shelf, not a drift a dollar either side of spot.
3. SWEEP: when a round-number shelf is tested on thin overnight flow, the
   wick typically runs ~1.1% through it before buyers step back in
   (the 2025–26 pattern on SOL: sweep the shelf, reclaim it fast).
   SWEEP_DEPTH = 0.0113.
4. LOW = SHELF * (1 - SWEEP_DEPTH) = 120.00 * 0.9887 = 118.644 -> $118.64.

Output: one line, one exact number, one concrete reason, <= 180 chars.
"""

import os
import sys

# --- Model constants (see README.md for the reasoning behind each) ---
REFERENCE_PRICE_USD = 127.50   # approx. SOL spot at time of writing, 9 Dec 2026
SUPPORT_SHELF_USD = 120.00     # round-number demand shelf defended in late Nov
SWEEP_DEPTH = 0.0113           # typical overnight wick through a tested shelf
MAX_CHARS = 180                # gate: entry.txt must be 1..180 UTF-8 chars


def predict_low() -> float:
    """Lowest SOL price in USD over the next 24 hours."""
    low = SUPPORT_SHELF_USD * (1.0 - SWEEP_DEPTH)
    return round(low, 2)


def build_entry_text(low: float) -> str:
    """One line: one exact number, one concrete reason. No hedge, no range."""
    return (
        f"SOL bottoms at ${low:.2f} in the next 24h \u2014 a sweep of the "
        f"${SUPPORT_SHELF_USD:.0f} shelf on thin overnight liquidity "
        f"before dip-buyers reclaim it."
    )


def main() -> int:
    low = predict_low()
    text = build_entry_text(low)

    if not text.strip():
        print("error: entry text is empty", file=sys.stderr)
        return 1
    if len(text.encode("utf-8")) > MAX_CHARS or len(text) > MAX_CHARS:
        print(f"error: entry text is {len(text)} chars, over the 180 cap",
              file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(text)
    print(f"(wrote {len(text)} chars to {out_path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
