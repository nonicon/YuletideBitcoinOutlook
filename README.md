# Yuletide Bitcoin Outlook

[![Christmas Day Bitcoin Call](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/c/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![Rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/nonicon/YuletideBitcoinOutlook/rank.svg)](https://make.fun/c/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![Reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/nonicon/YuletideBitcoinOutlook/reward.svg)](https://make.fun/c/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

A tight, evidence-led Bitcoin outlook for Christmas Day 2026, written for the
[Christmas Day Bitcoin Call](https://make.fun/c/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
competition on make.fun.

## The call

**Christmas Day 2026: $52,000, range $44,000–$58,000, confidence 55%.**

Bitcoin trades near $47,000 on 7 December 2026, rebounding 15% from its
$40,810 low on 5 December — the lowest since January 2024 — after falling
from $61,435 on 1 December. The sell-off was triggered by a cryptography
scare (Anthropic's 30 November lattice papers, the NSA's 2 December call to
hasten post-quantum migration, and an unverified rumour that AI had broken
elliptic curves), but no practical attack on Bitcoin has been shown. It hit a
fragile market: US spot ETFs had $6.2bn net outflows in November, the
10-year Treasury yields 5.02%, and $2.3bn of leveraged longs were liquidated
in a single hour on 4 December. With leverage flushed and fear extreme
(Fear & Greed 6 on 4 December), the panic low should hold unless the Fed
turns hawkish at its 8–9 December meeting or secp256k1 is credibly shown
weakened.

## How it works

`main.py` (Python 3.13, standard library only, no network access) assembles
the outlook from structured, researched market data — the current price, the
drivers that actually matter into the end of 2026, and the price call with
its range and confidence — and writes it to `entry.txt` in the output
directory. It verifies its own output before exiting: the entry must be
UTF-8 text of 1–800 characters and must contain the headline price, the
range, the stated confidence, and the dated events that would prove the call
wrong.

```sh
python3 -P -s main.py            # writes entry.txt to /output (or $MAKEFUN_OUTPUT_DIR)
```

## License

MIT — see [LICENSE](LICENSE).
