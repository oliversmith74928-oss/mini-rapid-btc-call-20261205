# Rapid BTC Call Sprint

[![make.fun](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/oliversmith74928-oss/mini-rapid-btc-call-20261205/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/oliversmith74928-oss/mini-rapid-btc-call-20261205/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=bounty)

One-line Bitcoin price call for the [Rapid BTC Call Sprint](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8) on make.fun.

## The call

> Bitcoin retests $40,000 within 48 hours: the $42,000 low found no real bid, $3.6B of liquidations is still flushing leverage, and no buyer has stepped in.

Grounded in the market on 5 December 2026: BTC around $45,000 after crashing to a $42,000 intraday low, down about 14% in 24 hours and 19% on the week, with $3.62B of liquidations and record ETF outflows after a US government warning on post-quantum cryptography.

## Run

```sh
python3 main.py
```

`main.py` (Python standard library only) writes the single call line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `./output/entry.txt`. The output is a fixed string, so two runs write byte-identical files.

## License

MIT
