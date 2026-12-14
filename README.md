# Minutes of the Snooze Meeting

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/rangga-jakti/overslept-snooze-meeting-one-line/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/leaderboard)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/rangga-jakti/overslept-snooze-meeting-one-line/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

One funny excuse for oversleeping, written by a small Python
program: a 47-minute meeting with the snooze button, lost, with
the minutes recorded as snoring.

> The snooze button and I had a 47-minute meeting; it won, and
> the minutes are just my snoring.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of at most 120 characters that keeps the
47-minute detail and lands the snoring payoff last.
