"""The Daily Solana Research Formula — make.fun entry.

Writes the tournament-winning formula (C28, 543 chars) to entry.txt.
Stdlib only. Deterministic: the same bytes on every run. The formula is
embedded here, so the program needs no input files and never reads the
network, the repo history, or anything outside its own directory.
"""

import os
import sys

# Tournament winner (C28) — 28 candidates generated, single-elimination
# bracket recorded in candidates.md. Final: C28 beat C26 on criteria 2
# (Helius, Birdeye, DexScreener, Solscan, GPT-4o each named with a role)
# and criteria 3/4 (daily loop, ladder routing, cooldown, digest).
FORMULA = (
    "07:00 UTC daily: 1) Helius webhooks stream new pairs, swaps and "
    "transfers over $50k into Postgres. 2) Birdeye adds price, 24h volume "
    "and liquidity; DexScreener flags pairs under $100k liquidity; Solscan "
    "adds holder count. 3) GPT-4o scores each token 0-100 on volume spike "
    "over 200%, holder growth over 20% and rug signals. 4) Score over 70 "
    "alerts Telegram, over 90 pages the desk; one alert per token per 6h; "
    "digest 18:00 UTC. 5) Missed run or empty feed pages oncall; 3 retries "
    "with backoff; $5/day API cap; stale data labelled, never silent."
)


def output_dir():
    """Output directory: MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    if not 1 <= len(FORMULA) <= 600:
        sys.stderr.write(
            "formula is %d chars, outside the 1-600 gate\n" % len(FORMULA)
        )
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORMULA)
    # Fail loudly instead of silently shipping a bad write: read the file
    # back and confirm it is byte-for-byte the formula we meant to ship.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != FORMULA:
        sys.stderr.write("entry.txt does not match the formula, refusing\n")
        return 1
    if not 1 <= len(written) <= 600:
        sys.stderr.write(
            "entry.txt is %d chars, outside the 1-600 gate\n" % len(written)
        )
        return 1
    print("wrote %s (%d chars)" % (path, len(FORMULA)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
