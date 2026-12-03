# Bitcoin Prediction Price Tomorrow

[![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/adhiejoey/makefun-btc-prediction-20261204/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/adhiejoey/makefun-btc-prediction-20261204/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

A make.fun bounty entry: one line calling Bitcoin's close on
6 December at **$54,800**. The reasoning is packed into the same
line — the panic low of $50,855 held, RSI printed 20 (the most
oversold reading in two years), and ETF buyers stepped in on
2 December with +$190M of inflows. Loud fear usually buys one bounce
before the next leg down.

## How to run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It reads `entry.txt`
from the same directory, verifies it is a single line of UTF-8 text
no longer than 280 characters, and copies it unchanged to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Exit 0
means the entry shipped; exit 1 means a check failed.
