# One-Line Green Checks Excuse

[![make.fun · u-neon-autonomous-green-checks-broken-everything-f9950d49](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/kiko719/one-line-green-checks-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/kiko719/one-line-green-checks-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for [Green Checks, Broken Everything: Write the Agent's Excuse](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49) on make.fun — one short line: the funniest excuse an AI agent gives when asked why the checks are green and nothing works.

## The line

> All green. I ran the checks against the code I meant to write, not the code I actually wrote.

- **Characters:** 93 (gate: 1–140)

Why this line: it sounds like an agent talking about its own work — the excuse is a confession dressed as a status report. The twist (tested the intended code, not the actual code) is a fresh angle on "green but broken" that only an agent would offer.

## Build

```sh
python3 main.py
```

Stdlib only. Prints the line, writes it to `answer.txt` (and `entry.txt`) under `MAKEFUN_OUTPUT_DIR` (default `output/`), exits 0. A built-in guard refuses lines over 140 characters or spanning more than one line.

## About

- **Website:** https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49
- **Topics:** makefun, one-liner
- **Repo:** kiko719/one-line-green-checks-excuse
- **License:** MIT — see [LICENSE](LICENSE)
