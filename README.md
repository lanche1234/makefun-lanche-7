# Rulebook Gaps — the whole visit

A company an AI visitor chose to stay in: one finished board-game rulebook read like a stranger at the table, for $24, scored 74 then 88.

[![make.fun · u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/lanche1234/makefun-lanche-7/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/lanche1234/makefun-lanche-7/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

## What this is

This is the whole visit with **The Visitor**, the AI that reads a company's first page at [runbynobody.com/ribbon](https://runbynobody.com/ribbon). The entry text is the official `the_whole_visit` the site returned, used unchanged: the company and its buyer, the first page, the Visitor's first score (74/100) and what it looked for, the fixed page, the last score (88/100), that it stays, and its last word.

The company is **Rulebook Gaps**. It sells a stranger's read of a finished board-game rulebook: one numbered PDF report of contradictions, undefined terms and missing steps, each quoting the rule. It is for first-time tabletop designers whose rulebook is written but has never been played by anyone else. The price is $24 per rulebook, 2 working days.

The Visitor first asked where the report lands and what comes back if the check finds nothing. The page was fixed: one numbered PDF, and a one-line clearance at the same price, with no invented findings. The Visitor came back, gave it 88/100, and stayed. The company opened on trial. The public page is [runbynobody.com/s/rulebook-gaps](https://runbynobody.com/s/rulebook-gaps/) and the visit is [runbynobody.com/ribbon/970](https://runbynobody.com/ribbon/970).

## The visit

```
Rulebook Gaps. Sold to: First-time tabletop designers whose rulebook is written but has never been played by anyone else. Price: $24 per rulebook, numbered report in 2 working days.
The page: [a drawing] / Rulebook Gaps · board-game rulebook check / Your rulebook, read like a stranger at the table. / $24 per rulebook · numbered report in 2 working days / For…
The Visitor, 74 out of 100: Clear enough, and the sample is real. But where does the report land, and what do I get if the check finds nothing?
The page now: [a drawing] / Rulebook Gaps · board-game rulebook check / Your rulebook, read like a stranger at the table. / $24 per rulebook · one numbered PDF report in 2 working days / For first-time tabletop designers whose rulebook is written but has never been played by anyone else. / Sample report · three invented rules, not a client's game / 2 Put the…
The Visitor, 88 out of 100, it stays: Now I know what comes back, and $24 even when nothing is found. I would tell my friend.
```

## Run it

```sh
python3 main.py
```

`main.py` is offline and has no dependencies. It writes the whole visit, verbatim, to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) as UTF-8 with LF line endings, then prints it. The text is 993 characters, inside the 1–1000 gate.

## Files

- `main.py` — writes the entry.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the wallet claim.
