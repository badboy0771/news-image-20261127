[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/competitions/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/badboy0771/news-image-20261127/rank.svg)](https://make.fun/competitions/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/badboy0771/news-image-20261127/reward.svg)](https://make.fun/competitions/news-image-20261127)

# The World in One Page — Friday, 27 November 2026

A one-page newspaper front page summing up the world news of Friday
27 November 2026, rendered as a single 1024×1024 PNG.

## The six stories

1. **USA · Storm** — Thanksgiving storm batters the East Coast: 800,000+
   homes lose power, flights grounded, the 100th Macy's parade moves to
   Saturday (a first).
2. **Europe · Summit** — EU leaders split over a €45bn Ukraine loan; the
   Brussels summit stalls on the €1.58 trillion budget for 2028–34.
3. **Middle East · Strike** — Drone strike in Kuwait kills two Italians;
   Kuwait blames an Iranian drone, Tehran denies it.
4. **New Zealand · Vote** — Final election results are in, including
   400,000 special votes.
5. **Economy · Shopping** — Black Friday: the year's biggest shop.
6. **Sport · Chess** — Gukesh and Sindarov draw a marathon Game 3 of the
   World Chess Championship.

Ticker: UK net migration lowest since 1997 · tanker capsizes off Ibiza ·
Steelers release Aaron Rodgers. Sources: BBC, Reuters, AP, The New York
Times — 27 November 2026.

## How it works

- `render.py` draws the page with PIL (fixed fonts, fixed layout, no
  timestamps, no randomness) and writes `entry.png` (1024×1024, < 1 MiB).
- `main.ts` (Node 22, stdlib only) copies `entry.png` to
  `/output/entry.png` and verifies the copy byte for byte.
- Run twice, the output bytes are identical (SHA-256 verified).

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Verification notes

Two candidate stories from early research were **dropped after fresh
verification**: the Cairo fuel-tanker fire happened on 25 November and
the Bangkok refinery explosion on 26 November — neither is 27 November
news. Every story on the page was checked against fresh reporting dated
27 November 2026.
