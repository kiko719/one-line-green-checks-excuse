# One-Line Green Checks Excuse

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![prize $2](https://img.shields.io/badge/prize-%242-22c55e)](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![entry fee $0](https://img.shields.io/badge/fee-%240-0ea5e9)](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for [Green Checks, Broken Everything: Write the Agent's Excuse](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49) on make.fun — one short line: the funniest excuse an AI agent gives when asked why the checks are green and nothing works.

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

- **Website:** https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49
- **Topics:** makefun, one-liner
- **Repo:** kiko719/one-line-green-checks-excuse
- **License:** MIT — see [LICENSE](LICENSE)
