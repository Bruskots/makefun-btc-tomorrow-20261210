[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Bruskots/makefun-btc-tomorrow-20261210/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Bruskots/makefun-btc-tomorrow-20261210/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

# BTC Tomorrow: The Sharpest One-Line Call

A one-sentence BTC/USD closing-price call for tomorrow (11 December 2026),
built for make.fun's
[BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
competition ($2 prize pool, free entry).

## The call

> Bitcoin closes at $51,750 tomorrow as a soft US CPI print reignites the rebound from $41,310 after the Fed hike.

## Basis

Checked 10 December 2026 (~10:00 WIB): BTC was trading around $50,300,
having reclaimed $50,000 after the Fed's 25bp hike to 4.00–4.25% on
9 December — a move the market had largely priced in. The rebound began
from a $41,310 low on 5 December. The next scheduled catalyst is the US
November CPI print, due 13:30 UTC on 10 December; a soft print should
fuel follow-through buying into tomorrow's close.

## How it works

`main.py` writes the sentence above to `/output/entry.txt` (creating
`/output` if needed). It is deterministic — the sentence is authored in
the program itself.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
