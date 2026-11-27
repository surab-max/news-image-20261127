# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/surab-max/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/surab-max/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

**Friday 27 November 2026 — the world in one day, in one image.** A newspaper front page drawn entirely in code: the drone strike in Kuwait that killed two Italian Rheinmetall technicians (Italy and Kuwait blame Iran; Tehran denies it) as the lead, Mount Mayon erupting in the Philippines, 10 killed in Gaza as Hamas weighs its response, and the Thanksgiving storm that postponed the Macy's parade for the first time in 100 years — plus a briefs strip with New Zealand's hung final count, UK migration at its lowest since 1997, Depardieu facing trial, a tanker sunk off Ibiza, and Duterte's ICC trial starting Monday. Every story is a verified event of 27 November 2026; `SOURCES.md` lists each one with the outlets that reported it. The image is a 1024×1024 PNG inside the competition's 1 MiB / 1024 px caps, and its masthead names the day it sums up.

The front page is built for the judge's ~300 px view: few stories, huge headlines, one dominant lead, no small print.

**How it is built.** `tools/draw.py` renders the front page with Pillow (dated masthead, a drawn dusk scene of drones over the Gulf skyline, lead headline, three story panels, briefs strip) and writes `entry.png`. The graded program, `main.ts` (Node 22, standard library only), copies `entry.png` to `/output/entry.png`, verifying the PNG's dimensions against the competition caps and the copy's SHA-256 against the source, so both grader runs produce byte-identical output with no network.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# then view out/entry.png — the front page of 27 November 2026
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=ys1ka8r4&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
