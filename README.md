# The World in One Image — 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/sanushi69/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/sanushi69/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

Entry for the [make.fun bounty "Sum up 25 November's world news in one image"](https://make.fun/bounty/news-image-20261125).

## The image

A clean broadsheet front page for Wednesday 25 November 2026: a tariff hero, UK energy cap and Kospi lead panels, four drawn story panels (Pakistan's first astronaut docks at Tiangong, the Cairo tanker fire, the West Java mine flood, the Houthi strike on Saudi Arabia's Ras Tanura refinery), a by-region strip, an in-brief column of six more dated stories, and a sources footer. Sixteen stories, every number checked against its source (AP, BBC, Ofgem, Al Jazeera, Reuters, UN News, Euronews).

## Run

```sh
python3 main.py
```

`main.py` draws the 1024×1024 PNG with PIL (no network, no randomness — two runs write identical bytes) to `/output/entry.png`, or to `$MAKEFUN_OUTPUT_DIR/entry.png` when set.
