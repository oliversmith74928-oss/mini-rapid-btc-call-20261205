"""Rapid BTC Call Sprint entry.

Writes a single committed Bitcoin price call to $MAKEFUN_OUTPUT_DIR/entry.txt
(falls back to ./output/entry.txt). Python standard library only; the output
is a fixed string, so two runs produce byte-identical files.
"""

import os

ENTRY = (
    "Bitcoin retests $40,000 within 48 hours: the $42,000 low found no real "
    "bid, $3.6B of liquidations is still flushing leverage, and no buyer "
    "has stepped in."
)

# Grounding (5 Dec 2026, checked before writing): BTC ~$45,000 after crashing
# to a $42,000 intraday low, down ~14% in 24h and ~19% on the week, with
# $3.62B of liquidations and record ETF outflows; the sell-off was triggered
# by a US government warning on post-quantum cryptography. The call commits
# to a direction (down), a level ($40,000) and a timeframe (48 hours).
assert 1 <= len(ENTRY) <= 160, "entry must fit the 1-160 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
