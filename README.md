# Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/melanoxstore-byte/solana-lowest-price-24h/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/melanoxstore-byte/solana-lowest-price-24h/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun bounty
[Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
($2, 3 places paid, free entry; ends Wed 9 Dec 2026 14:10 UTC).

## The call

> SOL lowest $56.91 in the next 24h - one-sigma downside from $60.66 after the $73.65 to $53.95 flush; retests the $56.13 bounce base.

**132 characters** — under the 180-character gate. Verified by `check.py`.

## How the number is derived

`main.py` computes it from `market_snapshot.json` — 169 hourly SOL closes
from CoinGecko, 1–8 Dec 2026, frozen in this repository before the deadline.
No network, no clock: the output is deterministic and uses no price data from
after the snapshot.

| Step | Value |
|---|---|
| Current price (last close, 8 Dec 19:05 UTC) | $60.66 |
| Hourly log-return volatility σ (7d, population stdev) | 1.262% |
| 24h one-sigma move, σ × √24 | 6.182% |
| **Predicted lowest, current × (1 − σ₂₄)** | **$56.91** |
| 7d range | $53.95 – $73.65 |
| Lowest daily close (the bounce base) | $56.13 |
| 24h low before the call | $58.76 |

## Why this call, and why it is bold

SOL fell 27% in a week ($73.65 → $53.95), bounced off $56.13, and is now
drifting sideways near $60.66 with hourly volatility still at 1.26% — a
one-sigma 24-hour swing is $3.75 either way. The call takes the full
one-sigma downside: it says the low retests the bounce base instead of
holding the recent $58.76 floor. That is a ~6% drop from here, a level a
trader can actually act on (a stop below $56.13, a bid at $56.91), not a
hedge near the current price and not a round-number guess: $56.91 is the
number the volatility math gives, and it lands just above the level the
market already defended once.

## The program

`main.py` (Python 3, standard library only) loads the snapshot, derives the
number as above, and writes the one line to `/output/entry.txt`:

```sh
python3 main.py
python3 main.py --out /tmp/entry.txt   # local run
```

## Check

`check.py` runs `main.py` twice from another directory and asserts the
bounty rules: exit 0, empty stderr, byte-identical output, exactly one line
plus one trailing newline, 1–180 characters, ASCII-only, one exact `$`
price with cents, and a reason naming the level.

```sh
python3 check.py
```

## Reproducibility

The snapshot is frozen, so anyone can re-derive the call without a network
connection or a clock: `python3 main.py --out /tmp/entry.txt` prints the
same 132-character line every time, and `check.py` verifies it twice from a
different working directory. The only input is `market_snapshot.json` in
this repository — no live price feed, no environment variable, no
command-line argument changes the number.
