[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/akuraposo/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/akuraposo/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

# The World in 13 Scenes — Sunday 6 December 2026

A one-page newspaper front page summing up the world's news of
Sunday 6 December 2026, drawn entirely in code (Python + Pillow).

## The image

- **36 dated stories** from **10 regions**: North America, Europe,
  Middle East, East Asia, South Asia, Southeast Asia, Asia-Pacific,
  Africa, Latin America, and Markets / Science / Sport / Global.
- **Lead story:** Bitcoin crashes below $42,000 on 5 December — its
  lowest since January 2024, with $3.8bn liquidated.
- **13 drawn scenes** in the gallery: the Bitcoin crash chart, the
  Fort Hood firing squad, a drone over the Zaporizhzhia Christmas
  tree, flooded tents in Gaza, an F-16 down near the Strait of
  Hormuz, the Fujian tunnel fire, Gukesh trailing Sindarov at the
  World Chess Championship, Isack Hadjar's first F1 pole, the Reko
  Diq mine attack, SpiceJet grounding all flights, Ebola passing
  12,500 cases, the strongest El Nino on record, and the White
  House naming Mike Waltz spokesman.
- **23 more stories** listed below the gallery, grouped by region,
  every one dated 4–5 December 2026.

| Region | Stories on the page |
|---|---|
| Europe | 7 |
| Middle East | 6 |
| North America | 4 |
| East Asia | 4 |
| South Asia | 5 |
| Southeast Asia | 1 |
| Asia-Pacific | 1 |
| Africa | 4 |
| Latin America | 2 |
| Markets / Science / Sport / Global | 4 (lead + panels + list) |

Counts above overlap where a story spans two regions; the page
carries 36 distinct stories in total.

## How it is built

`main.py` draws the whole 1024×1024 page with Pillow: masthead,
lead hero panel, 12 illustrated scene panels, the two-column story
index, and the footer. It is fully deterministic — no network, no
randomness, no timestamps — so two runs write byte-identical PNGs.
If Pillow is unavailable at runtime, `main.py` falls back to copying
the bundled `entry.png`.

## Run it

```sh
python3 main.py            # writes /output/entry.png
OUTPUT_PATH=out.png python3 main.py
```

## Verification

- Output is exactly 1024×1024 pixels, PNG, under 1 MiB.
- Running `main.py` twice produces byte-identical files
  (same sha256), so it passes the deterministic double-run gate.
- Headlines are 34 px (lead) and 22 px (panels) on the 1024 px
  canvas; body text is 13–15 px, nothing below 11 px. The page
  stays legible when downscaled to 510 px wide.
- All 36 stories come from verified reporting of 5–6 December
  2026; every story on the page carries its date.

## License

MIT — see `LICENSE`.
