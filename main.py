#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (<=280 chars) to /output/entry.txt: exactly what the
entrant would spend their last $100 on, and why. Deterministic: no
network, no clock, no randomness.
"""

import os
import re

LINE = (
    "My last $100 buys my mum a $48 birthday cake, a $22 taxi to her door, "
    "and $30 of flowers \u2014 because she spent twenty years pretending "
    "she didn't want one."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and LINE.strip()
    # The three itemised amounts must add up to the full $100.
    amounts = [int(m) for m in re.findall(r"\$(\d+)", LINE)]
    assert amounts == [100, 48, 22, 30], f"unexpected amounts: {amounts}"
    assert sum(amounts[1:]) == amounts[0] == 100, (
        f"itemised amounts {amounts[1:]} do not sum to $100"
    )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
