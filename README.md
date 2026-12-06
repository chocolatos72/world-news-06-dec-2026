# The World Today — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/chocolatos72/world-news-06-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/chocolatos72/world-news-06-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world's news of **Sunday 6 December 2026** — 40 stories across 6 continents, 11 of them pictured, every one verified against reporting dated 6 December 2026 and ranked by popularity — the most popular stories are the pictured cards, in popularity order. Entry for the [make.fun bounty news-image-20261206](https://make.fun/c/news-image-20261206).

## What is in the picture

- **Lead:** Five tankers ablaze in Hormuz, Iran claims (AP) — printed as a CLAIM, never as fact.
- **Pictured (11), in popularity order:** Eisenkot's midnight deadline to form the government (48 seats, needs 61); Gaza: Hamas chief killed in overnight strike (Nafez Sabih, Qassam head; Reuters); Gambia counts, Barrow leads (IEC yet to declare a winner); Congress sweeps Ladakh polls (49 of 87 seats; BJP 20); Azores floods sweep cars (102 incidents, 13 hurt); Northern Cyprus votes twice (227,642 voters); Bondi: 15,000 gather as one (Hanukkah concert at Bondi Beach); F1 finale: Hadjar on pole (lights out 13:00 UTC, 58 laps); US rebukes China over water cannon; Wall Street goes 23 hours (from 9pm ET Sunday, 5 days a week).
- **Tail (29 more):** chess Game 10 (Gukesh must win), Doha Forum day 2, Ukraine: 117 drones downed (official), Russia claims 417 downed, Bondi airspace shut, Bondi security tight, Malang market kills 2, Japan M4.6 near Amami, Fukuoka marathon cancelled, Australia bakes above 40C, 7 states to ratify women's quota, Hezbollah backers block roads, storms sweep the South, F2: Dunne is champion, Leh: Congress wins 20/22, and the Sunday derbies, snooker final and NFL Sunday — each with its source.
- **Date check + Left out:** the page names what counts as 6 December and the big stories that are *not* 6 December — the Fort Hood execution (Sat 5 Dec), Reko Diq siege end (Sat 5 Dec), MI6 600K claim (speech Sat 5 Dec), Fujian tunnel fire (Fri).

No results are invented for scheduled items (F1, chess, derbies, snooker, NFL, Serie A, Bundesliga). Ukraine's 117 downed (official) and Russia's 417 claim are kept as separate items, never merged.

## How it is built

`main.py` is pure Python 3 standard library. It draws the whole 1024×1024 newspaper page into a pixel buffer — masthead, an IN NUMBERS strip, a UTC strip, a hero card + 10 small horizontal cards with code-drawn scenes (no photos), a 29-row tail list, a world map pinning all 11 pictured stories, and DATE CHECK + LEFT OUT — then writes a PNG with `zlib`. Text uses a small embedded serif font (DejaVu Serif glyphs, extracted at build time). The program is deterministic: two runs write byte-identical files.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024, under 1 MiB)
```

## Licence

MIT — see `LICENSE`.
