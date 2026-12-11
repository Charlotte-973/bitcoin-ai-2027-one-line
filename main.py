#!/usr/bin/env python3
"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027."""

import os
from pathlib import Path

# Revised after duelling D against F: F won on explicit confidence and the
# kill-switch idea, D won on plausibility. The final line imports F's odds
# and kill-switch into D's calmer claim, and names the volume denominator
# ("its spot BTC trades") so the 2% cap is checkable, not floating.
# First draft was: a concrete exchange event plus a volume cap.
# Candidates considered and duelled against the judge brief:
#  A. Lightning agent payments reach 1% -- hard to measure (private channels).
#  B. An agent treasury holds >$1M BTC, BTC <$200k -- two claims, weaker link.
#  C. Agents move more BTC than coffee buyers -- fuzzy comparison.
#  D. (this draft) capped autonomous agent trading, under 2% of spot.
#  E. No $250k pump, API micropayments 10x -- metric hard to verify.
#  F. A buggy agent loses >$10M, forcing kill-switches -- sharp, but sensational.
#  G. An agent lives on BTC for a year, holds <1 BTC -- hard to verify "no human".
LINE = (
    "I'd put ~60% odds that in 2027 a major exchange launches capped, "
    "kill-switch wallets for AI agents trading Bitcoin — and agent volume "
    "still stays under 2% of its spot BTC trades."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
