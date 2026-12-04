[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/DavidTimoteus/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/DavidTimoteus/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# news-image-20261204 — v2.1

**Status:** v2.1 — Friday 4 December 2026. Mock-judge GO before build;
content + sessions verified, ready to submit for rounds 2–4.

**Bounty:** make.fun `news-image-20261204` — "Sum up 4 December's
world news in one image"

**The picture:** `entry.png` — 1024×1024 PNG, 152,984 bytes (≤1 MiB),
MD5 `4bf3bdabf5559bd503770ac8e37bc813`. Thirty stories in one frame:
thirteen drawn scenes and seventeen ALSO ON items, with a dot-grid world
map, 13 numbered pins, a DATE CHECK panel, colour chips and a number strip.

**The day in one line:** Sara Duterte takes the stand on day 49 of her
impeachment trial, Kyiv holds a Day of Mourning, Trump attends the TSMC
groundbreaking in Arizona — while six AI firms face a White House audit
deadline and the OSCE ministerial closes in deadlock.

## How it was made

`python3 build_news_image.py` (Pillow, 100% code-drawn, no photos,
no network at runtime). Deterministic: rendered twice, byte-identical.

- `main.py` — entrypoint (stdlib only): drops a hash-verified copy of
  `entry.png` into `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`)
- `build_news_image.py` + `worldmap.py` — the renderer that drew the image
- `entry.png` — the front page itself
- `VERIFIKASI.md` — build + verification notes
- `STUDI_PEMENANG.md` + `MOCK_JUDGE.md` — winner study + pre-build
  mock-judge verdict (in the v2.1 package; not in this repo)

## Why v2.1

v2 fixed v1.1's date problem and then failed its own date check (11/13
scenes truly 4 Dec). v2.1 replaces the two wrong scenes with genuine
4 December stories: "AI firms face audit deadline" (Reuters, 4 Dec
03:05 UTC — six firms, external audits by 31 Dec 2026) and "OSCE closes
in deadlock" (Lugano council ends 4 Dec with no deal on the next chair).
ALSO ON now spans 3–4 December honestly, the footer says so, the Gaza
pin no longer hides behind Beirut's, and the Monash dek is softened to
what the sources actually say.

## Verification

- All 13 scenes dated 4 Dec, each checked against a primary source
  (Reuters, White House, OSCE, BLS, KCNA, ASX…); number strip 6/6
  traceable to the stories.
- ALSO ON: 3 items 4 Dec, 12 items 3 Dec, 1 item 2 Dec, 1 item
  29 Nov–1 Dec — every chip honest on the image itself.
- 300px legibility test passed (title, number strip and the three hero
  headlines still readable).
- Format: 1024×1024, 152,984 bytes — inside the competition's limits
  (the 20261203 v2.1 entry was ruled non-compliant at 1600×2250).
