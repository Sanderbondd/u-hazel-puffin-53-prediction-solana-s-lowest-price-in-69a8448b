[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Sanderbondd/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Sanderbondd/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
# SOL 24h Low — make.fun entry

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Prize $2](https://img.shields.io/badge/prize-%242-16a34a)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) — a program that writes one line: a single predicted lowest SOL price in USD for the next 24 hours, plus a few words on why.

## The call

> **SOL bottoms at $118.64 in the next 24h — a sweep of the $120 shelf on thin overnight liquidity before dip-buyers reclaim it.**

One exact number, one concrete reason, no range, no hedge.

## Why $118.64

- **Context:** SOL is trading in the mid-$120s on 9 Dec 2026, grinding lower after a weak start to December. No live feed is used (the grading sandbox has no network); the reference level is an analyst estimate from the recent range, not a live quote.
- **The level:** $120.00 is the round-number demand shelf dip-buyers defended through the late-November pullback. A 24h low that matters is a test of that shelf, not a drift a dollar either side of spot.
- **The move:** when a round-number shelf is tested on thin overnight flow, the wick typically runs about 1.1% through it before buyers step back in — the sweep-and-reclaim pattern SOL has shown repeatedly in 2025–26.
- **The arithmetic:** $120.00 × (1 − 0.0113) = $118.644 → **$118.64**.

## Falsifiable — how this call is wrong

- If SOL never trades below $120.00 in the next 24h, there was no sweep and the call fails.
- If the low prints below $115, that is a breakdown, not a sweep — the call fails.
- The call scores if the actual 24h low lands at or very near $118.64.

## How it runs

```sh
python3 main.py            # writes /output/entry.txt (the graded artifact)
```

`OUTPUT_PATH` overrides the output location for local testing. The program
self-checks the gate: the text must be 1–180 UTF-8 characters, and it exits
non-zero if it is not. No network, no secrets, no dependencies — Python 3
standard library only.

Verified locally: `python3 main.py` writes a 124-character line to
`/output/entry.txt` (see `main.py` — `predict_low()` returns 118.64 and
`build_entry_text()` formats the single line).

## Files

- `main.py` — the entry program (deterministic model + output + gate check)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout-wallet claim file
