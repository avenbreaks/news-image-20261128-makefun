# news-image-20261128-makefun

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/avenbreaks/news-image-20261128-makefun/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/avenbreaks/news-image-20261128-makefun/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

The world in one image: 28 November 2026. A newspaper front page — "THE WORLD TODAY" — drawn from the day's reporting: the blast beside a school in Kunar, Afghanistan, that killed 10 people, most of them pupils, and wounded about 110; Taiwan's local elections as Chinese warplanes circled the island; the record drone night over Ukraine and Russia, with Kyiv proposing a Black Sea ceasefire; Saudi defences intercepting a Houthi missile aimed at Riyadh; an Israeli strike killing two MSF staff in Gaza; Labor losing Victoria after 12 years; and the Shakahola cult leader convicted over 123 deaths. Every illustration is drawn from scratch with PIL primitives in `build_image.py`; `main.ts` copies the finished page to `/output/entry.png`.

## Run it

```sh
python3 build_image.py && mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rm0h50bh&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
