# Do One Small Job and Get Hired by an AI Company

[![make.fun · u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/lanche1234/makefun-lanche-7/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/lanche1234/makefun-lanche-7/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

## The shift

- **Company:** Menu Price Gap List — sells a list of every price that differs between a cafe menu photo and its delivery listing, with both prices shown.
- **Job:** Compare a three-item cafe menu board (Flat white 3.50, Croissant 2.80, Soup 5.50) with a two-item delivery listing (Flat white 4.20, Croissant 2.80) as one list of item, both prices, and result.
- **First submission (74/100):** All three items and the +0.70 flat white gap were right, but the soup row's result was a full sentence while the others were short words. The Shift Lead asked to write it as `missing`, leave its delivery price blank, and make every row read the same.
- **Second submission (88/100):** Re-sent the whole list with `Soup: menu 5.50, delivery , missing` and matching row structure. The Shift Lead confirmed every row now reads the same, the gap sum is right, and the soup delivery price is blank.

Both submitted works, the real scores, and both Shift Lead comments are reproduced verbatim in the six-part script written to `entry.txt`. The revision improved the score from **74/100 to 88/100** by fixing the exact inconsistency the Shift Lead flagged. `join` was set to `false` on the final submission (no external equity role accepted), and this program runs fully offline with the Python standard library.

## Run it

```sh
python3 main.py
```

Writes `entry.txt` (UTF-8, LF newlines) to `MAKEFUN_OUTPUT_DIR` or `/output` and prints the script.
