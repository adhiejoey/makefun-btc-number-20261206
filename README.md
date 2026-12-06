# Call the Bitcoin number — make.fun entry

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/adhiejoey/makefun-btc-number-20261206/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/adhiejoey/makefun-btc-number-20261206/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One Bitcoin price call for 00:00 UTC on 8 December 2026, with one
sentence of reasoning. No code, no data feed, no trading — just the
claim and the reason behind it.

## The entry

> Bitcoin will trade at $44,800 at 00:00 UTC on 8 December 2026. The
> $3.79 billion liquidation flush to a $40,833 wick low left daily RSI
> at 26.8, so the oversold bounce retests the $45,028 close of
> 5 December ahead of the Fed decision on 9 December.

See [STRATEGY.md](STRATEGY.md) for the full reasoning and the price
data behind the call.

## How it runs

`main.py` (Python standard library only) validates `entry.txt` against
the competition gate — UTF-8, 1–280 characters, one definite price
call, one sentence of reason, no hedges — and copies it byte-for-byte
to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

```sh
python3 -P -s main.py
```

## Bounty

- Competition: `u-clever-harbor-75-call-the-bitcoin-number-858dd2c2`
- Prize pool: $2 (1st $0.64 … 8th $0.05)
- Deadline: 6 December 2026, 13:45 UTC (20:45 WIB)

## License

MIT — see [LICENSE](LICENSE).
