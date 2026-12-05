[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kuroro0125/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kuroro0125/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World in One Day — Saturday, 5 December 2026

A one-page newspaper front page summing up the world's news of
Saturday 5 December 2026, built for make.fun's
[news-image-20261205](https://make.fun/bounty/news-image-20261205)
bounty ($100, paid to 50th place).

## The day's stories

- **Lead:** a US F-16 goes down over the Strait of Hormuz; the pilot is
  rescued with help from an uncrewed boat.
- **United States:** the Supreme Court refuses to halt Nidal Hasan's
  execution — the military's first since 1961.
- **Florida summit:** Putin will skip Trump's G20; Moscow sends a top
  official instead.
- **Economy:** Christine Lagarde is elected to chair the World Economic
  Forum.
- **Washington:** John Bolton is jailed for six months over classified
  material kept for his memoir.
- **Jobs:** US payrolls fall by 6,000 in November, missing expectations.
- **In brief:** Papua riots kill 62; Japan recognises overseas same-sex
  marriages; Congo–Rwanda fighting resumes hours after a US-mediated
  peace treaty; China tests a satellite weapon; Kim Jong-un returns
  from China; Germany passes a new military service law.

All stories were first reported on 5 December 2026 (sources: SCMP,
Reuters via UNN, The Manila Times, The Straits Times).

## How it is made

`render.py` draws the page with Pillow (flat illustrations, DejaVu
fonts — no external assets, no photographs). `main.py` (Python 3.13,
standard library only) copies the finished `entry.png` (1024x1024,
under 1 MiB) to `MAKEFUN_OUTPUT_DIR/entry.png`. The program runs twice
and writes identical bytes both times.

```sh
python3 render.py
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
