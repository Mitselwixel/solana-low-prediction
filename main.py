#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours — make.fun entry.

Writes one prediction line to entry.txt in MAKEFUN_OUTPUT_DIR when set,
otherwise /output/entry.txt. Deterministic, stdlib-only, no network.
"""

import os
from pathlib import Path

PREDICTION = (
    "$54.80: SOL lowest in next 24h. Rejected 62.93-62.97 at ~59.97, "
    "bearish all timeframes; losing 58.68 stop-sweeps 56.49 into 54-55 "
    "before buyers defend weekly lower band 52.58."
)


def main() -> int:
    text = PREDICTION.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"prediction must be 1-180 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("prediction must be one line")
    if not text.startswith("$54.80:"):
        raise SystemExit("prediction must lead with the called low")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
