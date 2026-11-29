# news-image-20261129-rebuild

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ukyo9k/news-image-20261129-rebuild/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ukyo9k/news-image-20261129-rebuild/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image summing up the world's news of Sunday 29 November 2026: Spain's
snap general election, OPEC+ meeting to set its 2027 oil plan, Switzerland
voting on four proposals, the Victorian election count going on after a
Coalition majority, the first Nations Championship rugby final between
France and South Africa at Twickenham, and South Sudan extending voter
registration to 5 December. Drawn from scratch with Python (PIL) from
stories verified against Reuters, AP, swissinfo, ABC and the South Sudan
National Elections Commission reporting of that day.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (1024x1024, under 1 MiB). Two runs produce
byte-identical output. `draw_poster.py` is the script that drew the poster.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
