[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/DavidTimoteus/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/DavidTimoteus/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# news-image-20261204 — v1.1

**Bounty:** make.fun `news-image-20261204` — "Sum up 4 December's
world news in one image"
**File:** `entry.png` — 1024×1024 PNG, 191,160 bytes (≤1 MiB)
**MD5:** `477a93b6d0eafcb28068e2221b1bef55`
**Build:** `python3 build_news_image.py` (Pillow, 100% code-drawn, no photos,
no network at runtime). Deterministic: rendered twice, byte-identical;
the v1 script was re-rendered first in the same session, byte-identical
to v1 (md5 `33e5cd3a…`).
**Status:** v1.1 — Friday 4 December 2026 (mock-judge GO, 13 fixes applied).

## The day in one line

Sara Duterte takes the stand on day 49 of her impeachment trial, Kyiv
holds a Day of Mourning, and Trump attends the TSMC groundbreaking in
Arizona — while November is confirmed as the first month ever above 2°C.

## Contents

- `main.py` — entrypoint (stdlib only): copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`), verified by size + sha256
- `build_news_image.py` + `worldmap.py` — the renderer that drew the image:
  30 stories (13 illustrated scenes + 17 ALSO ON), dot-grid world map with
  12 numbered pins, date-check panel, colour chips, number strip
- `entry.png` — the front page itself
- `VERIFIKASI.md` — build + verification notes
- `STUDI_PEMENANG.md` + `MOCK_JUDGE.md` — winner study + pre-build
  mock-judge verdict (in the v1.1 package; not in this repo)

## Verification

- 30 stories (13 scenes + 17 ALSO ON), per-story source + trust chip,
  DATE CHECK panel, number strip, map + pins — the illustrated formula
  from the 20261203 winners, applied from the start.
- Mock-judge before build: GO. Dates are honest on the image itself:
  5 scenes dated 4 Dec (3 heroes + US jobs + India rate call) and 1 ALSO ON
  item (Trump at the Reagan defence forum); 24 stories dated 3 Dec.
  Europa Clipper is dated 3 Dec (flyby 20:14 UTC 3 Dec — competition days
  are UTC days).
- v1.1 fixes over v1: Clipper 4 Dec → 3 Dec (badge 20:14 UTC); Epstein
  reframed to "Epstein bill awaits Trump"; Hezbollah reframed to "Hezbollah
  vows more protests"; header 17 → 18 REGIONS; "ON EVERY STORY" →
  "ON EVERY SCENE"; TSMC dek without "10 fabs"; India dek "inflation tops
  6%"; all 8 short scene deks shortened to fit two lines (0 overflows);
  ALSO ON South Africa without "fraud probe".
- 300px legibility test passed (all three hero headlines still readable).
- Format: 1024×1024, 191,160 bytes — inside the competition's limits
  (the 20261203 v2.1 entry was ruled non-compliant at 1600×2250).
