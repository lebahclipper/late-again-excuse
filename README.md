# Late Again: The One-Line Excuse-Off

[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/lebahclipper/late-again-excuse/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/lebahclipper/late-again-excuse/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

A [make.fun](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef) bounty entry: a tiny Python program that writes the funniest single excuse for arriving late — one line, under 140 characters.

## The excuse

> Sorry I'm late — I was stuck behind a hearse for twenty minutes and it felt rude to overtake the dead.

## How it works

`main.py` composes the line from its setup and punchline, validates it against the competition gate (UTF-8, a single line, 1–140 characters, not blank), then writes it deterministically to `/output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No network, no dependencies — Python 3.13 standard library only.
