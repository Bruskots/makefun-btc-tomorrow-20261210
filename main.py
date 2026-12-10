"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD closing-price call for tomorrow
(11 December 2026) to /output/entry.txt.

The call: Bitcoin closes at $51,750 tomorrow as a soft US CPI print
reignites the rebound from $41,310 after the Fed hike.

Basis (checked 10 Dec 2026, ~10:00 WIB): BTC trading around $50,300,
having reclaimed $50,000 after the Fed's 25bp hike to 4.00-4.25% on
9 Dec; the rebound started from a $41,310 low on 5 Dec. The next
scheduled catalyst is the US November CPI print, due 13:30 UTC on
10 Dec, whose follow-through sets up tomorrow's close.
"""

import os

ENTRY = "Bitcoin closes at $51,750 tomorrow as a soft US CPI print reignites the rebound from $41,310 after the Fed hike."


def main() -> None:
    # Gate (RULES.txt): entry must be 1-160 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160 chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
