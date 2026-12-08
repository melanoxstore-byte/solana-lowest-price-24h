#!/usr/bin/env python3
"""Predict Solana's lowest price in the next 24 hours, from a frozen snapshot.

Usage:
    python3 main.py [--out /output/entry.txt]

The program derives one number from market_snapshot.json (169 hourly SOL closes
from CoinGecko, 2026-12-01 to 2026-12-08, shipped in this repository) and writes
one line to /output/entry.txt (or --out), printing it to stdout as well:

    SOL lowest $56.91 in the next 24h - one-sigma downside from $60.66 after
    the $73.65 to $53.95 flush; retests the $56.13 bounce base.

Derivation (all arithmetic is in this file, from the snapshot's closes):
  * sigma_h = population stdev of hourly log returns over the 7 days.
  * sigma_24h = sigma_h * sqrt(24): the one-sigma 24-hour move.
  * prediction = current * (1 - sigma_24h): the one-sigma downside level.
  * bounce base = the lowest of the 8 daily closes in the snapshot.
  * 7d high/low = max/min of the closes.

Nothing is fetched from the network and no clock is read: the snapshot is
frozen before the bounty deadline, so the output is deterministic and
hindsight-clean (it uses no price data from after the snapshot's last close).
"""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SNAPSHOT = HERE / "market_snapshot.json"
DEFAULT_OUT = Path("/output/entry.txt")
MAX_CHARS = 180


def load_closes():
    with open(SNAPSHOT, "r", encoding="utf-8") as f:
        snap = json.load(f)
    closes = [float(p) for _, p in snap["closes"]]
    if len(closes) < 48:
        raise ValueError(f"snapshot holds only {len(closes)} closes, need >= 48")
    return closes


def derive(closes):
    """Return (line, facts) with the prediction and the numbers behind it."""
    current = closes[-1]
    log_rets = [math.log(closes[i] / closes[i - 1]) for i in range(1, len(closes))]
    sigma_h = statistics.pstdev(log_rets)
    sigma_24h = sigma_h * math.sqrt(24)
    prediction = round(current * (1 - sigma_24h), 2)
    high_7d = max(closes)
    low_7d = min(closes)
    daily_closes = closes[0::24]
    bounce_base = min(daily_closes)
    line = (
        f"SOL lowest ${prediction:.2f} in the next 24h - "
        f"one-sigma downside from ${current:.2f} after the "
        f"${high_7d:.2f} to ${low_7d:.2f} flush; "
        f"retests the ${bounce_base:.2f} bounce base."
    )
    facts = {
        "current": round(current, 2),
        "sigma_hourly": round(sigma_h, 5),
        "sigma_24h": round(sigma_24h, 5),
        "prediction": prediction,
        "high_7d": round(high_7d, 2),
        "low_7d": round(low_7d, 2),
        "bounce_base": round(bounce_base, 2),
        "points": len(closes),
    }
    return line, facts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT,
                        help="where to write the one-line entry (default /output/entry.txt)")
    args = parser.parse_args()

    closes = load_closes()
    line, facts = derive(closes)
    if not (0 < facts["prediction"] < facts["current"]):
        print(f"error: prediction {facts['prediction']} not a downside level "
              f"below current {facts['current']}", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: line is {len(line)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(line + "\n", encoding="utf-8")
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
