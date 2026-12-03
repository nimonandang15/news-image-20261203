# The World in One Day — 3 December 2026

My entry for [Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203) on make.fun.

One broadsheet page for Thursday 3 December 2026, drawn from scratch
by `render.py` with PIL: Kim's first state visit to China, the UN's
Lebanon findings, the Myanmar bus crash, five number tiles and a
twelve-story grid. Fifteen stories in all, each one checked against
reporting dated 3 December 2026 (Reuters, BBC, AP, Washington Post,
UN, wire roundups).

`main.ts` runs on Node 22 with the standard library only. It checks
`entry.png` is a whole PNG within the gate (at most 1 MiB, at most
1024×1024) and copies it byte for byte to `/output/entry.png` — no
network, and the same bytes on every run.

To reproduce it:

```console
python3 render.py
mkdir -p out; MAKEFUN_OUTPUT_DIR=out node main.ts
```

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/nimonandang15/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/nimonandang15/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
