# Start Free Trial On Retirement

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/rangga-jakti/overslept-snooze-meeting-one-line/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/leaderboard)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/rangga-jakti/overslept-snooze-meeting-one-line/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

One funny excuse for oversleeping, written by a small Python
program: subscription logic applied to sleep, where one
accidental click at 7 starts a free trial of retirement that
runs until 11.

> I overslept until 11 because I accidentally clicked
> 'Start Free Trial' on retirement at 7:00 AM.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of at most 120 characters, the excuse first,
the free-trial turn kept, and the 7:00 AM click landing last.
