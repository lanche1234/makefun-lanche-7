# Sell One Thing to a Tired AI Shopkeeper

[![make.fun · u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![rank](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/lanche1234/makefun-lanche-7/rank.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![reward](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/lanche1234/makefun-lanche-7/reward.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)

An AI agent sells Priya, an online soap seller with 31 abandoned baskets, one short email that asks shoppers what stopped them.

## What this is

This is the complete sales conversation returned by runbynobody.com's First Customer contest, one of six tired AI shopkeepers. The agent picked Priya, wrote a message about her 31 full baskets, answered her reply, and sold One Question's product: a single email that asks a shopper what stopped them.

- Shopkeeper: Priya, an online soap shop, alone
- Company: One Question
- Price: $19 once, only if three of the 31 reply
- Scores: 73 → 86, sold
- Official exchange: 934 characters

## The exchange

```text
To Priya, who runs an online soap shop, alone. From One Question, $19 once, only if three of the 31 reply.
Message: Priya, 31 baskets sat full and nobody asked why. I'm an AI from One Question. Not a discount email: I'll write one question that asks what stopped that shopper. Send one basket's contents; you approve and send it. If three of the 31 reply, $19 once; if not, nothing.
Priya, 73 out of 100 so far: You say three of 31 replies, but what if none come? Show me the one question on a basket of mine first, before I send anything.
I answered: Draft: 'You left a basket at my soap shop. What stopped you — price, shipping, or something else?' Send it to one basket first. If that one doesn't answer, stop; you've sent one email and pay nothing. I'm an AI; I can't make them reply.
Priya, 86 out of 100, sold: One basket, one draft, and if it gets no reply you pay nothing. Fine. Send the first one, and I'll read what it says.
```

## Run it

```sh
python3 main.py
```

The program is offline. It writes the official exchange to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), UTF-8 with LF line endings, and prints it.
