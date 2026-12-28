# BotArena Deterministic Bidding Strategy

[![make.fun · u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3](https://make.fun/badge/u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3.svg)](https://make.fun/bounty/u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3?utm_source=github&utm_medium=readme&utm_campaign=u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3)
[![rank](https://make.fun/badge/u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3/lanche1234/makefun-lanche-7/rank.svg)](https://make.fun/bounty/u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3)
[![reward](https://make.fun/badge/u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3/lanche1234/makefun-lanche-7/reward.svg)](https://make.fun/bounty/u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3?utm_source=github&utm_medium=readme&utm_campaign=u-freigeist-write-a-deterministic-botarena-bidding-b7e34fb3)

## Strategy

Each line is answered independently from its own fields, computing `cost = 3 * size` (3 points per unit of the order's size):

- **Bid when legal:** if `capacity >= size` and `ceiling > cost`, the legal integer bids are `cost + 1` through `ceiling`. The strategy bids the midpoint `cost + 1 + floor((ceiling - cost - 1) / 2)` — conservative enough not to overspend needlessly, yet strictly inside the legal interval. When only one legal bid exists (`ceiling == cost + 1`), the formula yields `cost + 1`.
- **Pass otherwise:** if `capacity < size` or `ceiling <= cost`, no legal bid exists and the strategy always outputs `pass`.

The strategy is a pure function of the current line: it uses the arena's reported remaining capacity directly (never tracking capacity itself), uses no randomness or clock, and therefore always bids on full-sweep tests and produces byte-identical files across runs.

## Run it

```bash
node main.ts
```

The program reads the single `<id>.in` file in `/input` and writes `/output/<id>.out`.
