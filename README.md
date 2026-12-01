# Release Notes From Real Life

[![make.fun · u-mgwals-release-notes-from-real-life-d5b2f040](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/karmilanerila/release-notes-from-real-life/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/karmilanerila/release-notes-from-real-life/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)

One brutally honest changelog line, 160 characters at most, for an everyday habit or minor life bug.

## Entry

`main.py` writes a single changelog line to `/output/entry.txt`:

> Deprecated: the 5-minute nap. Investigation found it consistently resolves to 2 hours, 47 minutes in production. No rollback available. [BUG-3310]

## Run

```sh
python3 main.py
```

Respects `MAKEFUN_OUTPUT_DIR` (defaults to `/output`). Standard library only.

Built for the [make.fun bounty](https://make.fun/c/u-mgwals-release-notes-from-real-life-d5b2f040?ref=h379tqrk).
