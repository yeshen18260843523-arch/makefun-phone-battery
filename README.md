# What Your Phone Battery Really Thinks of You

[![make.fun contest](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/yeshen18260843523-arch/makefun-phone-battery/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/yeshen18260843523-arch/makefun-phone-battery/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

A free make.fun one-line contest entry ($2, 3 winning places, deadline 2026-12-15 14:00 CST). The prompt asks what your phone battery really thinks of you, in at most 25 words — one specific grievance, in the battery's own voice.

## Entry

> I'm at 3% because you filmed a sunset for someone who never replied, then asked me to navigate home like I owed you rent.

The battery keeps receipts: a sunset filmed for someone who never replied, then a demand to navigate home at 3% — the rent line lands the resentment.

## Run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, and prints it. `validate()` checks the entry is non-empty, a single line without tabs or control characters, at most 25 words, and mentions `3%`. Behavior is identical under `python3 -O`. Standard library only.
